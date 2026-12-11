"""Content validation (SPEC 9).

Used by ``scripts/validate.py``, the Courses page status panel, and the tests.
Every finding names the file it is about; findings are grouped by course.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from pydantic import ValidationError

from app.config import load_settings
from app.content.courses import SOURCE_SUBFOLDERS, format_validation_error, load_courses
from app.content.loader import SHARED, ContentSet, Library, load_library, resolve_source_file
from app.content.models import CITED_BLOCK_TYPES, CommentAnswerMeta, SourceRef
from app.items import placeholders
from app.render import parse_lesson, split_frontmatter, stray_dollars
from app.state.events import CommentEvent, read_events

GENERATOR_TIMEOUT_S = 20


@dataclass
class Finding:
    level: str  # "error" or "warning"
    where: str
    message: str

    @property
    def scope(self) -> str | None:
        """Course id (or "shared") this finding belongs to, from its path."""
        parts = self.where.split("/")
        if parts[0] == "courses" and len(parts) > 1:
            return parts[1]
        if parts[0] == SHARED:
            return SHARED
        return None


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)
    rows: list[tuple[str, str, str]] = field(default_factory=list)  # (what, status, detail)

    def error(self, where: str, message: str) -> None:
        self.findings.append(Finding("error", where, message))

    def warn(self, where: str, message: str) -> None:
        self.findings.append(Finding("warning", where, message))

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.level == "error"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.level == "warning"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def for_scope(self, scope: str) -> list[Finding]:
        return [f for f in self.findings if f.scope == scope]


# --- settings, course.yaml, state ----------------------------------------------------


def validate_settings(root: Path, report: Report) -> None:
    try:
        load_settings(root)
        report.rows.append(("settings.yaml", "OK", ""))
    except ValidationError as e:
        report.error("settings.yaml", format_validation_error(e))
        report.rows.append(("settings.yaml", "ERROR", "see below"))
    except Exception as e:  # YAML syntax errors etc.
        report.error("settings.yaml", str(e))
        report.rows.append(("settings.yaml", "ERROR", "see below"))


def validate_courses(root: Path, report: Report) -> None:
    entries = load_courses(root)
    if not entries:
        report.warn("courses/", "no course folders found")
    prefixes: dict[str, str] = {}
    for entry in entries:
        where = f"courses/{entry.folder}/course.yaml"
        if not entry.course:
            report.error(where, entry.error or "unknown problem")
            report.rows.append((where, "ERROR", "see below"))
            continue
        c = entry.course
        if c.prefix in prefixes:
            report.error(where, f"prefix '{c.prefix}' is also used by '{prefixes[c.prefix]}'")
        prefixes[c.prefix] = c.id
        for s in c.signals:
            if not s.id.startswith(f"{c.prefix}-"):
                report.warn(where, f"signal id '{s.id}' does not start with '{c.prefix}-'")
        missing = [s for s in SOURCE_SUBFOLDERS if not (entry.path / "sources" / s).is_dir()]
        if missing:
            report.warn(where, f"missing sources/ subfolders: {', '.join(missing)}")
        if c.status == "active" and c.exam.date is None:
            report.warn(where, "active course has no exam date (no countdown, planner can't weigh it)")
        for r in c.readings:
            if r.file and not (entry.path / "sources" / r.file).is_file():
                missing_source(report, entry.path, where, f"reading '{r.ref}': file not found: sources/{r.file}")
        seen_lectures: set[int] = set()
        for lec in c.lectures:
            if lec.n in seen_lectures:
                report.error(where, f"lecture {lec.n} is listed twice in lectures")
            seen_lectures.add(lec.n)
        report.rows.append((where, "OK", f"{c.status}, exam {c.exam.date or 'not set'}"))


def validate_state(root: Path, report: Report) -> None:
    loaded = read_events(root / "state")
    for p in loaded.problems:
        # Never fatal: event files are append-only and must not be edited to "fix" them.
        report.warn(f"state/{p.file}:{p.line}", f"unreadable event skipped: {p.message}")
    total = sum(loaded.files.values())
    report.rows.append(("state/ event logs", "OK", f"{len(loaded.files)} file(s), {total} event(s)"))


# --- content -----------------------------------------------------------------------


@lru_cache(maxsize=256)
def _pdf_page_count(path: str, mtime: float) -> int | None:
    try:
        import pymupdf

        with pymupdf.open(path) as doc:
            return doc.page_count
    except Exception:
        return None


def pdf_page_count(path: Path) -> int | None:
    try:
        return _pdf_page_count(str(path), path.stat().st_mtime)
    except OSError:
        return None


def missing_source(report: Report, course_dir: Path, where: str, message: str) -> None:
    """A missing source PDF is an error, unless the course has no PDFs at all (a shared
    course whose PDFs the user has not added yet): then one warning per course."""
    if any((course_dir / "sources").rglob("*.pdf")):
        report.error(where, message)
        return
    msg = f"no source PDFs yet: add them to courses/{course_dir.name}/sources/ (see README)"
    if not any(f.message == msg for f in report.warnings):
        report.warn(f"courses/{course_dir.name}", msg)


def check_source_ref(lib: Library, cs: ContentSet, ref: SourceRef, where: str, report: Report) -> None:
    course_id, rel, abs_path = resolve_source_file(lib, cs, ref.file)
    if cs.is_shared and course_id not in lib.sets and course_id and "/" in ref.file:
        # Cites a course this copy doesn't have (e.g. a friend's copy of the app).
        missing_source(report, lib.root / "courses" / course_id, where, "")
        return
    if cs.is_shared and course_id not in lib.sets:
        report.error(where, f"source '{ref.file}': shared content must cite '<course-id>/<folder>/<file>'")
        return
    if not abs_path.is_file():
        missing_source(report, lib.root / "courses" / course_id, where,
                       f"cited file not found: courses/{course_id}/sources/{rel}")
        return
    if ref.pages and abs_path.suffix.lower() == ".pdf":
        n = pdf_page_count(abs_path)
        if n is not None:
            bad = [p for p in ref.pages if p > n]
            if bad:
                report.error(where, f"'{ref.file}' has {n} pages; cited page(s) {bad} do not exist")


def find_cycles(concepts: dict[str, list[str]]) -> list[list[str]]:
    """Each cycle once, as a list of ids ending where it started."""
    WHITE, GREY, BLACK = 0, 1, 2
    color = {c: WHITE for c in concepts}
    cycles: list[list[str]] = []
    seen_cycles: set[frozenset[str]] = set()

    for start in sorted(concepts):
        if color[start] != WHITE:
            continue
        stack: list[tuple[str, int]] = [(start, 0)]
        path: list[str] = []
        while stack:
            node, i = stack.pop()
            if i == 0:
                color[node] = GREY
                path.append(node)
            prereqs = [p for p in concepts.get(node, []) if p in concepts]
            if i < len(prereqs):
                stack.append((node, i + 1))
                nxt = prereqs[i]
                if color[nxt] == WHITE:
                    stack.append((nxt, 0))
                elif color[nxt] == GREY:
                    cyc = path[path.index(nxt):] + [nxt]
                    key = frozenset(cyc)
                    if key not in seen_cycles:
                        seen_cycles.add(key)
                        cycles.append(cyc)
            else:
                color[node] = BLACK
                path.pop()
    return cycles


def _comment_ids(root: Path) -> set[str]:
    loaded = read_events(root / "state")
    return {e.id for e in loaded.events if isinstance(e, CommentEvent)}


_GEN_RUNNER = r"""
import importlib.util, json, random, sys
spec = importlib.util.spec_from_file_location("generator", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
out = mod.generate(random.Random(12345))
print(json.dumps(out, default=str))
"""


def run_generator(path: Path) -> tuple[dict | None, str | None]:
    """Run ``generate(rng)`` in a separate process. Returns (output, error)."""
    try:
        p = subprocess.run(
            [sys.executable, "-c", _GEN_RUNNER, str(path)],
            capture_output=True, text=True, encoding="utf-8", timeout=GENERATOR_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        return None, f"took longer than {GENERATOR_TIMEOUT_S}s"
    if p.returncode != 0:
        lines = (p.stderr or p.stdout).strip().splitlines()
        return None, lines[-1] if lines else f"exit code {p.returncode}"
    try:
        out = json.loads(p.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        return None, "did not print a result"
    if not isinstance(out, dict) or not isinstance(out.get("prompt_vars"), dict) or "answer" not in out:
        return None, "generate(rng) must return {'prompt_vars': {...}, 'answer': ...}"
    return out, None


def validate_lessons(lib: Library, cs: ContentSet, report: Report) -> None:
    for slug, path in cs.lesson_files.items():
        where = cs.rel(path)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as e:
            report.error(where, f"cannot read: {e}")
            continue
        doc = parse_lesson(text)
        for msg in doc.errors:
            report.error(where, msg)
        for snippet in stray_dollars(doc.body):
            report.error(where, f"unparsed math near {snippet!r}: no space after an opening or before a closing $; write money as EUR")
        concept_id = doc.meta.concept if doc.meta else f"{cs.prefix}:{slug}"
        if doc.meta:
            if concept_id not in cs.concepts:
                report.error(where, f"concept '{concept_id}' is not in {cs.rel(cs.base / 'graph.yaml')}")
            elif cs.concepts[concept_id].slug != slug:
                report.error(where, f"file should be named lessons/{cs.concepts[concept_id].slug}.md")
        if not doc.blocks and not doc.errors:
            report.error(where, "lesson has no ::: blocks")
        if doc.meta and doc.meta.pending_sources and cs.course:
            readings = {r.ref: r for r in cs.course.readings}
            for ref in doc.meta.pending_sources:
                reading = readings.get(ref)
                if reading is None:
                    report.error(where, f"pending_sources: '{ref}' is not a reading ref in course.yaml")
                elif reading.file and (cs.base / "sources" / reading.file).is_file():
                    report.warn(where, f"pending reading '{ref}' is now available ({reading.file}): revise this lesson (/refresh)")
        types = {b.type for b in doc.blocks}
        for required in ("pretest", "check"):
            if doc.blocks and required not in types:
                report.warn(where, f"no '{required}' block (PEDAGOGY: every lesson starts with a pretest and ends with checks)")

        for b in doc.blocks:
            if b.type in CITED_BLOCK_TYPES and not b.src and not b.general:
                report.error(where, f"line {b.line}: block '{b.id}' ({b.type}) cites no source; add src=\"file:pages\" or source=general")
            for ref in b.src:
                check_source_ref(lib, cs, ref, f"{where}", report)

        # Undefined-term lint: terms must be introduced in this concept or its prerequisites.
        allowed = {concept_id} | lib.ancestors(concept_id)
        for t in doc.terms:
            entry = lib.lookup_term(cs.key, t.id)
            if entry is None:
                report.error(where, f"line {t.line}: unknown glossary term [[{t.id}]]")
            elif entry.introduced_in not in allowed:
                report.error(
                    where,
                    f"line {t.line}: undefined term [[{t.id}]]: it is introduced in "
                    f"'{entry.introduced_in}', which is not '{concept_id}' or one of its prerequisites. "
                    "Add that concept as a prerequisite, or define the term in this concept.",
                )

        for src, line in doc.images:
            if src.startswith(("http:", "https:", "/")):
                report.error(where, f"line {line}: image '{src}' must be a local figures/ path")
                continue
            if not src.startswith("figures/"):
                report.error(where, f"line {line}: image '{src}' must live in figures/")
            elif not (cs.base / src).is_file():
                report.error(where, f"line {line}: figure not found: {cs.rel(cs.base / src)}")


def validate_items(lib: Library, cs: ContentSet, report: Report) -> None:
    seen: set[str] = set()
    for slug, items in cs.items.items():
        path = cs.base / "items" / f"{slug}.yaml"
        where = cs.rel(path)
        concept_id = f"{cs.prefix}:{slug}"
        if concept_id not in cs.concepts:
            report.error(where, f"no concept '{concept_id}' in the graph for this items file")
        for it in items:
            if it.concept != concept_id:
                report.error(where, f"item '{it.id}' should start with '{concept_id}/'")
            if it.id in seen:
                report.error(where, f"duplicate item id '{it.id}'")
            seen.add(it.id)
            for ref in it.sources:
                check_source_ref(lib, cs, ref, where, report)
            for text in [it.prompt, it.answer, *it.rubric]:
                for snippet in stray_dollars(text):
                    report.error(where, f"item '{it.id}': unparsed math near {snippet!r}")
            used = placeholders(it.prompt) | placeholders(it.answer)
            if it.generator:
                gpath = cs.base / it.generator
                if not gpath.is_file():
                    report.error(where, f"item '{it.id}': generator not found: {cs.rel(gpath)}")
                else:
                    out, err = run_generator(gpath)
                    if err:
                        report.error(where, f"item '{it.id}': generator {it.generator} failed: {err}")
                    else:
                        missing = used - set(out["prompt_vars"]) - {"answer"}
                        if missing:
                            report.error(where, f"item '{it.id}': placeholders {sorted(missing)} are not in the generator's prompt_vars")
            elif used:
                report.error(where, f"item '{it.id}': uses placeholders {sorted(used)} but has no generator")


def validate_figures(cs: ContentSet, report: Report) -> None:
    fig_dir = cs.base / "figures"
    if not fig_dir.is_dir():
        return
    for png in sorted(fig_dir.glob("*.png")):
        script = fig_dir / "src" / f"{png.stem}.py"
        if not script.is_file():
            report.error(cs.rel(png), f"figure has no generating script {cs.rel(script)}")


def validate_answers(cs: ContentSet, comment_ids: set[str], report: Report) -> None:
    ans_dir = cs.base / "answers"
    if not ans_dir.is_dir():
        return
    for path in sorted(ans_dir.glob("*.md")):
        where = cs.rel(path)
        data, _, _, err = split_frontmatter(path.read_text(encoding="utf-8"))
        if err:
            report.error(where, err)
            continue
        try:
            meta = CommentAnswerMeta.model_validate(data)
        except ValidationError as e:
            report.error(where, format_validation_error(e))
            continue
        if meta.comment_id != path.stem:
            report.error(where, f"comment_id '{meta.comment_id}' does not match the file name")
        if meta.comment_id not in comment_ids:
            report.error(where, f"no comment event with id '{meta.comment_id}' in state/")


def validate_mocks(lib: Library, cs: ContentSet, report: Report) -> None:
    """Mock exams: every part cites sources, math is balanced, fictional ones say so."""
    for slug, mock in cs.mocks.items():
        where = cs.rel(cs.base / "mocks" / f"{slug}.yaml")
        texts = [mock.instructions or "", mock.formula_sheet or ""]
        for q in mock.questions:
            texts.append(q.intro or "")
            for part in q.parts:
                key = f"{q.id}{part.id}"
                if not part.sources:
                    report.error(where, f"{key}: no sources (cite the slides, exam or reading it tests)")
                for ref in part.sources:
                    check_source_ref(lib, cs, ref, where, report)
                texts += [part.prompt, part.answer, *part.rubric]
        for t in texts:
            for bad in stray_dollars(t):
                report.error(where, f"unbalanced $ in: {bad}")
        if mock.fictional and "fictional" not in (mock.instructions or "").lower():
            report.error(where, "fictional: true, but the instructions do not tell the user the scenarios are fictional")


def validate_papers(cs: ContentSet, report: Report) -> None:
    """papers.md (literature digest): readable, math parses, lesson links point to existing lessons."""
    if not cs.papers_file:
        return
    where = cs.rel(cs.papers_file)
    try:
        text = cs.papers_file.read_text(encoding="utf-8")
    except OSError as e:
        report.error(where, f"cannot read: {e}")
        return
    for snippet in stray_dollars(text):
        report.error(where, f"unparsed math near {snippet!r}: write money as USD or EUR")
    for key, slug in re.findall(r"\(/lessons/([\w-]+)/([\w-]+)\)", text):
        if key != cs.key or slug not in cs.lesson_files:
            report.error(where, f"link to missing lesson /lessons/{key}/{slug}")


def validate_set(lib: Library, cs: ContentSet, comment_ids: set[str], report: Report) -> None:
    for where, msg in cs.errors:
        report.error(where, msg)
    graph_where = cs.rel(cs.base / "graph.yaml")
    allc = lib.all_concepts()
    signal_ids = {s.id for s in cs.course.signals} if cs.course else set()

    for c in cs.concepts.values():
        w = f"{graph_where}"
        if c.prefix != cs.prefix:
            report.error(w, f"concept '{c.id}' must start with '{cs.prefix}:'")
        for p in c.prereqs:
            if p == c.id:
                report.error(w, f"concept '{c.id}' lists itself as a prerequisite")
            elif p not in allc:
                report.error(w, f"concept '{c.id}': prerequisite '{p}' does not exist")
            elif cs.is_shared and not p.startswith(f"{SHARED}:"):
                report.error(w, f"shared concept '{c.id}' cannot depend on course concept '{p}'")
        if not c.sources and not (c.kind == "definition" and cs.is_shared):
            report.error(w, f"concept '{c.id}' has no sources")
        if not c.signals and not (c.weight_reason or "").strip():
            report.error(w, f"concept '{c.id}': exam_weight needs signals or a weight_reason")
        for s in c.signals:
            if s not in signal_ids:
                report.error(w, f"concept '{c.id}': signal '{s}' is not in course.yaml")
        for ref in c.sources:
            check_source_ref(lib, cs, ref, w, report)
        if cs.course and cs.course.lectures and c.lecture is not None:
            if c.lecture not in {lec.n for lec in cs.course.lectures}:
                report.warn(w, f"concept '{c.id}': lecture {c.lecture} is not in course.yaml lectures")

    gl_where = cs.rel(cs.base / "glossary.yaml")
    shared = lib.sets.get(SHARED)
    for g in cs.glossary.values():
        if g.introduced_in not in allc:
            report.error(gl_where, f"term '{g.id}': introduced_in '{g.introduced_in}' does not exist")
        if not cs.is_shared and shared and g.id in shared.glossary:
            report.error(gl_where, f"term id '{g.id}' is also defined in shared/glossary.yaml")

    seen_symbols: set[str] = set()
    for n in cs.notation:
        if n.symbol in seen_symbols:
            report.warn(cs.rel(cs.base / "notation.yaml"), f"symbol '{n.symbol}' is listed twice")
        seen_symbols.add(n.symbol)

    idx_where = cs.rel(cs.base / "sources_index.yaml")
    seen_files: set[str] = set()
    for entry in cs.sources_index:
        if entry.file in seen_files:
            report.error(idx_where, f"file '{entry.file}' is indexed twice")
        seen_files.add(entry.file)
        if not (cs.base / "sources" / entry.file).is_file():
            missing_source(report, cs.base, idx_where, f"indexed file not found: sources/{entry.file}")

    if cs.focus:
        focus_where = cs.rel(cs.base / "focus.yaml")
        seen_core: set[str] = set()
        for e in cs.focus.core:
            if e.id in seen_core:
                report.error(focus_where, f"core concept '{e.id}' is listed twice")
            seen_core.add(e.id)
            if e.id not in cs.concepts:
                report.error(focus_where, f"core concept '{e.id}' is not in {graph_where}")
            elif cs.concepts[e.id].slug not in cs.lesson_files:
                report.warn(focus_where, f"core concept '{e.id}' has no lesson yet")

    validate_lessons(lib, cs, report)
    validate_items(lib, cs, report)
    validate_figures(cs, report)
    validate_answers(cs, comment_ids, report)
    validate_mocks(lib, cs, report)
    validate_papers(cs, report)

    status = "ERROR" if any(f.level == "error" for f in report.for_scope(cs.key)) else "OK"
    label = "shared/ content" if cs.is_shared else f"courses/{cs.key}/ content"
    n_items = sum(len(v) for v in cs.items.values())
    report.rows.append(
        (label, status, f"{len(cs.concepts)} concepts, {len(cs.lesson_files)} lessons, {n_items} items, {len(cs.glossary)} terms, {len(cs.mocks)} mock exams")
    )


_cached_reports: dict[Path, tuple[Library, frozenset[str], Report]] = {}


def validate_content_cached(root: Path) -> tuple[Library, Report]:
    """validate_content for the app's Courses page: the report is reused until the content
    (load_library returns a new Library) or the set of comments changes. Do not modify it."""
    lib = load_library(root)
    ids = frozenset(_comment_ids(root))
    key = Path(root).resolve()
    hit = _cached_reports.get(key)
    if hit and hit[0] is lib and hit[1] == ids:
        return lib, hit[2]
    report = Report()
    validate_content(root, report, lib)
    _cached_reports[key] = (lib, ids, report)
    return lib, report


def validate_content(root: Path, report: Report, lib: Library | None = None) -> Library:
    lib = lib or load_library(root)
    comment_ids = _comment_ids(root)
    for cs in lib.sets.values():
        validate_set(lib, cs, comment_ids, report)
    graph = {cid: c.prereqs for cid, c in lib.all_concepts().items()}
    for cyc in find_cycles(graph):
        first = lib.concept(cyc[0])
        where = first[0].rel(first[0].base / "graph.yaml") if first else "graph"
        report.error(where, "prerequisite cycle: " + " -> ".join(cyc))
    return lib


def validate_all(root: Path) -> Report:
    report = Report()
    validate_settings(root, report)
    validate_courses(root, report)
    validate_content(root, report)
    validate_state(root, report)
    return report
