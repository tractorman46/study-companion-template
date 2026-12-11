from __future__ import annotations

import subprocess
import sys

from app.content.validate import validate_all

from .conftest import REPO


def test_sample_root_is_valid(root):
    report = validate_all(root)
    assert report.ok, report.errors


def test_real_repository_is_valid():
    report = validate_all(REPO)
    assert report.ok, report.errors


def test_bad_course_fails(root):
    (root / "courses" / "testcourse" / "course.yaml").write_text(
        "id: testcourse\nprefix: tc\ntitle: X\nstatus: maybe\n", encoding="utf-8"
    )
    report = validate_all(root)
    assert not report.ok
    assert any("status" in f.message for f in report.errors)


def test_duplicate_prefix_fails(root):
    other = root / "courses" / "other"
    other.mkdir()
    (other / "course.yaml").write_text("id: other\nprefix: tc\ntitle: Other\n", encoding="utf-8")
    report = validate_all(root)
    assert any("prefix 'tc'" in f.message for f in report.errors)


def test_bad_settings_fail(root):
    (root / "settings.yaml").write_text("availability_minutes: {mon: 10}\n", encoding="utf-8")
    assert not validate_all(root).ok


def test_bad_event_lines_only_warn(root):
    (root / "state" / "events-x.jsonl").write_text("garbage\n", encoding="utf-8")
    report = validate_all(root)
    assert report.ok and report.warnings


def test_script_exit_code():
    p = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "validate.py")],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert p.returncode == 0, p.stdout + p.stderr
    assert "VALIDATION OK" in p.stdout
