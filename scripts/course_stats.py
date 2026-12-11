"""Compare the courses' materials, as input for /assess-difficulty.

Run: uv run python scripts/course_stats.py

Prints one table row per course: lectures, slide and reading pages, words per slide page,
how mathematical the slides are, exam format and size of the concept graph. It reads only
the PDFs' text layer (PyMuPDF), plus extract.py's page flags where they exist, so it is cheap. Numbers are
indicators for a human judgement, not a difficulty score.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import json

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parent.parent
# Characters and patterns that signal formulas: Greek letters, operators, sub/superscripts.
MATH_RE = re.compile(r"[α-ωΑ-Ω∑∏∫√∂≤≥≈≠±×÷∞→⇒∈′ˆ¯]|[=<>]\s*[-\w(]|\^|_\{|\b(?:cov|var|ln|exp|max|min|lim)\b")
MATH_PAGE_HITS = 6  # a page with at least this many formula signals counts as a "math page"


def flagged_pages(path: Path) -> set[int]:
    """Pages that scripts/extract.py flagged as formulas or unreadable font (if it has run):
    formulas typeset in custom fonts are invisible to the text layer."""
    manifest = path.parents[2] / "extracted" / path.stem / "manifest.json"
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except Exception:
        return set()
    return {f["page"] for f in data.get("flagged", []) if {"math", "garbled"} & set(f.get("reasons", []))}


def pdf_stats(path: Path) -> tuple[int, int, int]:
    """(pages, words, math pages) of one PDF; zeros if it cannot be read."""
    flagged = flagged_pages(path)
    try:
        with pymupdf.open(path) as doc:
            pages = words = math_pages = 0
            for i, page in enumerate(doc, start=1):
                text = page.get_text()
                pages += 1
                words += len(text.split())
                if i in flagged or len(MATH_RE.findall(text)) >= MATH_PAGE_HITS:
                    math_pages += 1
            return pages, words, math_pages
    except Exception:
        return 0, 0, 0


def folder_stats(folder: Path) -> tuple[int, int, int, int]:
    files = sorted(folder.glob("*.pdf")) if folder.exists() else []
    totals = [0, 0, 0]
    for f in files:
        for i, v in enumerate(pdf_stats(f)):
            totals[i] += v
    return len(files), *totals


def course_row(course_dir: Path) -> dict:
    cfg = yaml.safe_load((course_dir / "course.yaml").read_text(encoding="utf-8")) or {}
    graph_path = course_dir / "graph.yaml"
    concepts = (yaml.safe_load(graph_path.read_text(encoding="utf-8")) or {}).get("concepts", []) if graph_path.exists() else []
    src = course_dir / "sources"
    n_sl, sl_pages, sl_words, sl_math = folder_stats(src / "slides")
    n_rd, rd_pages, rd_words, rd_math = folder_stats(src / "readings")
    n_ex, ex_pages, _, ex_math = folder_stats(src / "exams")
    readings = cfg.get("readings", [])
    required = [r for r in readings if r.get("status") == "required"]
    exam = cfg.get("exam", {}) or {}
    return {
        "course": cfg.get("id", course_dir.name),
        "lectures": len(cfg.get("lectures", [])),
        "slide files": n_sl,
        "slide pages": sl_pages,
        "words/slide page": round(sl_words / sl_pages) if sl_pages else 0,
        "math slide pages": f"{sl_math} ({sl_math / sl_pages:.0%})" if sl_pages else "0",
        "required readings": f"{sum(1 for r in required if r.get('file'))}/{len(required)} uploaded",
        "reading pages": rd_pages,
        "math reading pages": f"{rd_math / rd_pages:.0%}" if rd_pages else "-",
        "exam files": f"{n_ex} ({ex_pages} p, {ex_math / ex_pages:.0%} math)" if ex_pages else str(n_ex),
        "exam format": ", ".join(x for x in [
            exam.get("format") or "?",
            "closed book" if exam.get("closed_book") else ("open book" if exam.get("closed_book") is False else ""),
            "formula sheet" if exam.get("formula_sheet") else ""] if x),
        "exam date": str(exam.get("date") or "?"),
        "concepts built": len(concepts),
        "weight-3 share": f"{sum(1 for c in concepts if c.get('exam_weight') == 3) / len(concepts):.0%}" if concepts else "-",
        "current estimate": (cfg.get("difficulty_estimate") or {}).get("level", "-"),
    }


def main() -> int:
    dirs = sorted(d for d in (ROOT / "courses").iterdir() if (d / "course.yaml").exists())
    if not dirs:
        print("No courses found.")
        return 1
    rows = [course_row(d) for d in dirs]
    keys = list(rows[0])
    # Transposed table: one column per course reads better with many indicators.
    print("| indicator | " + " | ".join(str(r["course"]) for r in rows) + " |")
    print("|---|" + "---|" * len(rows))
    for k in keys[1:]:
        print(f"| {k} | " + " | ".join(str(r[k]) for r in rows) + " |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
