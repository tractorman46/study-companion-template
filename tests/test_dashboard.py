"""Progress page (app/dashboard.py): remaining work, needed pace, exam-prep reserve, deadlines."""

from __future__ import annotations

import datetime as dt
import json

import pytest
import yaml

from app.dashboard import build_dashboard, default_prep_hours, expected_reviews
from app.study import load_study
from tests.test_planner import NOW, make_course, settings, strip_private


def study_at(root, s, events=()):
    for g in root.glob("courses/*/graph.yaml"):
        data = yaml.safe_load(g.read_text(encoding="utf-8"))
        data["concepts"] = strip_private(data["concepts"])
        g.write_text(yaml.safe_dump(data), encoding="utf-8")
    (root / "settings.yaml").write_text(yaml.safe_dump(s.model_dump(mode="json")), encoding="utf-8")
    (root / "state").mkdir(exist_ok=True)
    with (root / "state" / "events-laptop.jsonl").open("w", encoding="utf-8") as f:
        for i, e in enumerate(events):
            f.write(json.dumps({"id": f"e{i}", "device": "laptop", **e}) + "\n")
    st = load_study(root)
    st.now = NOW
    return st


def lesson_done(concept, course, ts, minutes):
    return {"ts": ts.isoformat(), "type": "lesson_done", "course": course, "concept": concept,
            "check_correct": 1, "check_total": 1, "duration_s": minutes * 60}


def test_expected_reviews_grow_with_time_and_shrink_with_interval():
    assert expected_reviews(0, 1) == 0
    assert expected_reviews(10, 1) > expected_reviews(5, 1) > 0
    assert expected_reviews(10, 10) < expected_reviews(10, 1)


def test_default_prep_hours_counts_practice_papers(tmp_path):
    class CS:
        sources_index = []

    class E:
        def __init__(self, f, t="exam"):
            self.file, self.type = f, t

    cs = CS()
    assert default_prep_hours(cs) == 2 * 3 + 3  # at least 2 papers assumed
    cs.sources_index = [E(f"exams/{i}.pdf") for i in range(5)] + [E("exams/Formula list.pdf")]
    assert default_prep_hours(cs) == 3 * 3 + 3  # at most 3 papers
    cs.sources_index = [E("exams/a.pdf"), E("exams/b.pdf"), E("exams/c.pdf"), E("exams/Formula list.pdf"),
                        E("slides/L01.pdf", "slides")]
    assert default_prep_hours(cs) == 3 * 3 + 3


def test_pace_prep_window_and_deadlines(tmp_path):
    # Monday 5 Oct; early exam Sat 10 Oct, late exam Thu 15 Oct; 300 min every day.
    make_course(tmp_path, "early", "ea", "2026-10-10", [{"id": "ea:a", "est_minutes": 50}])
    make_course(tmp_path, "late", "la", "2026-10-15", [{"id": "la:b", "est_minutes": 100}],
                lectures=[{"n": 1}, {"n": 2}])
    s = settings(300, exam_prep_days=2, exam_prep_hours={"late": 1.5})
    d = build_dashboard(study_at(tmp_path, s))
    early, late = d.courses  # earliest exam first
    assert early.key == "early" and late.key == "late"
    assert early.prep_start == dt.date(2026, 10, 8)
    assert early.material_days == 3 and early.prep_days == 2
    assert early.prep == default_prep_hours(type("CS", (), {"sources_index": []})) * 60
    assert not early.prep_from_settings
    assert late.prep == 90 and late.prep_from_settings
    assert late.future_lectures == 1 and late.lessons_unwritten > 0
    assert early.lessons_ready > 0 and early.drills > 0 and early.reviews > 0
    assert early.material_per_day == pytest.approx(early.material / 3)
    assert early.status == "idle"  # nothing studied yet
    # Deadlines are cumulative, earliest exam first.
    assert [x.date for x in d.deadlines] == [dt.date(2026, 10, 10), dt.date(2026, 10, 15)]
    assert d.deadlines[0].needed == pytest.approx(early.remaining)
    assert d.deadlines[1].needed == pytest.approx(early.remaining + late.remaining)
    assert d.deadlines[0].available == 5 * 300
    assert d.available_per_day == 300


