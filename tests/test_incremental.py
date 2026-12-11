"""Content that arrives over time: schedules, readings uploaded later, lessons awaiting sources."""

from __future__ import annotations

import yaml
from fastapi.testclient import TestClient

from app.content.loader import load_library
from app.content.validate import Report, validate_all, validate_content
from app.main import create_app
from app.views import build_content_status, build_course_content

from .conftest import make_pdf, write


def course(root):
    return root / "courses" / "testcourse"


def edit_course(root, fn):
    path = course(root) / "course.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    fn(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def set_pending(root, refs):
    path = course(root) / "lessons" / "sdf.md"
    text = path.read_text(encoding="utf-8")
    pending = "pending_sources: [" + ", ".join(f'"{r}"' for r in refs) + "]\n"
    path.write_text(text.replace("est_minutes: 20\n", "est_minutes: 20\n" + pending, 1), encoding="utf-8")


def findings(root, level):
    return [f.message for f in validate_all(root).findings if f.level == level]


def test_schedule_shows_future_lectures(content_root):
    edit_course(content_root, lambda d: d.update(lectures=[
        {"n": 1, "date": "2026-09-02", "title": "Risk and return"},
        {"n": 2, "title": "CAPM"},
        {"n": 3, "title": "Anomalies"},
    ]))
    lib = load_library(content_root)
    groups = build_course_content(lib, lib.sets["testcourse"])
    labels = [g.label for g in groups]
    assert labels[:3] == ["Lecture 1: Risk and return", "Lecture 2: CAPM", "Lecture 3: Anomalies"]
    assert groups[2].note == "Slides not uploaded yet."
    report = Report()
    lib = validate_content(content_root, report)
    st = build_content_status(lib, report, "testcourse", course(content_root))
    assert [(l.n, l.has_slides, l.concepts) for l in st.lectures] == [(1, True, 2), (2, False, 1), (3, False, 0)]


def test_duplicate_lecture_and_missing_reading_file(content_root):
    edit_course(content_root, lambda d: d.update(
        lectures=[{"n": 1}, {"n": 1}],
        readings=[{"ref": "Book ch.1", "status": "required", "lecture": 1, "file": "readings/missing.pdf"}],
    ))
    errs = findings(content_root, "error")
    assert any("listed twice" in e for e in errs)
    assert any("file not found: sources/readings/missing.pdf" in e for e in errs)


def test_pending_reading_lifecycle(content_root):
    # 1. Lesson written before the reading exists: fine, no warning.
    set_pending(content_root, ["Some book ch.1"])
    assert findings(content_root, "error") == []
    assert not any("now available" in w for w in findings(content_root, "warning"))
    lib = load_library(content_root)
    report = Report()
    st = build_content_status(validate_content(content_root, report, lib), report, "testcourse", course(content_root))
    assert st.readings_available == 0 and st.pending[0].waiting_for == ["Some book ch.1"]

    # 2. The user uploads it and /ingest links it: the validator asks for a revision.
    make_pdf(course(content_root) / "sources" / "readings" / "book.pdf", ["chapter 1"])
    edit_course(content_root, lambda d: d["readings"][0].update(file="readings/book.pdf"))
    assert any("now available" in w for w in findings(content_root, "warning"))
    report = Report()
    lib = validate_content(content_root, report)
    st = build_content_status(lib, report, "testcourse", course(content_root))
    assert st.readings_available == 1 and st.pending[0].now_available == ["Some book ch.1"]

    c = TestClient(create_app(content_root))
    c.post("/setup", data={"name": "laptop"})
    assert "/refresh testcourse" in c.get("/courses").text
    assert "Written before these assigned readings" in c.get("/lessons/testcourse/sdf").text


def test_unknown_pending_ref_is_an_error(content_root):
    set_pending(content_root, ["No such reading"])
    assert any("not a reading ref" in e for e in findings(content_root, "error"))


def test_revised_banner_and_connections_block(content_root):
    path = course(content_root) / "lessons" / "sdf.md"
    text = path.read_text(encoding="utf-8").replace(
        "est_minutes: 20\n", "est_minutes: 20\nrevised: 2026-10-04\nrevision_note: Added the Cochrane derivation\n", 1)
    text += "\n::: connections {#b-conn}\nUsed again in lecture 2.\n:::\n"
    write(path, text)
    assert findings(content_root, "error") == []
    c = TestClient(create_app(content_root))
    c.post("/setup", data={"name": "laptop"})
    html = c.get("/lessons/testcourse/sdf").text
    assert "Added the Cochrane derivation" in html
    assert "Connections and common mistakes" in html
