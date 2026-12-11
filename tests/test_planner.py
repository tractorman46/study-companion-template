"""Planner (SPEC 6.4) on small fixture courses with controlled dates and availability."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pytest
import yaml

from app import scheduler as sch
from app.config import Settings
from app.content.loader import load_library
from app.forecast import forecast, to_ics
from app.items import all_items
from app.planner import PlanState, Planner

CET = dt.timezone(dt.timedelta(hours=2))
NOW = dt.datetime(2026, 10, 5, 9, 0, tzinfo=CET)  # a Monday
LESSON = "---\nconcept: {cid}\ntitle: {title}\n---\n::: summary {{#s}}\nx\n:::\n"


def settings(per_day: int = 60, **kw) -> Settings:
    kw.setdefault("exam_prep_days", 0)  # exam prep off unless a test is about it
    return Settings(availability_minutes={d: per_day for d in ("mon", "tue", "wed", "thu", "fri", "sat", "sun")},
                    default_session_minutes=kw.pop("session", 50), **kw)


def make_course(root: Path, cid: str, prefix: str, exam: str | None, concepts: list[dict],
                items: dict[str, list[dict]] | None = None, lessons: bool = True, **course_extra) -> None:
    base = root / "courses" / cid
    (base / "sources" / "slides").mkdir(parents=True, exist_ok=True)
    course = {"id": cid, "prefix": prefix, "title": cid.capitalize(), "status": "active",
              "exam": {"date": exam}, "signals": [{"id": f"{prefix}-s01", "source": "x", "weight": "high", "text": "t"}],
              **course_extra}
    (base / "course.yaml").write_text(yaml.safe_dump(course), encoding="utf-8")
    full = []
    for c in concepts:
        d = {"title": c["id"], "kind": "model", "prereqs": [], "exam_weight": 2, "weight_reason": "r",
             "lecture": 1, "sources": [], "est_minutes": 20, **c}
        full.append(d)
    (base / "graph.yaml").write_text(yaml.safe_dump({"concepts": full}), encoding="utf-8")
    if lessons:
        (base / "lessons").mkdir(exist_ok=True)
        for c in full:
            if c.get("_no_lesson"):
                continue
            slug = c["id"].split(":", 1)[1]
            (base / "lessons" / f"{slug}.md").write_text(LESSON.format(cid=c["id"], title=c["id"]), encoding="utf-8")
    for slug, lst in (items or {}).items():
        (base / "items").mkdir(exist_ok=True)
        (base / "items" / f"{slug}.yaml").write_text(yaml.safe_dump(lst), encoding="utf-8")


def strip_private(concepts):
    return [{k: v for k, v in c.items() if not k.startswith("_")} for c in concepts]


def planner_for(root: Path, s: Settings) -> Planner:
    # graph.yaml must not contain helper keys
    for g in root.glob("courses/*/graph.yaml"):
        data = yaml.safe_load(g.read_text(encoding="utf-8"))
        data["concepts"] = strip_private(data["concepts"])
        g.write_text(yaml.safe_dump(data), encoding="utf-8")
    lib = load_library(root)
    return Planner(lib, all_items(lib), s)


def explain(item_id: str) -> dict:
    return {"id": item_id, "type": "explain", "prompt": "p", "answer": "a", "rubric": ["x"]}


# --- Step 1: pressure and triage -------------------------------------------------------------


def test_pressure_is_own_and_load_is_cumulative(tmp_path):
    make_course(tmp_path, "early", "ea", "2026-10-10", [{"id": "ea:a", "est_minutes": 50}])
    make_course(tmp_path, "late", "la", "2026-10-15", [{"id": "la:b", "est_minutes": 100}])
    p = planner_for(tmp_path, settings(60))
    st = p.course_status(PlanState(), NOW)
    early, late = st["early"].work_minutes, st["late"].work_minutes
    assert early > 50 and late > 100  # lessons plus drills and reviews for questions not written yet
    # early: its work / 5 days x 60 = 300 min available
    assert st["early"].available_minutes == 300 and st["early"].pressure == pytest.approx(early / 300)
    assert st["early"].cumulative_pressure == pytest.approx(early / 300)
    # late: priority from its own work only; feasibility counts the earlier exam too (10 days x 60)
    assert st["late"].pressure == pytest.approx(late / 600)
    assert st["late"].cumulative_pressure == pytest.approx((early + late) / 600)


def test_same_day_exams_share_load(tmp_path):
    make_course(tmp_path, "aaa", "aa", "2026-10-10", [{"id": "aa:a", "est_minutes": 20}])
    make_course(tmp_path, "zzz", "zz", "2026-10-10", [{"id": "zz:b", "est_minutes": 200}])
    st = planner_for(tmp_path, settings(60)).course_status(PlanState(), NOW)
    both = st["aaa"].work_minutes + st["zzz"].work_minutes
    assert st["aaa"].cumulative_pressure == pytest.approx(both / 300) == st["zzz"].cumulative_pressure


def test_workload_counts_practice_reviews_and_exam_prep(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-15", [
        {"id": "c:w3", "exam_weight": 3, "est_minutes": 20},
        {"id": "c:w1", "exam_weight": 1, "est_minutes": 20},
        {"id": "c:items", "exam_weight": 3, "est_minutes": 20},
    ], items={"items": [explain("c:items/01"), {**explain("c:items/02"), "type": "perturb"}]})
    p = planner_for(tmp_path, settings(600, exam_prep_days=3, exam_prep_hours={"c": 2}))
    w = p.course_status(PlanState(), NOW)["c"].workload
    assert w.lessons_ready == 60 and w.lessons_unwritten == 0
    assert w.drills == 2 * 10  # w3 (questions not written yet) and items (has a perturb item); w1 none
    assert w.reviews > 0 and w.pending > 10  # w3 and w1 still need questions
    assert w.prep == 120 and w.prep_from_settings
    assert w.total == pytest.approx(w.material + 120)
    p.settings.exam_prep_hours = {}
    assert p.course_status(PlanState(), NOW)["c"].workload.prep == (2 * 3 + 3) * 60  # default, no papers on file
    p.settings.exam_prep_days = 0
    assert p.course_status(PlanState(), NOW)["c"].workload.prep == 0  # prep off


def test_infeasible_workload_drops_nothing(tmp_path):
    make_course(tmp_path, "tight", "ti", "2026-10-07", [
        {"id": "ti:core", "exam_weight": 3, "est_minutes": 60, "prereqs": ["ti:basis"]},
        {"id": "ti:basis", "exam_weight": 1, "est_minutes": 20},
        {"id": "ti:side1", "exam_weight": 1, "est_minutes": 25},
        {"id": "ti:side2", "exam_weight": 2, "est_minutes": 30},
    ])
    p = planner_for(tmp_path, settings(60))  # 2 days x 60 = 120 min for 135 min of lessons alone
    plan = p.plan(PlanState(), NOW)
    assert plan.courses["tight"].pressure > 1
    learn = {c.concept: c for c in plan.candidates if c.kind == "learn"}
    # every lesson stays in the plan at full length; nothing is skipped or compacted
    assert {"ti:basis", "ti:side1", "ti:side2"} <= set(learn)
    assert learn["ti:side2"].minutes == 30
    assert not any("skipping" in n or "compact" in n for n in plan.notes)


def test_overload_is_reported(tmp_path):
    make_course(tmp_path, "heavy", "hv", "2026-10-07", [{"id": f"hv:big{i}", "exam_weight": 3, "est_minutes": 100} for i in range(3)])
    p = planner_for(tmp_path, settings(60))
    plan = p.plan(PlanState(), NOW)
    assert plan.courses["heavy"].pressure > 1
    assert any("more work than your study time" in n for n in plan.notes)


def test_future_lectures_add_placeholder_work(tmp_path):
    make_course(tmp_path, "sched", "sc", "2026-10-30", [{"id": "sc:a", "est_minutes": 40}],
                lectures=[{"n": 1}, {"n": 2}, {"n": 3}])
    p = planner_for(tmp_path, settings(60))
    st = p.course_status(PlanState(), NOW)["sched"]
    assert st.future_lectures == 2
    assert st.workload.lessons_ready == 40 and st.workload.lessons_unwritten == 2 * 40
    assert st.work_minutes == pytest.approx(st.workload.total) and st.work_minutes > 120


# --- Steps 2-3: candidates and scores -------------------------------------------------------------


def test_frontier_and_lesson_requirement(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": "c:a", "exam_weight": 3},
        {"id": "c:b", "exam_weight": 3, "prereqs": ["c:a"]},
        {"id": "c:nolesson", "exam_weight": 3, "_no_lesson": True},
    ])
    p = planner_for(tmp_path, settings())
    learn = {c.concept for c in p.candidates(PlanState(), NOW, p.course_status(PlanState(), NOW)) if c.kind == "learn"}
    assert learn == {"c:a"}  # b is blocked by a; nolesson has no lesson
    ps = PlanState(lessons_done={"c:a": 1.0})  # mastery 0.6 x 1.0 = 0.6: prerequisite met
    learn = {c.concept for c in p.candidates(ps, NOW, p.course_status(ps, NOW)) if c.kind == "learn"}
    assert learn == {"c:b"}
    # Without any questions, c:a's mastery can never rise above 0.6 x its check score, so
    # finishing its lesson is enough (otherwise one missed check would block b forever).
    ps = PlanState(lessons_done={"c:a": 0.5})
    learn = {c.concept for c in p.candidates(ps, NOW, p.course_status(ps, NOW)) if c.kind == "learn"}
    assert learn == {"c:b"}
    assert any("still need lessons" in n for n in p.plan(PlanState(), NOW).notes)


def test_prerequisite_with_questions_needs_mastery(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": "c:a", "exam_weight": 3},
        {"id": "c:b", "exam_weight": 3, "prereqs": ["c:a"]},
    ], items={"a": [explain("c:a/01")]})
    p = planner_for(tmp_path, settings())
    ps = PlanState(lessons_done={"c:a": 0.5})  # mastery 0.3 < 0.6, and reviews can raise it: blocked
    assert not [c for c in p.candidates(ps, NOW, p.course_status(ps, NOW)) if c.kind == "learn"]


def test_scores_follow_spec(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": "c:hub", "exam_weight": 3, "signals": ["c-s01"]},
        {"id": "c:x", "exam_weight": 3, "prereqs": ["c:hub"]},
        {"id": "c:y", "exam_weight": 3, "prereqs": ["c:hub"]},
        {"id": "c:leaf", "exam_weight": 3},
    ])
    p = planner_for(tmp_path, settings())
    status = p.course_status(PlanState(), NOW)
    pr = status["c"].pressure
    cands = {c.concept: c for c in p.candidates(PlanState(), NOW, status)}
    import math

    base = (3 / 3) * 1 * (1 + pr)
    assert cands["c:leaf"].score == pytest.approx(base)
    assert cands["c:hub"].score == pytest.approx(base * (1 + 0.2 * math.log(1 + 2)) * 1.2)
    assert "unlocks 2 concepts" in cands["c:hub"].reason and "pressure" in cands["c:hub"].reason
    # skip(irrelevant) halves the score
    ps = PlanState(irrelevant={"c:leaf"})
    cands2 = {c.concept: c for c in p.candidates(ps, NOW, p.course_status(ps, NOW))}
    assert cands2["c:leaf"].score == pytest.approx(base * 0.5)


def test_drill_candidate_and_overconfidence_boost(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": "c:m", "exam_weight": 3}],
                items={"m": [{"id": "c:m/01", "type": "perturb", "prompt": "p", "answer": "a", "rubric": ["r"]}]})
    p = planner_for(tmp_path, settings())
    ps = PlanState(lessons_done={"c:m": 1.0})
    d1 = next(c for c in p.candidates(ps, NOW, p.course_status(ps, NOW)) if c.kind == "drill")
    ps.overconfident["c:m"] = 2
    d2 = next(c for c in p.candidates(ps, NOW, p.course_status(ps, NOW)) if c.kind == "drill")
    assert d2.score == pytest.approx(d1.score * 1.4) and "confident miss" in d2.reason


# --- Step 4: sessions --------------------------------------------------------------------------------


def test_session_shape_and_reasons(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": "c:a", "exam_weight": 3, "est_minutes": 20},
        {"id": "c:old", "exam_weight": 2},
    ], items={"a": [explain("c:a/01"), explain("c:a/02"), {"id": "c:a/03", "type": "recall", "prompt": "p", "answer": "a"}],
              "old": [explain("c:old/01")]})
    p = planner_for(tmp_path, settings(120))
    card = sch.new_card("c:old/01", NOW - dt.timedelta(days=5))
    card = sch.review(card, 3, NOW - dt.timedelta(days=5), sch.scheduler_for(None, settings(), NOW))
    ps = PlanState(lessons_done={"c:old": 1.0}, cards={"c:old/01": card})
    plan = p.plan(ps, NOW)
    kinds = [s.kind for s in plan.steps]
    assert kinds[0] == "review" and "learn" in kinds and kinds[-1] == "close"
    assert all(s.reason for s in plan.steps)
    learn = next(s for s in plan.steps if s.kind == "learn")
    assert learn.concept == "c:a"
    close = plan.steps[-1]
    assert close.items[0] == "c:a/03"  # recall first
    assert plan.minutes <= plan.length
    assert plan.steps[0].items == ["c:old/01"]


def test_warmup_cap_and_backlog(tmp_path):
    items = {"a": [explain(f"c:a/{i:02d}") for i in range(20)]}
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": "c:a"}], items=items)
    p = planner_for(tmp_path, settings(120))
    past = NOW - dt.timedelta(days=3)
    cards = {}
    for i in range(20):
        c = sch.new_card(f"c:a/{i:02d}", past)
        cards[f"c:a/{i:02d}"] = c  # due 3 days ago, never reviewed... make them review cards:
        cards[f"c:a/{i:02d}"] = sch.review(c, 3, past - dt.timedelta(days=3), sch.scheduler_for(None, settings(), past))
    ps = PlanState(lessons_done={"c:a": 1.0}, cards=cards)
    plan = p.plan(ps, NOW, length=50)
    warm = plan.steps[0]
    # backlog: 20 x 3 min = 60 > 2 x 25% x 50 = 25, so the warm-up may use 40% of 50 = 20 min
    assert warm.kind == "review" and warm.minutes == 18 and "wait" in warm.reason


def test_final_mode_runs_exam_practice(tmp_path):
    make_course(tmp_path, "fin", "fi", "2026-10-08", [
        {"id": "fi:big", "exam_weight": 3}, {"id": "fi:small", "exam_weight": 1},
    ], items={"big": [{"id": "fi:big/q1", "type": "exam_q", "prompt": "p", "answer": "a", "rubric": ["r"],
                       "origin": "exam 2024 Q1", "minutes": 15}]})
    p = planner_for(tmp_path, settings(120))
    ps = PlanState(lessons_done={"fi:big": 1.0})
    plan = p.plan(ps, NOW)
    assert plan.courses["fin"].final_mode
    assert plan.steps[0].kind == "exam_sim" and plan.steps[0].items == ["fi:big/q1"]
    # weight-1 lessons still come in final mode: everything is covered
    assert any(c.kind == "learn" and c.concept == "fi:small" for c in plan.candidates)
    assert sch.scheduler_for(p.active["fin"], p.settings, NOW).desired_retention == p.settings.final_mode_retention


def test_final_mode_without_exam_questions_drills_weakest(tmp_path):
    make_course(tmp_path, "fin", "fi", "2026-10-08", [
        {"id": "fi:a", "exam_weight": 3}, {"id": "fi:b", "exam_weight": 3},
    ], items={"a": [{"id": "fi:a/1", "type": "perturb", "prompt": "p", "answer": "a", "rubric": ["r"]}],
              "b": [{"id": "fi:b/1", "type": "perturb", "prompt": "p", "answer": "a", "rubric": ["r"]}]})
    p = planner_for(tmp_path, settings(120))
    ps = PlanState(lessons_done={"fi:a": 1.0, "fi:b": 0.5})  # b is weaker (0.3 vs 0.6)
    plan = p.plan(ps, NOW)
    assert plan.steps[0].kind == "drill" and plan.steps[0].concept == "fi:b"


def test_final_mode_drill_still_leaves_room_for_lessons(tmp_path):
    # Regression: in final mode the weakest-drill main block used to end the session
    # (one short drill at any length); new lessons must still come (SPEC 6.4 final mode).
    make_course(tmp_path, "fin", "fi", "2026-10-08", [
        {"id": "fi:a", "exam_weight": 3}, {"id": "fi:new", "exam_weight": 3},
    ], items={"a": [{"id": "fi:a/1", "type": "perturb", "prompt": "p", "answer": "a", "rubric": ["r"]}]})
    make_course(tmp_path, "later", "la", "2026-11-20", [{"id": "la:x", "exam_weight": 2}])
    p = planner_for(tmp_path, settings(120))
    plan = p.plan(PlanState(lessons_done={"fi:a": 0.5}), NOW, length=50)
    assert plan.steps[0].kind == "drill" and plan.steps[0].concept == "fi:a"
    learned = {s.concept for s in plan.steps if s.kind == "learn"}
    assert {"fi:new", "la:x"} <= learned


def test_diagnostic_before_first_lesson(tmp_path):
    shared = tmp_path / "shared"
    shared.mkdir()
    (shared / "graph.yaml").write_text(yaml.safe_dump({"concepts": [
        {"id": "shared:basics", "title": "Basics", "kind": "definition", "exam_weight": 2,
         "weight_reason": "bg", "diagnostic": True}]}), encoding="utf-8")
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": "c:a", "exam_weight": 3, "prereqs": ["shared:basics"]}])
    p = planner_for(tmp_path, settings(120))
    plan = p.plan(PlanState(), NOW)
    assert [s.kind for s in plan.steps][:2] == ["diagnostic", "learn"]
    assert plan.steps[0].concepts == ["shared:basics"]
    plan2 = p.plan(PlanState(known={"shared:basics": True}), NOW)
    assert plan2.steps[0].kind == "learn"


def test_rest_day_and_override(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": "c:a", "exam_weight": 3}])
    p = planner_for(tmp_path, settings(0))
    assert p.plan(PlanState(), NOW).rest_day
    assert p.plan(PlanState(), NOW, length=25).steps


def test_planner_is_deterministic(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": f"c:k{i}", "exam_weight": 1 + i % 3} for i in range(8)])
    p = planner_for(tmp_path, settings(90))
    a = p.plan(PlanState(), NOW)
    b = planner_for(tmp_path, settings(90)).plan(PlanState(), NOW)
    assert [s.to_dict() for s in a.steps] == [s.to_dict() for s in b.steps]


# --- Step 5: forecast ------------------------------------------------------------------------------------


def test_forecast_respects_availability_and_ics(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": f"c:k{i}", "exam_weight": 3, "est_minutes": 30}
                                                    for i in range(10)])
    s = settings(90)
    s.availability_minutes["wed"] = 0
    p = planner_for(tmp_path, s)
    days = forecast(p, PlanState(), NOW, days=7)
    by_day = {d.date.strftime("%a"): d for d in days}
    assert by_day["Wed"].minutes == 0 and by_day["Mon"].minutes > 0
    assert all(d.minutes <= d.available + 1e-9 for d in days)
    learned = [s.concept for d in days for s in d.steps if s.kind == "learn"]
    assert len(learned) == len(set(learned))  # each lesson planned once
    ics = to_ics(days, NOW)
    assert ics.startswith("BEGIN:VCALENDAR") and "DTSTART;VALUE=DATE:20261005" in ics and "\r\n" in ics


def test_pace_scales_estimates(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": "c:a", "est_minutes": 20}])
    p = planner_for(tmp_path, settings())
    ps = PlanState(pace=0.5, pace_lessons=2)
    learn = next(c for c in p.candidates(ps, NOW, p.course_status(ps, NOW)) if c.kind == "learn")
    assert learn.minutes == 10
    assert any("Your pace" in n for n in p.plan(ps, NOW).notes)


def test_forecast_reserves_time_for_unbuilt_material(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-09", [{"id": "c:a", "est_minutes": 20}],
                lectures=[{"n": 1}, {"n": 2}])  # lecture 2 not built: 20 min placeholder
    p = planner_for(tmp_path, settings(60))
    unplannable = p.course_status(PlanState(), NOW)["c"].workload.unplannable
    assert unplannable > 20  # the lecture placeholder plus questions not written yet
    days = forecast(p, PlanState(), NOW, days=6)
    assert sum(d.reserved for d in days) == pytest.approx(unplannable)
    assert all(d.reserved == 0 for d in days if d.date >= dt.date(2026, 10, 9))


def test_forecast_spreads_exam_prep_over_the_prep_window(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-12", [{"id": "c:a", "est_minutes": 20}])
    p = planner_for(tmp_path, settings(240, exam_prep_days=3, exam_prep_hours={"c": 6}))
    days = forecast(p, PlanState(), NOW, days=8)
    prep = {d.date: sum(float(l.rsplit(" ", 2)[1]) for l in d.reserved_labels if l.startswith("Practice"))
            for d in days}
    window = [dt.date(2026, 10, 9), dt.date(2026, 10, 10), dt.date(2026, 10, 11)]
    assert [round(prep[d]) for d in window] == [120, 120, 120]  # 6 h over 3 days
    assert all(prep[d] == 0 for d in prep if d not in window)


# --- Course difficulty (SPEC 6.4) -----------------------------------------------------------------


def _learn_minutes(p: Planner, ps: PlanState, cid: str) -> float:
    return next(c.minutes for c in p.candidates(ps, NOW, p.course_status(ps, NOW))
                if c.kind == "learn" and c.concept == cid)


def test_difficulty_scales_time_and_pressure(tmp_path):
    make_course(tmp_path, "easy", "e", "2026-10-30", [{"id": "e:a", "est_minutes": 20}])
    make_course(tmp_path, "hard", "h", "2026-10-30", [{"id": "h:a", "est_minutes": 20}])
    plain = planner_for(tmp_path, settings())
    rated = planner_for(tmp_path, settings(course_difficulty={"easy": 1, "hard": 5}))
    ps = PlanState()
    assert _learn_minutes(plain, ps, "h:a") == _learn_minutes(plain, ps, "e:a") == 20
    assert _learn_minutes(rated, ps, "h:a") == pytest.approx(30)  # x1.5
    assert _learn_minutes(rated, ps, "e:a") == pytest.approx(14)  # x0.7
    st = rated.course_status(ps, NOW)
    assert st["hard"].pressure > plain.course_status(ps, NOW)["hard"].pressure
    assert any("difficulty 5/5" in n and "your rating" in n for n in rated.plan(ps, NOW).notes)


def test_user_rating_overrides_claude_estimate(tmp_path):
    est = {"level": 5, "reason": "dense maths", "assessed": "2026-10-04"}
    make_course(tmp_path, "c", "c", "2026-10-30", [{"id": "c:a", "est_minutes": 20}], difficulty_estimate=est)
    assert planner_for(tmp_path, settings()).difficulty("c") == (5, "estimate")
    assert _learn_minutes(planner_for(tmp_path, settings()), PlanState(), "c:a") == pytest.approx(30)
    p = planner_for(tmp_path, settings(course_difficulty={"c": 2}))
    assert p.difficulty("c") == (2, "your rating")
    assert _learn_minutes(p, PlanState(), "c:a") == pytest.approx(17)


def test_measured_course_pace_replaces_difficulty_for_lessons(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30",
                [{"id": "c:a", "est_minutes": 20}, {"id": "c:b", "est_minutes": 20}, {"id": "c:x", "est_minutes": 20}])
    p = planner_for(tmp_path, settings(course_difficulty={"c": 5}))
    ps = PlanState(lessons_done={"c:a": 1.0, "c:b": 1.0}, timed={"c:a": 20.0, "c:b": 20.0})
    assert p.course_pace("c", ps) == (1.0, 2)
    assert _learn_minutes(p, ps, "c:x") == pytest.approx(20)  # measured 1.0x beats the x1.5 dial
    assert any("measured over 2 lessons" in n for n in p.plan(ps, NOW).notes)


def test_general_speed_carries_to_courses_without_data(tmp_path):
    make_course(tmp_path, "a", "a", "2026-10-30", [{"id": "a:1", "est_minutes": 20}, {"id": "a:2", "est_minutes": 20}])
    make_course(tmp_path, "b", "b", "2026-10-30", [{"id": "b:1", "est_minutes": 20}])
    p = planner_for(tmp_path, settings(course_difficulty={"a": 5, "b": 5}))
    # Course a (x1.5 = 30 min expected) took 15 min per lesson: the user is twice as fast as estimated.
    ps = PlanState(lessons_done={"a:1": 1.0, "a:2": 1.0}, timed={"a:1": 15.0, "a:2": 15.0})
    assert p.general_speed(ps) == pytest.approx(0.5)
    assert _learn_minutes(p, ps, "b:1") == pytest.approx(20 * 1.5 * 0.5)


def test_difficulty_must_be_1_to_5():
    with pytest.raises(ValueError):
        Settings(course_difficulty={"c": 6})


def test_short_lessons_fill_the_session_and_chain_prerequisites(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": f"c:k{i}", "exam_weight": 3, "est_minutes": 5, **({"prereqs": [f"c:k{i - 1}"]} if i else {})}
        for i in range(6)
    ])
    p = planner_for(tmp_path, settings(120))
    plan = p.plan(PlanState(), NOW)
    learned = [s.concept for s in plan.steps if s.kind == "learn"]
    assert learned == [f"c:k{i}" for i in range(6)]  # a chain, in prerequisite order, in one session
    assert plan.minutes <= plan.length


def test_calendar_forecast_reports_what_does_not_fit(tmp_path):
    from app.forecast import horizon_days

    make_course(tmp_path, "c", "c", "2026-10-08", [{"id": "c:a", "est_minutes": 20}],
                lectures=[{"n": 1}, {"n": 2}, {"n": 3}])
    p = planner_for(tmp_path, settings(30, exam_prep_days=1, exam_prep_hours={"c": 5}))
    assert horizon_days(p, NOW.date()) == 14  # at least two weeks
    leftover: dict[str, float] = {}
    days = forecast(p, PlanState(), NOW, days=horizon_days(p, NOW.date()), leftover=leftover)
    total = p.course_status(PlanState(), NOW)["c"].workload.total
    done = sum(d.minutes + d.reserved for d in days if d.date < dt.date(2026, 10, 8))
    assert leftover["c"] > 0 and leftover["c"] + done == pytest.approx(total, rel=0.05)


# --- Course balance and lecture order -----------------------------------------------------------


def test_lecture_graph_orders_lectures_by_what_builds_on_what(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": "c:one", "lecture": 1},
        {"id": "c:two", "lecture": 2, "prereqs": ["c:three"]},  # lecture 2 builds on lecture 3
        {"id": "c:three", "lecture": 3, "prereqs": ["c:one"]},
    ], lectures=[{"n": 1}, {"n": 2}, {"n": 3}, {"n": 4}])
    p = planner_for(tmp_path, settings())
    assert p.lecture_edges["c"] == {(3, 2), (1, 3), (1, 2)}
    assert p.lecture_order["c"] == [1, 3, 2, 4]
    assert p.lecture_rank["c:three"] < p.lecture_rank["c:two"]


def test_lessons_follow_lecture_order_not_just_score(tmp_path):
    make_course(tmp_path, "c", "c", "2026-10-30", [
        {"id": "c:late", "lecture": 2, "exam_weight": 3, "est_minutes": 5},  # higher score, later lecture
        {"id": "c:early", "lecture": 1, "exam_weight": 1, "est_minutes": 5},
    ])
    p = planner_for(tmp_path, settings(120))
    learned = [s.concept for s in p.plan(PlanState(), NOW).steps if s.kind == "learn"]
    assert learned == ["c:early", "c:late"]


def test_course_balance_gives_the_neglected_course_the_first_block(tmp_path):
    make_course(tmp_path, "aaa", "aa", "2026-10-20", [{"id": f"aa:k{i}", "est_minutes": 5} for i in range(4)])
    make_course(tmp_path, "zzz", "zz", "2026-10-20", [{"id": f"zz:k{i}", "est_minutes": 5} for i in range(4)])
    p = planner_for(tmp_path, settings(120))
    # Equal work; aaa got 2 hours yesterday, zzz nothing: zzz first, then aaa for interleaving.
    ps = PlanState(recent=[(NOW.date() - dt.timedelta(days=1), "aaa", 120.0)])
    plan = p.plan(ps, NOW, length=50)
    courses = [s.course for s in plan.steps if s.kind == "learn"]
    assert courses[0] == "zzz" and "aaa" in courses
    assert courses == sorted(courses, key=lambda k: k != "zzz")  # one block per course, no ping-pong
    first = next(s for s in plan.steps if s.kind == "learn")
    assert "should get 50% of your time" in first.reason and "lecture order" in first.reason
    # Without history, the tie goes to the course whose exam comes first, then by name.
    assert [s.course for s in p.plan(PlanState(), NOW, length=50).steps if s.kind == "learn"][0] == "aaa"


def test_neglected_course_with_blocked_lessons_gets_a_drill_first(tmp_path):
    # zzz is behind its share, but its next lesson waits on a weak prerequisite: drill that
    # (it unblocks the lesson) instead of handing the slot to aaa, then fill with aaa's lessons.
    make_course(tmp_path, "aaa", "aa", "2026-10-20", [{"id": f"aa:k{i}", "est_minutes": 5} for i in range(4)])
    make_course(tmp_path, "zzz", "zz", "2026-10-20", [
        {"id": "zz:a", "exam_weight": 3}, {"id": "zz:b", "exam_weight": 3, "prereqs": ["zz:a"]},
    ], items={"a": [explain("zz:a/01"), {**explain("zz:a/02"), "type": "perturb"}]})
    p = planner_for(tmp_path, settings(120))
    ps = PlanState(lessons_done={"zz:a": 0.5}, recent=[(NOW.date() - dt.timedelta(days=1), "aaa", 120.0)])
    steps = p.plan(ps, NOW, length=50).steps
    drill = next(s for s in steps if s.kind == "drill")
    assert drill.course == "zzz" and drill.concept == "zz:a" and "should get" in drill.reason
    assert steps.index(drill) < min(i for i, s in enumerate(steps) if s.kind == "learn")
    assert {s.course for s in steps if s.kind == "learn"} == {"aaa"}


def test_course_shares_follow_work_over_time_left(tmp_path):
    make_course(tmp_path, "soon", "so", "2026-10-10", [{"id": "so:a", "est_minutes": 30}])
    make_course(tmp_path, "later", "la", "2026-10-30", [{"id": "la:a", "est_minutes": 30}])
    p = planner_for(tmp_path, settings(60))
    shares = p.course_shares(p.course_status(PlanState(), NOW))
    assert shares["soon"] > shares["later"] and sum(shares.values()) == pytest.approx(1)
