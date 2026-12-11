"""Lesson Markdown pipeline (SPEC 4.4).

A lesson is YAML frontmatter plus ``:::`` container blocks:

    ::: intuition {#b-int src="slides/L01.pdf:15-16; readings/x.pdf:3"}
    ... [[sdf|stochastic discount factor]] ... $p = E[mx]$ ...
    :::

The same parser serves the renderer (HTML for the lesson page) and the
validator (block ids, sources, glossary terms, figures).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Any
from urllib.parse import quote

import yaml
from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.dollarmath import dollarmath_plugin
from pydantic import ValidationError

from app.content.models import (
    BLOCK_TYPES,
    INNER_BLOCK_TYPES,
    LessonMeta,
    SourceRef,
    parse_pages,
)

BLOCK_LABELS = {
    "pretest": "Before you read",
    "intuition": "Intuition",
    "visual": "Picture",
    "formal": "Formal",
    "worked": "Worked example",
    "breaks": "Where it breaks",
    "connections": "Connections and common mistakes",
    "check": "Check yourself",
    "exam": "Exam relevance",
    "summary": "Summary",
    "sources": "Sources",
}
STEP_TAGS = ("definition", "identity", "assumption", "economics")

INFO_RE = re.compile(r"^\s*([A-Za-z][\w-]*)\s*(?:\{([^}]*)\})?\s*(.*?)\s*$")
ATTR_RE = re.compile(r'#([A-Za-z0-9_-]+)|([A-Za-z_][\w-]*)=(?:"([^"]*)"|(\S+))')
TERM_RE = re.compile(r"\[\[([a-z0-9][a-z0-9-]*)(?:\|([^\]\n]+))?\]\]")
ANY_TERM_RE = re.compile(r"\[\[([^\]\n]*)\]\]")
FENCE_LINE_RE = re.compile(r"^\s*(:{3,})\s*([A-Za-z][\w-]*)?")
BLOCK_ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
STEP_TAG_RE = re.compile(r"\[(" + "|".join(STEP_TAGS) + r")\]")


# --- Parsing --------------------------------------------------------------------


@dataclass
class BlockInfo:
    type: str
    id: str | None
    attrs: dict[str, str]
    title: str
    line: int  # 1-based line in the lesson file
    src: list[SourceRef] = field(default_factory=list)
    general: bool = False
    inner: bool = False


@dataclass
class TermUse:
    id: str
    display: str | None
    line: int


@dataclass
class LessonDoc:
    meta: LessonMeta | None
    body: str
    body_offset: int  # number of lines before the body starts
    blocks: list[BlockInfo] = field(default_factory=list)
    terms: list[TermUse] = field(default_factory=list)
    images: list[tuple[str, int]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    tokens: list = field(default_factory=list)


def parse_info(info: str) -> tuple[str, str | None, dict[str, str], str]:
    """``' intuition {#b-int src="a.pdf:3"} Title'`` -> (type, id, attrs, title)."""
    m = INFO_RE.match(info or "")
    if not m:
        return "", None, {}, ""
    btype, attr_text, title = m.group(1), m.group(2) or "", m.group(3) or ""
    block_id = None
    attrs: dict[str, str] = {}
    for am in ATTR_RE.finditer(attr_text):
        if am.group(1):
            block_id = am.group(1)
        else:
            attrs[am.group(2)] = am.group(3) if am.group(3) is not None else am.group(4)
    return btype, block_id, attrs, title


def parse_src(value: str) -> list[SourceRef]:
    """``"slides/L01.pdf:15-16; readings/x.pdf:3"`` -> SourceRefs. Raises ValueError."""
    refs = []
    for part in value.split(";"):
        part = part.strip()
        if not part:
            continue
        file, pages = part, ""
        if ":" in part:
            head, tail = part.rsplit(":", 1)
            if re.fullmatch(r"[\d,\s-]+", tail):
                file, pages = head.strip(), tail
        refs.append(SourceRef(file=file, pages=parse_pages(pages) if pages else []))
    return refs


def split_frontmatter(text: str) -> tuple[dict | None, str, int, str | None]:
    """Return (frontmatter dict, body, lines before body, error)."""
    text = text.lstrip("﻿").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None, text, 0, "lesson must start with a '---' frontmatter block"
    end = text.find("\n---", 4)
    if end == -1:
        return None, text, 0, "frontmatter is not closed with '---'"
    fm_text = text[4:end]
    after = text.find("\n", end + 4)
    body = text[after + 1 :] if after != -1 else ""
    offset = text[: after + 1].count("\n") if after != -1 else text.count("\n")
    try:
        data = yaml.load(fm_text, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
    except yaml.YAMLError as e:
        return None, body, offset, f"frontmatter YAML error: {e}"
    if not isinstance(data, dict):
        return None, body, offset, "frontmatter must be a mapping"
    return data, body, offset, None


# --- Markdown setup -----------------------------------------------------------------


def _glossary_rule(state, silent: bool) -> bool:
    if not state.src.startswith("[[", state.pos):
        return False
    m = TERM_RE.match(state.src, state.pos)
    if not m:
        return False
    if not silent:
        tok = state.push("glossary_term", "", 0)
        tok.meta = {"id": m.group(1), "display": m.group(2)}
        tok.content = m.group(0)
    state.pos = m.end()
    return True


def _container_validate(name: str):
    def validate(params: str, *args: Any) -> bool:
        m = INFO_RE.match(params or "")
        return bool(m) and m.group(1) == name

    return validate


def _make_md() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": False, "typographer": False})
    md.enable(["table", "strikethrough"])
    # allow_space/allow_digits off: "$5 and $10" stays text, not math.
    md.use(dollarmath_plugin, allow_space=False, allow_digits=False, double_inline=True)
    for name in BLOCK_TYPES + INNER_BLOCK_TYPES:
        md.use(container_plugin, name=name, validate=_container_validate(name), render=_render_container)
    md.inline.ruler.before("link", "glossary_term", _glossary_rule)
    md.add_render_rule("glossary_term", _render_term)
    md.add_render_rule("image", _render_image)
    md.add_render_rule("fence", _render_fence)
    return md


def parse_lesson(text: str) -> LessonDoc:
    data, body, offset, fm_error = split_frontmatter(text)
    doc = LessonDoc(meta=None, body=body, body_offset=offset)
    if fm_error:
        doc.errors.append(fm_error)
    if data is not None:
        try:
            doc.meta = LessonMeta.model_validate(data)
        except ValidationError as e:
            msgs = "; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors())
            doc.errors.append(f"frontmatter: {msgs}")

    known = set(BLOCK_TYPES) | set(INNER_BLOCK_TYPES)
    for n, line in enumerate(body.split("\n"), start=1):
        m = FENCE_LINE_RE.match(line)
        if m and m.group(2) and m.group(2) not in known:
            doc.errors.append(f"line {n + offset}: unknown block type '{m.group(2)}'")

    tokens = _MD.parse(body, {})
    doc.tokens = tokens
    stack: list[BlockInfo] = []
    for tok in tokens:
        line = (tok.map[0] + 1 + offset) if tok.map else 0
        if tok.type.startswith("container_") and tok.nesting == 1:
            btype, bid, attrs, title = parse_info(tok.info)
            info = BlockInfo(btype, bid, attrs, title, line, inner=btype in INNER_BLOCK_TYPES)
            info.general = attrs.get("source") == "general"
            for tm in TERM_RE.finditer(title):  # titles are rendered as markdown too
                doc.terms.append(TermUse(tm.group(1), tm.group(2), line))
            if "src" in attrs:
                try:
                    info.src = parse_src(attrs["src"])
                except ValueError as e:
                    doc.errors.append(f"line {line}: bad src {attrs['src']!r}: {e}")
            if info.inner:
                if not stack:
                    doc.errors.append(f"line {line}: '{btype}' must be inside a lesson block")
            else:
                if stack:
                    doc.errors.append(
                        f"line {line}: block '{btype}' is nested inside '{stack[0].type}'; "
                        "close the outer block first (inner blocks: answer, why, note)"
                    )
                if not bid:
                    doc.errors.append(f"line {line}: block '{btype}' has no id; write {{#b-...}}")
                elif not BLOCK_ID_RE.match(bid):
                    doc.errors.append(f"line {line}: block id '{bid}' has invalid characters")
                doc.blocks.append(info)
            stack.append(info)
        elif tok.type.startswith("container_") and tok.nesting == -1:
            if stack:
                stack.pop()
        elif not stack and tok.nesting == 1 and tok.level == 0:
            doc.errors.append(
                f"line {line}: text outside a ::: block (if the block above contains an "
                "answer/why/note block, open the outer block with four colons ::::)"
            )
        if tok.type == "fence" and not stack:
            doc.errors.append(f"line {line}: code/diagram fence outside a ::: block")
        if tok.children:
            for child in tok.children:
                if child.type == "glossary_term":
                    doc.terms.append(TermUse(child.meta["id"], child.meta.get("display"), line))
                elif child.type == "image":
                    doc.images.append((child.attrGet("src") or "", line))
                elif child.type == "text":
                    for bad in ANY_TERM_RE.finditer(child.content):
                        doc.errors.append(
                            f"line {line}: malformed glossary reference '[[{bad.group(1)}]]' "
                            "(use [[term-id]] or [[term-id|display text]], lowercase id)"
                        )
    if stack:
        doc.errors.append(f"block '{stack[-1].type}' (line {stack[-1].line}) is never closed")

    seen: dict[str, int] = {}
    for b in doc.blocks:
        if b.id:
            if b.id in seen:
                doc.errors.append(f"line {b.line}: block id '{b.id}' is used twice (also line {seen[b.id]})")
            seen.setdefault(b.id, b.line)
    return doc


# --- Rendering ------------------------------------------------------------------------


@dataclass
class RenderContext:
    """What the renderer needs to resolve terms, figures and sources."""

    set_key: str  # course id or "shared"
    lookup_term: Any  # (set_key, term_id) -> GlossaryEntry | None
    lesson_url: Any  # (concept_id) -> str | None
    source_url: Any  # (SourceRef, page) -> str | None
    source_label: Any  # (SourceRef) -> str
    figure_url: Any  # (relative src) -> str
    stack: list[BlockInfo] = field(default_factory=list)
    # Optional hooks used by the lesson page (comments). Each takes a block id, returns HTML.
    block_button: Any = None
    after_block: Any = None


def page_runs(pages: list[int]) -> list[tuple[int, int]]:
    runs: list[tuple[int, int]] = []
    for p in sorted(set(pages)):
        if runs and p == runs[-1][1] + 1:
            runs[-1] = (runs[-1][0], p)
        else:
            runs.append((p, p))
    return runs


def source_links_html(refs: list[SourceRef], ctx: RenderContext) -> str:
    parts = []
    for ref in refs:
        label = escapeHtml(ctx.source_label(ref))
        if not ref.pages:
            url = ctx.source_url(ref, None)
            parts.append(f'<a href="{escapeHtml(url)}" target="_blank">{label}</a>' if url else label)
            continue
        links = []
        for a, b in page_runs(ref.pages):
            text = f"p. {a}" if a == b else f"pp. {a}–{b}"
            url = ctx.source_url(ref, a)
            links.append(f'<a href="{escapeHtml(url)}" target="_blank">{text}</a>' if url else text)
        parts.append(f"{label}, {', '.join(links)}")
    return "; ".join(parts)


def _render_container(self, tokens, idx, options, env) -> str:
    ctx: RenderContext = env["ctx"]
    tok = tokens[idx]
    if tok.nesting == 1:
        btype, bid, attrs, title = parse_info(tok.info)
        info = BlockInfo(btype, bid, attrs, title, 0, inner=btype in INNER_BLOCK_TYPES)
        info.general = attrs.get("source") == "general"
        try:
            info.src = parse_src(attrs["src"]) if "src" in attrs else []
        except ValueError:
            info.src = []
        parent = ctx.stack[0].type if ctx.stack else None
        ctx.stack.append(info)
        if btype == "answer":
            if parent == "pretest":
                button = '<button type="button" class="btn reveal-btn" data-require-attempt>Commit and reveal</button>'
                placeholder = "Write your answer first. A wrong guess still helps you learn."
            else:
                button = '<button type="button" class="btn reveal-btn">Show answer</button>'
                placeholder = "Answer from memory (optional)…"
            return (
                f'<div class="attempt"><textarea rows="3" placeholder="{placeholder}"></textarea>'
                f'{button}<div class="answer" hidden><div class="answer-label">Answer</div>'
            )
        if btype in ("why", "note"):
            default = "Why is this step valid?" if btype == "why" else "Note"
            summary = _MD.renderInline(title, env) if title else default
            return f'<details class="{btype}"><summary>{summary}</summary><div>'
        classes = f"block block-{btype}" + (" is-general" if info.general else "")
        badges = ""
        if info.general:
            badges += '<span class="flag flag-general" title="Written from general knowledge, not from your course sources">not from course sources</span>'
        if attrs.get("examined") == "no":
            badges += '<span class="flag">for understanding, not reproduction</span>'
        heading = _MD.renderInline(title, env) if title else BLOCK_LABELS.get(btype, btype)
        bid_attr = escapeHtml(bid or "")
        button = ctx.block_button(bid) if (ctx.block_button and bid) else ""
        return (
            f'<section class="{classes}" id="{bid_attr}" data-block="{bid_attr}">'
            f'<header class="block-head"><span class="block-label">{heading}</span>{badges}{button}</header>'
            '<div class="block-body">'
        )
    info = ctx.stack.pop() if ctx.stack else BlockInfo("", None, {}, "", 0)
    if info.type == "answer":
        if ctx.stack and ctx.stack[0].type == "check":
            return (
                '<div class="mark-row">Did you get it? '
                '<button type="button" class="btn small-btn" data-mark="1">Got it</button> '
                '<button type="button" class="btn small-btn" data-mark="0">Missed it</button></div>'
                "</div></div>"
            )
        return "</div></div>"
    if info.type in ("why", "note"):
        return "</div></details>"
    footer = ""
    if info.src:
        footer = f'<footer class="block-src">Source: {source_links_html(info.src, ctx)}</footer>'
    extra = ctx.after_block(info.id) if (ctx.after_block and info.id) else ""
    return f"</div>{footer}{extra}</section>"


def _render_term(self, tokens, idx, options, env) -> str:
    ctx: RenderContext = env["ctx"]
    meta = tokens[idx].meta
    entry = ctx.lookup_term(ctx.set_key, meta["id"])
    if entry is None:
        shown = escapeHtml(meta.get("display") or meta["id"])
        return f'<span class="term term-missing" title="Unknown glossary term: {escapeHtml(meta["id"])}">{shown}</span>'
    shown = escapeHtml(meta.get("display") or entry.term)
    link = ctx.lesson_url(entry.introduced_in)
    more = f' <a href="{escapeHtml(link)}">Lesson →</a>' if link else ""
    return (
        f'<span class="term" tabindex="0">{shown}'
        f'<span class="tip" role="tooltip"><strong>{escapeHtml(entry.term)}</strong>: '
        f"{escapeHtml(entry.short)}{more}</span></span>"
    )


def _render_image(self, tokens, idx, options, env) -> str:
    ctx: RenderContext = env["ctx"]
    tok = tokens[idx]
    src = tok.attrGet("src") or ""
    if not re.match(r"^([a-z]+:|/)", src):
        tok.attrSet("src", ctx.figure_url(src))
    tok.attrSet("loading", "lazy")
    return self.image(tokens, idx, options, env)


def _render_fence(self, tokens, idx, options, env) -> str:
    tok = tokens[idx]
    if tok.info.strip().lower() == "mermaid":
        return f'<pre class="mermaid">{escapeHtml(tok.content)}</pre>\n'
    return self.fence(tokens, idx, options, env)


_MD = _make_md()


def stray_dollars(text: str) -> list[str]:
    """Snippets where a `$` was left as plain text, i.e. math that did not parse
    (typically a space before the closing `$`, as in `$x = $`)."""
    out = []
    for tok in _MD.parse(text, {}):
        for child in tok.children or []:
            if child.type == "text" and "$" in child.content:
                i = child.content.index("$")
                out.append(child.content[max(0, i - 25): i + 25])
    return out


def render_inline(text: str, ctx: RenderContext) -> str:
    """One line of markdown (math, glossary terms), without a wrapping paragraph."""
    html = _MD.renderInline(text, {"ctx": ctx})
    return STEP_TAG_RE.sub(lambda m: f'<span class="step-tag tag-{m.group(1)}">{m.group(1)}</span>', html)


def render_body(body: str, ctx: RenderContext) -> str:
    html = _MD.render(body, {"ctx": ctx})
    return STEP_TAG_RE.sub(lambda m: f'<span class="step-tag tag-{m.group(1)}">{m.group(1)}</span>', html)


@dataclass
class RenderedLesson:
    doc: LessonDoc
    html: str
    sources: list[SourceRef]


def render_lesson(text: str, ctx: RenderContext) -> RenderedLesson:
    doc = parse_lesson(text)
    html = render_body(doc.body, ctx)
    merged: dict[str, set[int]] = {}
    for b in doc.blocks:
        for ref in b.src:
            merged.setdefault(ref.file, set()).update(ref.pages)
    sources = [SourceRef(file=f, pages=sorted(p)) for f, p in merged.items()]
    return RenderedLesson(doc=doc, html=html, sources=sources)


def figure_name(src: str) -> str:
    return PurePosixPath(src).name


def source_href(course_id: str, rel: str, page: int | None) -> str:
    url = f"/sources/{quote(course_id)}/{quote(rel)}"
    return url + (f"#page={page}" if page else "")
