from __future__ import annotations

import datetime as dt

import pytest
import yaml

from app.content import courses as store
from app.content.courses import CourseError
from app.content.models import Course

from .conftest import PDF_BYTES


def test_load_sample(root):
    [entry] = store.load_courses(root)
    c = entry.course
    assert c.recordings == "no"  # unquoted YAML `no` is a boolean; accepted
    assert c.exam.closed_book is True
    assert c.days_to_exam(dt.date(2026, 10, 3)) == 16


def test_broken_course_becomes_error_entry(root):
    bad = root / "courses" / "broken"
    bad.mkdir()
    (bad / "course.yaml").write_text("id: broken\nprefix: [unclosed\n", encoding="utf-8")
    mismatch = root / "courses" / "other"
    mismatch.mkdir()
    (mismatch / "course.yaml").write_text("id: notother\nprefix: oth\ntitle: X\n", encoding="utf-8")
    entries = {e.folder: e for e in store.load_courses(root)}
    assert entries["testcourse"].ok
    assert not entries["broken"].ok and "YAML" in entries["broken"].error
    assert not entries["other"].ok and "does not match" in entries["other"].error


def test_create_and_delete(root):
    course = Course(id="econ", prefix="ec", title="Econometrics")
    folder = store.create_course(root, course)
    assert (folder / "course.yaml").exists()
    for sub in store.SOURCE_SUBFOLDERS:
        assert (folder / "sources" / sub / ".gitkeep").exists()
    loaded = store.get_course(root, "econ")
    assert loaded.ok and loaded.course.title == "Econometrics"

    with pytest.raises(CourseError):
        store.delete_course(root, "econ", "Econ")  # wrong confirmation
    assert folder.exists()
    store.delete_course(root, "econ", "econ")
    assert not folder.exists()


def test_create_rejects_duplicates(root):
    with pytest.raises(CourseError):
        store.create_course(root, Course(id="testcourse", prefix="zz", title="Dup"))
    with pytest.raises(CourseError):
        store.create_course(root, Course(id="new", prefix="tc", title="Dup prefix"))


def test_course_model_rules():
    with pytest.raises(Exception):
        Course(id="Bad Id", prefix="x", title="t")
    with pytest.raises(Exception):
        Course(id="ok", prefix="shared", title="t")
    with pytest.raises(Exception):
        Course(id="ok", prefix="ok", title="t", task_mix={"essay": 1.0})


def test_delete_refuses_path_escape(root):
    with pytest.raises(CourseError):
        store.delete_course(root, "..", "..")
    assert (root / "courses").exists()


def test_save_preserves_unicode_and_fields(root):
    entry = store.get_course(root, "testcourse")
    updated = entry.course.model_copy(update={"title": "Renamed"})
    store.save_course(root, updated)
    text = (root / "courses" / "testcourse" / "course.yaml").read_text(encoding="utf-8")
    assert "Σ and β" in text
    data = yaml.safe_load(text)
    assert data["title"] == "Renamed"
    assert data["recordings"] == "no"  # stays a string, not a boolean
    assert data["signals"][0]["id"] == "tc-s01"
    assert list(data)[:3] == ["id", "prefix", "code"]


def test_archive(root):
    store.set_status(root, "testcourse", "archived")
    assert store.get_course(root, "testcourse").course.status == "archived"


def test_upload_saves_into_subfolder(root):
    p = store.save_upload(root, "testcourse", "slides", "Lecture 1 – β.pdf", PDF_BYTES)
    assert p == root / "courses" / "testcourse" / "sources" / "slides" / "Lecture 1 – β.pdf"
    assert p.read_bytes() == PDF_BYTES
    p2 = store.save_upload(root, "testcourse", "slides", "Lecture 1 – β.pdf", PDF_BYTES)
    assert p2.name == "Lecture 1 – β (2).pdf"  # never overwrites
    assert store.list_sources(root / "courses" / "testcourse")["slides"] == [
        "Lecture 1 – β (2).pdf", "Lecture 1 – β.pdf",
    ]


def test_upload_rejects_bad_input(root):
    with pytest.raises(CourseError):
        store.save_upload(root, "testcourse", "videos", "a.pdf", PDF_BYTES)
    with pytest.raises(CourseError):
        store.save_upload(root, "testcourse", "slides", "a.docx", PDF_BYTES)
    with pytest.raises(CourseError):
        store.save_upload(root, "testcourse", "slides", "a.pdf", b"not a pdf")
    p = store.save_upload(root, "testcourse", "notes", "C:\\fakepath\\..\\x.pdf", PDF_BYTES)
    assert p.parent.name == "notes" and p.name == "x.pdf"


def test_resolve_source_blocks_traversal(root):
    store.save_upload(root, "testcourse", "slides", "a.pdf", PDF_BYTES)
    assert store.resolve_source(root, "testcourse", "slides/a.pdf").name == "a.pdf"
    with pytest.raises(CourseError):
        store.resolve_source(root, "testcourse", "../course.yaml")
