"""Phase 4 pages: Home, session runner (with diagnostic and skip), summary, calendar, settings."""

from __future__ import annotations

import re

import pytest
import yaml
from fastapi.testclient import TestClient

from app.main import create_app
from app.state.events import load_state


@pytest.fixture
def client(content_root):
    # Exam far enough away for a normal (not final-mode) plan.
    path = content_root / "courses" / "testcourse" / "course.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["exam"]["date"] = "2027-01-15"
    path.write_text(yaml.safe_dump(data), encoding="utf-8")
    # The fixture's first concept (tc:returns, needed by tc:sdf) gets a lesson, so something is learnable.
    (content_root / "courses" / "testcourse" / "lessons" / "returns.md").write_text(
        "---\nconcept: tc:returns\ntitle: Returns\n---\n:::: check {#b-chk}\n1. What is a return?\n\n"
        "::: answer\nPayoff over price, minus one.\n:::\n::::\n", encoding="utf-8")
    c = TestClient(create_app(content_root))
    c.post("/setup", data={"name": "laptop"})
    return c


def state(root):
    return load_state(root / "state")[0]


def start(client) -> str:
    r = client.post("/session/start", data={"length": "90"}, follow_redirects=False)
    assert r.status_code == 303
    return r.headers["location"].rsplit("/", 1)[-1]


def test_home_shows_session_with_reasons(client):
    html = client.get("/").text
    assert "Next session" in html and 'action="/session/start"' in html
    steps = re.findall(r'class="plan-step kind-(\w+)"', html)
    assert steps[:2] == ["diagnostic", "learn"]  # shared:expectation is unchecked background
    reasons = re.findall(r'<div class="step-reason small">([^<]+)</div>', html)
    assert len(reasons) == len(steps) and all(r.strip() for r in reasons)
    assert "/?length=25" in client.get("/").text
    assert client.get("/?length=25").status_code == 200


def test_home_star_lists_session_lessons(client):
    """The Home star gets every course and every lesson the session touches, with lesson links."""
    import json
    html = client.get("/").text
    data = json.loads(re.search(r'<script type="application/json" id="star-data">(.*?)</script>', html, re.S).group(1))
    assert [c["key"] for c in data["courses"]] == ["testcourse"]
    by_id = {l["id"]: l for l in data["lessons"]}
    assert by_id["tc:returns"]["url"] == "/lessons/testcourse/returns"
    assert by_id["tc:returns"]["kind"] == "learn" and by_id["tc:returns"]["course"] == "testcourse"
    assert by_id["shared:expectation"]["kind"] == "diagnostic"
    assert len(by_id) == len(data["lessons"])  # each lesson once


def test_full_session_flow(client, content_root):
    sid = start(client)
    ev = next(s for s in state(content_root).sessions if s.type == "session_start")
    kinds = [s["kind"] for s in ev.planned_steps]
    assert kinds[0] == "diagnostic"

    page = client.get(f"/session/{sid}").text
    assert f"/session/{sid}/diagnostic/0" in page and "Skip this step" in page

    # Diagnostic: must answer every concept; "know" records a known=True event.
    r = client.post(f"/session/{sid}/diagnostic/0", data={})
    assert "Answer every concept" in r.text
    client.post(f"/session/{sid}/diagnostic/0", data={"c::shared:expectation": "know"})
    assert state(content_root).known["shared:expectation"] is True

    page = client.get(f"/session/{sid}").text
    learn_link = re.search(r'href="(/lessons/testcourse/\w+\?session=\w+)"', page).group(1)
    lesson = client.get(learn_link).text
    assert "Part of your session" in lesson and f'value="/session/{sid}/next"' in lesson
    assert "Done · next step" in lesson
    slug = learn_link.split("/")[3].split("?")[0]
    r = client.post(f"/lessons/testcourse/{slug}/done",
                    data={"check_correct": "1", "check_total": "1", "duration_s": "600", "next": f"/session/{sid}/next"},
                    follow_redirects=False)
    assert r.headers["location"].startswith(f"/session/{sid}/next")
    r = client.get(r.headers["location"])
    assert "Lesson done" in r.text  # the message carries over to wherever "next" leads

    # Skip whatever comes next (if anything), with a reason.
    page = client.get(f"/session/{sid}").text
    first = None
    while (m := re.search(r'name="step" value="(\d+)"', page)):
        idx = int(m.group(1))
        first = idx if first is None else first
        client.post(f"/session/{sid}/skip", data={"step": str(idx), "reason": "not_now"})
        page = client.get(f"/session/{sid}").text
    if first is not None:
        skips = [s for s in state(content_root).skips if getattr(s, "session_id", None) == sid]
        assert skips and skips[0].reason == "not_now" and skips[0].step == first
    page = client.get(f"/session/{sid}").text
    assert "Finish and see the summary" in page

    r = client.post(f"/session/{sid}/end")
    assert "Session summary" in r.text and "Lessons finished" in r.text and "Background check: 1 known" in r.text
    end = next(s for s in state(content_root).sessions if s.type == "session_end")
    assert 0 in end.completed_steps and 1 in end.completed_steps
    # ended sessions go straight to the summary
    assert "Session summary" in client.get(f"/session/{sid}").text


