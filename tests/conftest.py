from __future__ import annotations

import textwrap
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent

SAMPLE_COURSE = textwrap.dedent(
    """\
    id: testcourse
    prefix: tc
    code: T101
    title: Test Course
    lecturer: Dr. Example
    status: active
    exam:
      date: 2026-10-19    # a comment
      format: written
      closed_book: true
      formula_sheet: null
      resit_date: null
    recordings: no
    spine: "Σ and β survive a round trip"
    task_mix: {explain: 0.5, calc: 0.5}
    signals:
      - {id: tc-s01, source: "Manual", weight: high, text: "Know the β of everything."}
    readings:
      - {ref: "Some book ch.1", status: required, lecture: 1}
    """
)


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A minimal repository layout with one valid course."""
    (tmp_path / "settings.yaml").write_text(
        (REPO / "settings.yaml").read_text(encoding="utf-8"), encoding="utf-8"
    )
    course = tmp_path / "courses" / "testcourse"
    for sub in ("slides", "readings", "exams", "notes", "admin"):
        (course / "sources" / sub).mkdir(parents=True)
    (course / "course.yaml").write_text(SAMPLE_COURSE, encoding="utf-8")
    (tmp_path / "state").mkdir()
    return tmp_path


PDF_BYTES = b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF\n"


def make_pdf(path: Path, pages: list[str]) -> Path:
    import pymupdf

    path.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open()
    for text in pages:
        page = doc.new_page()
        page.insert_text((72, 72), text, fontsize=11)
    doc.save(path)
    doc.close()
    return path


GRAPH = textwrap.dedent(
    """\
    concepts:
      - id: tc:returns
        title: Returns
        kind: definition
        prereqs: [shared:expectation]
        exam_weight: 2
        weight_reason: "Covered in lecture 1"
        lecture: 1
        sources: [{file: slides/L01.pdf, pages: [1]}]
        est_minutes: 10
        task_types: [recall]
      - id: tc:sdf
        title: Stochastic discount factor
        kind: model
        prereqs: [tc:returns]
        exam_weight: 3
        signals: [tc-s01]
        lecture: 1
        sources: [{file: slides/L01.pdf, pages: "2-3"}]
        est_minutes: 20
        task_types: [explain, calc]
      - id: tc:other
        title: Unrelated idea
        kind: mechanism
        exam_weight: 1
        weight_reason: "Background"
        lecture: 2
        sources: [{file: slides/L01.pdf, pages: [3]}]
    """
)

GLOSSARY = textwrap.dedent(
    """\
    - id: gross-return
      term: Gross return
      short: "Payoff divided by price, R = x / p."
      introduced_in: tc:returns
    - id: sdf
      term: Stochastic discount factor
      short: "The random variable m with p = E[m x]."
      introduced_in: tc:sdf
    - id: unrelated
      term: Unrelated term
      short: "Something from another branch."
      introduced_in: tc:other
    """
)

SHARED_GRAPH = textwrap.dedent(
    """\
    concepts:
      - id: shared:expectation
        title: Expected value
        kind: definition
        exam_weight: 1
        weight_reason: "Assumed background"
        diagnostic: true
    """
)

SHARED_GLOSSARY = textwrap.dedent(
    """\
    - id: expectation
      term: Expected value
      short: "The probability-weighted average of outcomes, E[x]."
      introduced_in: shared:expectation
    """
)

LESSON = textwrap.dedent(
    """\
    ---
    concept: tc:sdf
    title: Why prices are expected discounted payoffs
    est_minutes: 20
    ---
    :::: pretest {#b-pre}
    An asset pays off when you are already rich. Cheap or expensive?

    ::: answer
    Cheap: it pays when an extra euro is worth little.
    :::
    ::::

    ::: intuition {#b-int src="slides/L01.pdf:2"}
    The [[sdf|stochastic discount factor]] turns a payoff into a price; compare the [[gross-return]]
    and the [[expectation]]. A coffee costs EUR 5 and a sandwich EUR 10.
    :::

    ::: visual {#b-vis src="slides/L01.pdf:3"}
    ![Pricing kernel](figures/kernel.png)

    ```mermaid
    graph LR; m-->p
    ```
    :::

    :::: formal {#b-form src="slides/L01.pdf:2-3" examined=no}
    [definition] $p = E[m x]$.

    $$
    p = \\sum_s \\pi_s m_s x_s
    $$

    ::: why
    Because expectations are probability-weighted sums.
    :::
    ::::

    :::: check {#b-chk}
    1. What is $m$?

    ::: answer
    The stochastic discount factor.
    :::
    ::::

    ::: summary {#b-sum source=general}
    Prices are expected discounted payoffs.
    :::
    """
)

ITEMS = textwrap.dedent(
    """\
    - id: tc:sdf/01
      type: explain
      prompt: "Explain why p = E[m x]."
      answer: "Because ..."
      rubric: ["m discounts", "expectation over states"]
      sources: [{file: slides/L01.pdf, pages: [2]}]
    - id: tc:sdf/02
      type: calc
      stage: solo
      prompt: "Price a payoff of {{x}} with $m = {{m}}$."
      answer: "p = m * x = {{answer}}"
      generator: figures/src/gen_price.py
    """
)

GENERATOR = textwrap.dedent(
    """\
    def generate(rng):
        x = rng.randint(90, 110)
        m = round(rng.uniform(0.9, 0.99), 2)
        return {"prompt_vars": {"x": x, "m": m}, "answer": round(m * x, 2)}
    """
)


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def content_root(root: Path) -> Path:
    """``root`` plus a small but complete content set that validates cleanly."""
    course = root / "courses" / "testcourse"
    make_pdf(course / "sources" / "slides" / "L01.pdf", ["Returns R = x/p", "SDF p = E[mx]", "Kernel"])
    write(course / "graph.yaml", GRAPH)
    write(course / "glossary.yaml", GLOSSARY)
    write(course / "lessons" / "sdf.md", LESSON)
    write(course / "items" / "sdf.yaml", ITEMS)
    write(course / "figures" / "src" / "gen_price.py", GENERATOR)
    write(course / "figures" / "src" / "kernel.py", "# makes kernel.png\n")
    (course / "figures" / "kernel.png").write_bytes(
        bytes.fromhex(
            "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
            "1f15c4890000000d49444154789c6360000002000154a24f5d0000000049454e44ae426082"
        )
    )
    write(course / "sources_index.yaml", "- file: slides/L01.pdf\n  type: slides\n  lecture: 1\n  title: Lecture 1\n  pages: {1: Returns, 2-3: SDF}\n")
    write(course / "notation.yaml", "- symbol: m\n  meaning: stochastic discount factor\n  first: {file: slides/L01.pdf, page: 2}\n")
    write(root / "shared" / "graph.yaml", SHARED_GRAPH)
    write(root / "shared" / "glossary.yaml", SHARED_GLOSSARY)
    return root
