from __future__ import annotations

import textwrap

from app.content.loader import load_library
from app.render import parse_info, parse_lesson, parse_src, render_lesson
from app.views import make_context

from .conftest import LESSON


def lesson(body: str) -> str:
    return "---\nconcept: tc:sdf\ntitle: T\n---\n" + textwrap.dedent(body)


def test_parse_info():
    t, bid, attrs, title = parse_info(' formal {#b-f src="slides/a b.pdf:3-4" examined=no} The proof')
    assert (t, bid, title) == ("formal", "b-f", "The proof")
    assert attrs == {"src": "slides/a b.pdf:3-4", "examined": "no"}
    assert parse_info(" summary {#s source=general}")[2] == {"source": "general"}


def test_parse_src():
    refs = parse_src("slides/L 1.pdf:3-5, 9; readings/x.pdf; exams/a:b.pdf:2")
    assert [(r.file, r.pages) for r in refs] == [
        ("slides/L 1.pdf", [3, 4, 5, 9]),
        ("readings/x.pdf", []),
        ("exams/a:b.pdf", [2]),
    ]


def test_parse_good_lesson():
    doc = parse_lesson(LESSON)
    assert doc.errors == []
    assert doc.meta.concept == "tc:sdf"
    assert [b.id for b in doc.blocks] == ["b-pre", "b-int", "b-vis", "b-form", "b-chk", "b-sum"]
    assert {t.id for t in doc.terms} == {"sdf", "gross-return", "expectation"}
    assert doc.images[0][0] == "figures/kernel.png"
    assert doc.blocks[-1].general
    assert doc.blocks[1].src[0].pages == [2]


def test_structure_errors():
    doc = parse_lesson(lesson("""\
        ::: intuition
        no id
        :::

        ::: summary {#dup}
        a
        :::

        ::: summary {#dup}
        b
        :::

        ::: wonder {#w}
        x
        :::

        stray text

        ::: answer
        orphan
        :::
        """))
    joined = "\n".join(doc.errors)
    assert "has no id" in joined
    assert "used twice" in joined
    assert "unknown block type 'wonder'" in joined
    assert "text outside a ::: block" in joined
    assert "'answer' must be inside a lesson block" in joined


def test_missing_frontmatter_and_malformed_term():
    doc = parse_lesson("::: summary {#s}\nSee [[Not An Id]].\n:::\n")
    assert any("frontmatter" in e for e in doc.errors)
    assert any("malformed glossary reference" in e for e in doc.errors)


def test_render_full_lesson(content_root):
    lib = load_library(content_root)
    cs = lib.sets["testcourse"]
    html = render_lesson(LESSON, make_context(lib, cs)).html
    # glossary tooltip with definition and a link to the lesson that introduces it
    assert 'class="term"' in html and "The random variable m with p = E[m x]." in html
    assert 'href="/lessons/testcourse/sdf"' in html
    # shared glossary resolves too
    assert "probability-weighted average" in html
    # math is marked for KaTeX; currency is left alone
    assert '<span class="math inline">p = E[m x]</span>' in html
    assert '<div class="math block">' in html
    assert "costs EUR 5 and a sandwich EUR 10" in html
    # A stray dollar pair is never turned into math (and the validator flags it).
    from app.render import stray_dollars

    assert stray_dollars("costs $5 and $10") and not stray_dollars("price $p = E[mx]$")
    assert "costs $5 and $10" in render_lesson(lesson("::: summary {#s}\ncosts $5 and $10\n:::\n"),
                                               make_context(lib, cs)).html
    # source links open the PDF at the page; label comes from sources_index title
    assert 'href="/sources/testcourse/slides/L01.pdf#page=2"' in html
    assert "Lecture 1" in html
    # figure, mermaid, why-toggle, step tag, badges, pretest commit
    assert 'src="/content/testcourse/figures/kernel.png"' in html
    assert '<pre class="mermaid">graph LR; m--&gt;p' in html
    assert "<details class=\"why\">" in html
    assert 'class="step-tag tag-definition"' in html
    assert "not from course sources" in html
    assert "for understanding, not reproduction" in html
    assert "data-require-attempt" in html


def test_math_and_terms_in_toggle_titles(content_root):
    lib = load_library(content_root)
    body = """:::: formal {#f source=general}
x

::: why Why is $E(m)$ an [[sdf]]?
Because.
:::
::::
"""
    html = render_lesson(lesson(body), make_context(lib, lib.sets["testcourse"])).html
    summary = html.split("<summary>", 1)[1].split("</summary>", 1)[0]
    assert '<span class="math inline">E(m)</span>' in summary
    assert 'class="term"' in summary


def test_unknown_term_renders_flagged(content_root):
    lib = load_library(content_root)
    html = render_lesson(lesson("::: summary {#s}\n[[nope]]\n:::\n"), make_context(lib, lib.sets["testcourse"])).html
    assert "term-missing" in html