def test_plan_changes_after_a_session(client, content_root):
    before = re.findall(r"<strong>([^<]+)</strong>", client.get("/").text)
    sid = start(client)
    client.post(f"/session/{sid}/diagnostic/0", data={"c::shared:expectation": "know"})
    ev = next(s for s in state(content_root).sessions if s.type == "session_start")
    learn = next(s for s in ev.planned_steps if s["kind"] == "learn")
    slug = learn["concept"].split(":")[1]
    client.post(f"/lessons/testcourse/{slug}/done", data={"check_correct": "1", "check_total": "1", "duration_s": "60"})
    client.post(f"/session/{sid}/end")
    after = re.findall(r"<strong>([^<]+)</strong>", client.get("/").text)
    assert before != after


def test_irrelevant_skip_is_recorded_for_the_concept(client, content_root):
    sid = start(client)
    ev = next(s for s in state(content_root).sessions if s.type == "session_start")
    i = next(n for n, s in enumerate(ev.planned_steps) if s["kind"] == "learn")
    client.post(f"/session/{sid}/skip", data={"step": str(i), "reason": "irrelevant"})
    skip = state(content_root).skips[-1]
    assert skip.reason == "irrelevant" and skip.target == ev.planned_steps[i]["concept"]


def test_settings_page_saves(client, content_root):
    assert "Study minutes available per weekday" in client.get("/settings").text
    form = {f"avail_{d}": "30" for d in ("mon", "tue", "wed", "thu", "fri", "sat", "sun")}
    form.update(avail_wed="0", default_session_minutes="25", lenience_days="1", final_mode_days="3",
                desired_retention="0.9", final_mode_retention="0.95")
    r = client.post("/settings", data=form)
    assert "Settings saved" in r.text
    saved = yaml.safe_load((content_root / "settings.yaml").read_text(encoding="utf-8"))
    assert saved["availability_minutes"]["wed"] == 0 and saved["default_session_minutes"] == 25
    bad = dict(form, default_session_minutes="1")
    assert client.post("/settings", data=bad).status_code == 400


def test_settings_page_saves_course_difficulty(client, content_root):
    page = client.get("/settings").text
    assert "How hard each course is for you" in page and 'name="diff_testcourse"' in page
    form = {f"avail_{d}": "30" for d in ("mon", "tue", "wed", "thu", "fri", "sat", "sun")}
    form.update(default_session_minutes="50", lenience_days="2", final_mode_days="4",
                desired_retention="0.9", final_mode_retention="0.95", diff_testcourse="4")
    assert "Settings saved" in client.post("/settings", data=form).text
    saved = yaml.safe_load((content_root / "settings.yaml").read_text(encoding="utf-8"))
    assert saved["course_difficulty"] == {"testcourse": 4}
    form["diff_testcourse"] = ""  # back to "not set"
    client.post("/settings", data=form)
    saved = yaml.safe_load((content_root / "settings.yaml").read_text(encoding="utf-8"))
    assert saved["course_difficulty"] == {}


def test_calendar_and_export(client, content_root):
    html = client.get("/calendar").text
    assert "Until your exams" in html and html.count("<tr") >= 15
    r = client.post("/calendar/export")
    assert "Saved exports/plan.ics" in r.text
    text = (content_root / "exports" / "plan.ics").read_text(encoding="utf-8")
    assert text.startswith("BEGIN:VCALENDAR")
    dl = client.get("/calendar.ics")
    assert dl.headers["content-type"].startswith("text/calendar")


def test_next_opens_the_current_step(client, content_root):
    sid = start(client)
    page = client.get(f"/session/{sid}").text
    assert f'href="/session/{sid}/next"' in page and "Start" in page
    # The first step is the diagnostic: "next" opens it directly.
    r = client.get(f"/session/{sid}/next", follow_redirects=False)
    assert r.headers["location"] == f"/session/{sid}/diagnostic/0"
    # Submitting it goes straight on to the following step, not back to the overview.
    r = client.post(f"/session/{sid}/diagnostic/0", data={"c::shared:expectation": "know"}, follow_redirects=False)
    assert r.headers["location"].startswith(f"/session/{sid}/next")
    r = client.get(r.headers["location"], follow_redirects=False)
    assert r.headers["location"].startswith("/lessons/testcourse/") and f"session={sid}" in r.headers["location"]
    assert "Next step" in client.get(f"/session/{sid}").text
    # With every step skipped, "next" returns to the overview to finish.
    page = client.get(f"/session/{sid}").text
    while (m := re.search(r'name="step" value="(\d+)"', page)):
        client.post(f"/session/{sid}/skip", data={"step": m.group(1), "reason": "not_now"})
        page = client.get(f"/session/{sid}").text
    r = client.get(f"/session/{sid}/next", follow_redirects=False)
    assert r.headers["location"].startswith(f"/session/{sid}?")
    assert "Finish and see the summary" in client.get(r.headers["location"]).text
