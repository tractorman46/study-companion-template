from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app import gitsync
from app.config import load_local
from app.main import countdown, create_app
from app.content.models import Course

from .conftest import PDF_BYTES


@pytest.fixture
def client(root):
    return TestClient(create_app(root))


@pytest.fixture
def ready(client, root):
    r = client.post("/setup", data={"name": "My Laptop"})
    assert r.status_code == 200
    return client


def test_first_run_asks_for_device(client, root):
    r = client.get("/", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/setup"
    r = client.get("/setup")
    assert "Device name" in r.text
    r = client.post("/setup", data={"name": "My Laptop"})
    assert load_local(root).device_id == "my-laptop"
    assert (root / "state" / "events-my-laptop.jsonl").exists()
    assert "Test Course" in r.text  # landed on Home


def test_device_name_taken_by_other_machine(client, root):
    (root / "state" / "events-desktop.jsonl").touch()
    r = client.post("/setup", data={"name": "desktop"})
    assert r.status_code == 400 and "already exists" in r.text
    assert load_local(root).device_id is None


def test_home_lists_courses_with_countdown(ready):
    r = ready.get("/")
    assert r.status_code == 200
    assert "Test Course" in r.text and "Sync" in r.text


def test_countdown_texts():
    import datetime as dt

    c = Course(id="x", prefix="x", title="X", exam={"date": "2026-10-19"})
    assert countdown(c, dt.date(2026, 10, 3)) == "16 days"
    assert countdown(c, dt.date(2026, 10, 18)) == "Tomorrow"
    assert countdown(c, dt.date(2026, 10, 19)) == "Today"
    assert countdown(c, dt.date(2026, 10, 20)) == "Exam passed"
    assert countdown(Course(id="y", prefix="y", title="Y"), dt.date(2026, 1, 1)) == "Exam date not set"


def test_create_edit_archive_delete(ready, root):
    r = ready.post("/courses/new", data={
        "id": "econ", "prefix": "ec", "title": "Econometrics", "exam_date": "2026-12-01",
        "closed_book": "yes", "recordings": "unknown", "exam_format": "written",
    })
    assert r.status_code == 200 and "Created course" in r.text
    assert (root / "courses" / "econ" / "sources" / "slides").is_dir()

    r = ready.post("/courses/new", data={"id": "Bad Id", "prefix": "q", "title": "x"})
    assert r.status_code == 400 and "Please fix" in r.text

    r = ready.get("/courses/econ/edit")
    assert 'value="Econometrics"' in r.text
    r = ready.post("/courses/econ/edit", data={"title": "Econometrics II", "status": "active",
                                                "exam_date": "", "closed_book": "no"})
    assert r.status_code == 200
    assert "Econometrics II" in r.text

    ready.post("/courses/econ/status", data={"status": "archived"})
    assert "Econometrics II" not in ready.get("/").text

    r = ready.post("/courses/econ/delete", data={"confirm": "wrong"})
    assert r.status_code == 400 and (root / "courses" / "econ").exists()
    r = ready.post("/courses/econ/delete", data={"confirm": "econ"})
    assert r.status_code == 200 and not (root / "courses" / "econ").exists()


def test_upload_and_serve(ready, root):
    r = ready.post(
        "/courses/testcourse/upload",
        data={"subfolder": "readings"},
        files=[("files", ("paper.pdf", PDF_BYTES, "application/pdf"))],
    )
    assert r.status_code == 200 and "Saved 1 file" in r.text
    assert (root / "courses" / "testcourse" / "sources" / "readings" / "paper.pdf").exists()
    r = ready.get("/sources/testcourse/readings/paper.pdf")
    assert r.status_code == 200 and r.content == PDF_BYTES
    assert ready.get("/sources/testcourse/../course.yaml").status_code == 404

    r = ready.post(
        "/courses/testcourse/upload",
        data={"subfolder": "readings"},
        files=[("files", ("notes.txt", b"hello", "text/plain"))],
    )
    assert "is not a PDF" in r.text


def test_broken_course_shows_error_card(ready, root):
    (root / "courses" / "broken").mkdir()
    (root / "courses" / "broken" / "course.yaml").write_text("::: nonsense", encoding="utf-8")
    for page in ("/", "/courses"):
        r = ready.get(page)
        assert r.status_code == 200 and "has a problem" in r.text


def test_sync_button(ready, monkeypatch):
    import datetime as dt

    monkeypatch.setattr(gitsync, "sync", lambda root, device: gitsync.GitResult(True, "pushed"))
    monkeypatch.setattr(gitsync, "status", lambda root: gitsync.SyncStatus(
        True, True, dt.datetime(2026, 10, 3, 14, 5, tzinfo=dt.timezone.utc), 0, 0))
    r = ready.post("/sync", headers={"HX-Request": "true"})
    assert r.status_code == 200 and "Synced: pushed" in r.text
    assert "Last synced" in r.text and "2026" in r.text and "everything pushed" in r.text


def test_content_pages(content_root):
    c = TestClient(create_app(content_root))
    c.post("/setup", data={"name": "laptop"})

    r = c.get("/c/testcourse")
    assert r.status_code == 200
    assert "Lecture 1" in r.text and 'href="/lessons/testcourse/sdf"' in r.text
    assert "(no lesson yet)" in r.text  # tc:returns has none

    r = c.get("/lessons/testcourse/sdf")
    assert r.status_code == 200
    assert "Why prices are expected discounted payoffs" in r.text
    assert 'class="tip"' in r.text and "#page=2" in r.text
    assert "Builds on:" in r.text and "Returns" in r.text
    assert "All sources for this lesson" in r.text

    assert c.get("/lessons/testcourse/returns").status_code == 200  # concept without lesson
    assert c.get("/lessons/testcourse/ghost", follow_redirects=False).status_code == 303
    assert c.get("/c/shared").status_code == 200

    fig = c.get("/content/testcourse/figures/kernel.png")
    assert fig.status_code == 200 and fig.content.startswith(b"\x89PNG")
    assert c.get("/content/testcourse/figures/..%2Fgraph.yaml").status_code == 404

    r = c.get("/courses")
    assert "Content status" in r.text
    assert "1 / 1" in r.text  # indexed
    assert "0 errors" in r.text


def test_broken_lesson_shows_error_card(content_root):
    (content_root / "courses" / "testcourse" / "lessons" / "sdf.md").write_text(
        "no frontmatter\n::: intuition\n", encoding="utf-8"
    )
    c = TestClient(create_app(content_root))
    c.post("/setup", data={"name": "laptop"})
    r = c.get("/lessons/testcourse/sdf")
    assert r.status_code == 200 and "This lesson has problems" in r.text
    assert "errors" in c.get("/courses").text


def test_startup_pull_failure_banner(root):
    app = create_app(root, startup_pull=gitsync.GitResult(False, "offline"))
    c = TestClient(app)
    c.post("/setup", data={"name": "laptop"})
    assert "Could not pull from git" in c.get("/").text
