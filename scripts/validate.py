"""Validate all content. Exit code 0 = OK, 1 = errors found.

Usage:  uv run python scripts/validate.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.content.validate import validate_all  # noqa: E402


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    report = validate_all(ROOT)

    width = max((len(r[0]) for r in report.rows), default=10)
    print(f"{'Checked':<{width}}  Status  Detail")
    print(f"{'-' * width}  ------  ------")
    for what, status, detail in report.rows:
        print(f"{what:<{width}}  {status:<6}  {detail}")

    if report.warnings:
        print(f"\nWarnings ({len(report.warnings)}):")
        for f in report.warnings:
            print(f"  - {f.where}: {f.message}")
    if report.errors:
        print(f"\nErrors ({len(report.errors)}):")
        for f in report.errors:
            print(f"  - {f.where}: {f.message}")
        print("\nVALIDATION FAILED")
        return 1
    print(f"\nVALIDATION OK ({len(report.warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
