"""Extract course PDFs into page images + text, flagging pages that need image reading.

Usage:
    uv run python scripts/extract.py <course>            # all new or changed PDFs
    uv run python scripts/extract.py <course> new        # same as above
    uv run python scripts/extract.py <course> <file>     # one file, e.g. slides/L01.pdf
    uv run python scripts/extract.py <course> --force    # redo everything
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.extract import extract_pdf, find_pdfs  # noqa: E402


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("course")
    parser.add_argument("file", nargs="?", default="new")
    parser.add_argument("--force", action="store_true", help="re-extract even if unchanged")
    args = parser.parse_args()

    course_dir = ROOT / "courses" / args.course
    if not (course_dir / "course.yaml").is_file():
        print(f"No course '{args.course}' (expected courses/{args.course}/course.yaml)")
        return 1

    if args.file == "new":
        pdfs = find_pdfs(course_dir)
    else:
        candidate = Path(args.file)
        options = [candidate, course_dir / "sources" / candidate, ROOT / candidate]
        found = next((p.resolve() for p in options if p.is_file()), None)
        if found is None or not found.is_relative_to((course_dir / "sources").resolve()):
            print(f"File not found inside courses/{args.course}/sources/: {args.file}")
            return 1
        pdfs = [found]

    if not pdfs:
        print(f"No PDFs in courses/{args.course}/sources/")
        return 0

    stems: dict[str, Path] = {}
    errors = 0
    for pdf in pdfs:
        if pdf.stem in stems and stems[pdf.stem] != pdf:
            print(f"[ERROR] {pdf.name}: same name as {stems[pdf.stem]}; rename one so their extracted folders don't collide")
            errors += 1
            continue
        stems[pdf.stem] = pdf
        r = extract_pdf(course_dir, pdf, force=args.force)
        if r.status == "error":
            errors += 1
            print(f"[ERROR] {r.file}: {r.message}")
        elif r.status == "unchanged":
            print(f"[skip ] {r.file} (unchanged, {r.pages} pages)")
        else:
            print(f"[done ] {r.file}: {r.pages} pages, {r.flagged} flagged for image reading")
    print(f"\nOutput: courses/{args.course}/extracted/<file name>/ (page PNGs, text, manifest.json)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
