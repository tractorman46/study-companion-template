from __future__ import annotations

import json
import subprocess
import sys

from app.extract import extract_pdf, extraction_state, page_flags

from .conftest import REPO, make_pdf


def test_page_flags():
    assert page_flags("plenty of ordinary words " * 20, has_graphics=True) == []
    assert page_flags("Figure 1", has_graphics=True) == ["low_text"]
    assert page_flags("Figure 1", has_graphics=False) == []
    assert "math" in page_flags("α β γ δ ∑ ∫ ≤ ≥ σ μ " + "text " * 50, has_graphics=False)
    assert "garbled" in page_flags("���" + "text " * 50, has_graphics=False)
    # custom-encoded fonts: punctuation soup with no letters
    assert "garbled" in page_flags("%&'( !\" # $ +, -./0 " * 10, has_graphics=False)
    # a numeric table is fine
    assert page_flags("Table 2 Size 0.31 0.62 0.84 1.09 1.80 " * 10, has_graphics=False) == []


def test_extract_writes_pages_and_manifest(root):
    course = root / "courses" / "testcourse"
    pdf = make_pdf(course / "sources" / "slides" / "L01.pdf", ["Hello world " * 30, "Second page " * 30])
    assert extraction_state(course, pdf) == "missing"
    r = extract_pdf(course, pdf)
    assert r.status == "extracted" and r.pages == 2
    out = course / "extracted" / "L01"
    assert (out / "page-001.png").stat().st_size > 0
    assert "Hello world" in (out / "page-001.txt").read_text(encoding="utf-8")
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["file"] == "slides/L01.pdf" and manifest["page_count"] == 2
    assert extraction_state(course, pdf) == "extracted"

    again = extract_pdf(course, pdf)
    assert again.status == "unchanged"

    make_pdf(pdf, ["Changed " * 30])  # new content -> re-extracted
    r3 = extract_pdf(course, pdf)
    assert r3.status == "extracted" and r3.pages == 1
    assert not (out / "page-002.txt").exists()


def test_scanned_page_is_flagged(root):
    import pymupdf

    course = root / "courses" / "testcourse"
    pdf = course / "sources" / "readings" / "scan.pdf"
    doc = pymupdf.open()
    page = doc.new_page()
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 50, 70), False)
    pix.clear_with(200)
    page.insert_image(page.rect, pixmap=pix)
    page.insert_text((72, 72), "OCR layer text " * 40, fontsize=8)
    doc.save(pdf)
    doc.close()
    r = extract_pdf(course, pdf)
    manifest = json.loads((course / "extracted" / "scan" / "manifest.json").read_text(encoding="utf-8"))
    assert r.flagged == 1 and "scanned" in manifest["flagged"][0]["reasons"]


def test_cli_rejects_unknown_course():
    p = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "extract.py", ), "no-such-course"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert p.returncode == 1 and "No course" in p.stdout
