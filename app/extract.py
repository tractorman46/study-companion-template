"""PDF extraction (SPEC 9): page PNGs + page text + a manifest that flags hard pages.

Output for ``courses/<id>/sources/slides/L01.pdf``:

    courses/<id>/extracted/L01/page-001.png
    courses/<id>/extracted/L01/page-001.txt
    courses/<id>/extracted/L01/manifest.json

``extracted/`` is gitignored and can always be regenerated.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

DPI = 150
LOW_TEXT_CHARS = 200  # fewer characters than this on a page with images/drawings = low text
MATH_GLYPHS_MIN = 8  # this many math/Greek glyphs = formula-heavy page
MANIFEST_VERSION = 3


@dataclass
class ExtractResult:
    file: str
    status: str  # "extracted", "unchanged", "error"
    pages: int = 0
    flagged: int = 0
    message: str = ""


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _is_math_glyph(ch: str) -> bool:
    cp = ord(ch)
    if 0x0370 <= cp <= 0x03FF:  # Greek
        return True
    if 0x2200 <= cp <= 0x22FF or 0x27C0 <= cp <= 0x27EF or 0x2980 <= cp <= 0x2AFF:  # operators
        return True
    if 0x1D400 <= cp <= 0x1D7FF:  # mathematical alphanumerics
        return True
    return unicodedata.category(ch) == "Sm" and ch not in "+<=>|~"


def page_flags(text: str, has_graphics: bool, scanned: bool = False) -> list[str]:
    """Why a page's text can't be trusted (empty list = text is fine)."""
    reasons = []
    if scanned:
        # Text from OCR: prose is mostly fine, formulas and tables are not.
        reasons.append("scanned")
    stripped = "".join(text.split())
    if len(stripped) < LOW_TEXT_CHARS and has_graphics:
        reasons.append("low_text")
    if sum(1 for ch in text if _is_math_glyph(ch)) >= MATH_GLYPHS_MIN:
        reasons.append("math")
    garbled = sum(1 for ch in text if ch == "�" or 0xE000 <= ord(ch) <= 0xF8FF)
    # Fonts with a custom encoding extract as punctuation soup ("%&'(") with almost
    # no letters. Number-heavy tables still have well over 5% letters.
    letter_share = sum(ch.isalpha() for ch in stripped) / len(stripped) if len(stripped) >= 40 else 1.0
    if garbled >= 3 or letter_share < 0.05:
        reasons.append("garbled")
    return reasons


def is_scanned(page) -> bool:  # noqa: ANN001 (pymupdf.Page)
    """A page that is essentially one big image (a scan, possibly with an OCR text layer)."""
    area = page.rect.width * page.rect.height
    if area <= 0:
        return False
    for info in page.get_image_info():
        x0, y0, x1, y1 = info["bbox"]
        if (x1 - x0) * (y1 - y0) / area > 0.6:
            return True
    return False


def out_dir_for(course_dir: Path, pdf: Path) -> Path:
    return course_dir / "extracted" / pdf.stem


def extract_pdf(course_dir: Path, pdf: Path, force: bool = False) -> ExtractResult:
    import pymupdf

    rel = pdf.relative_to(course_dir / "sources").as_posix()
    out = out_dir_for(course_dir, pdf)
    manifest_path = out / "manifest.json"
    digest = sha256_of(pdf)
    if manifest_path.exists() and not force:
        try:
            old = json.loads(manifest_path.read_text(encoding="utf-8"))
            if old.get("sha256") == digest and old.get("version") == MANIFEST_VERSION:
                return ExtractResult(rel, "unchanged", old.get("page_count", 0), len(old.get("flagged", [])))
            if old.get("file") not in (None, rel):
                return ExtractResult(
                    rel, "error",
                    message=f"extracted/{pdf.stem}/ already holds '{old.get('file')}'; rename one of the two files",
                )
        except (json.JSONDecodeError, OSError):
            pass

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    pages_info = []
    try:
        with pymupdf.open(pdf) as doc:
            for i, page in enumerate(doc, start=1):
                text = page.get_text("text")
                (out / f"page-{i:03d}.txt").write_text(text, encoding="utf-8", newline="\n")
                page.get_pixmap(dpi=DPI).save(out / f"page-{i:03d}.png")
                has_graphics = bool(page.get_images()) or bool(page.get_drawings())
                reasons = page_flags(text, has_graphics, is_scanned(page))
                pages_info.append({"page": i, "chars": len("".join(text.split())), "reasons": reasons})
            page_count = doc.page_count
    except Exception as e:  # damaged or encrypted PDFs
        shutil.rmtree(out, ignore_errors=True)
        return ExtractResult(rel, "error", message=str(e))

    flagged = [{"page": p["page"], "reasons": p["reasons"]} for p in pages_info if p["reasons"]]
    manifest = {
        "version": MANIFEST_VERSION,
        "file": rel,
        "sha256": digest,
        "page_count": page_count,
        "dpi": DPI,
        "extracted_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "flagged": flagged,
        "pages": pages_info,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    return ExtractResult(rel, "extracted", page_count, len(flagged))


def find_pdfs(course_dir: Path) -> list[Path]:
    src = course_dir / "sources"
    return sorted(p for p in src.rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")


def extraction_state(course_dir: Path, pdf: Path) -> str:
    """'extracted', 'stale' (file changed since) or 'missing'. Cheap: compares size+mtime first."""
    manifest_path = out_dir_for(course_dir, pdf) / "manifest.json"
    if not manifest_path.exists():
        return "missing"
    try:
        m = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return "missing"
    if m.get("version") != MANIFEST_VERSION:
        return "stale"
    if manifest_path.stat().st_mtime >= pdf.stat().st_mtime:
        return "extracted"
    return "extracted" if m.get("sha256") == sha256_of(pdf) else "stale"