def test_recent_pace_projects_finish(tmp_path):
    make_course(tmp_path, "c", "c", "2026-11-30", [{"id": f"c:x{i}", "est_minutes": 20} for i in range(4)])
    s = settings(60)
    slow = study_at(tmp_path, s, [lesson_done("c:x0", "c", NOW - dt.timedelta(days=2), 1)])
    cp = build_dashboard(slow).courses[0]
    assert cp.learned == 1 and 0 < cp.fraction < 1
    assert cp.recent_minutes == pytest.approx(1)
    assert cp.too_slow and cp.status == "behind"  # 1 minute a week never gets there
    fast = study_at(tmp_path, s, [lesson_done("c:x0", "c", NOW - dt.timedelta(days=2), 300)])
    cp = build_dashboard(fast).courses[0]
    assert cp.finish is not None and cp.finish <= cp.prep_start and cp.status == "ok"
    # Steady-pace marker: from the first study day to the start of exam prep.
    assert cp.expected_fraction is not None and 0 < cp.expected_fraction < 1


def test_progress_page_renders(tmp_path):
    from fastapi.testclient import TestClient

    from app.main import create_app

    # The page uses the real clock, so the exam must stay in the future.
    exam = (dt.date.today() + dt.timedelta(days=30)).isoformat()
    make_course(tmp_path, "c", "c", exam, [{"id": "c:x", "est_minutes": 20}])
    study_at(tmp_path, settings(60))
    (tmp_path / "settings.local.yaml").write_text("device_id: laptop\n", encoding="utf-8")
    r = TestClient(create_app(tmp_path)).get("/progress")
    assert r.status_code == 200
    assert "Progress and pace" in r.text and "Practice exams and problems" in r.text


def test_settings_page_saves_exam_prep(tmp_path):
    from fastapi.testclient import TestClient

    from app.config import load_settings
    from app.main import create_app

    make_course(tmp_path, "c", "c", "2026-11-30", [{"id": "c:x", "est_minutes": 20}])
    study_at(tmp_path, settings(60))
    (tmp_path / "settings.local.yaml").write_text("device_id: laptop\n", encoding="utf-8")
    client = TestClient(create_app(tmp_path))
    assert "Exam preparation" in client.get("/settings").text
    form = {f"avail_{d}": "60" for d in ("mon", "tue", "wed", "thu", "fri", "sat", "sun")}
    form.update(default_session_minutes="50", lenience_days="2", final_mode_days="4", desired_retention="0.9",
                final_mode_retention="0.95", exam_prep_days="5", prep_c="7.5")
    client.post("/settings", data=form)
    s = load_settings(tmp_path)
    assert s.exam_prep_days == 5 and s.exam_prep_hours == {"c": 7.5}


def test_map_page_renders(tmp_path):
    from fastapi.testclient import TestClient

    from app.main import create_app

    make_course(tmp_path, "c", "c", "2026-11-30", [{"id": "c:x", "lecture": 1}, {"id": "c:y", "lecture": 2,
                                                                                   "prereqs": ["c:x"]}],
                lectures=[{"n": 1, "title": 'Intro "basics"'}, {"n": 2}, {"n": 3}])
    study_at(tmp_path, settings(60))
    (tmp_path / "settings.local.yaml").write_text("device_id: laptop\n", encoding="utf-8")
    html = TestClient(create_app(tmp_path)).get("/map").text
    assert "Study map" in html and 'class="mermaid"' in html
    assert "c_L1 --&gt; c_L2" in html and "c_L2 -.-&gt; c_L3" in html  # prerequisite link, then schedule order
    assert "#quot;basics#quot;" in html and "L2 builds on L1" in html
