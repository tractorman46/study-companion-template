from __future__ import annotations

import datetime as dt

from app import scheduler as sch
from app.config import Settings
from app.content.models import Course

CET = dt.timezone(dt.timedelta(hours=2))


def course(exam: str | None, status: str = "active") -> Course:
    return Course(id="c", prefix="c", title="C", status=status, exam={"date": exam})


def test_rubric_rating_rules():
    assert sch.rubric_rating(1, 4, 3, 10, 60) == 1  # f = 0.25 -> Again
    assert sch.rubric_rating(2, 4, 3, 10, 60) == 2  # f = 0.5 -> Hard
    assert sch.rubric_rating(3, 4, 3, 10, 60) == 2  # f = 0.75 -> Hard
    assert sch.rubric_rating(4, 4, 2, 10, 60) == 3  # all, not confident -> Good
    assert sch.rubric_rating(4, 4, 3, 90, 60) == 3  # all, confident, slow -> Good
    assert sch.rubric_rating(4, 4, 3, 30, 60) == 4  # all, confident, fast -> Easy
    assert sch.rubric_rating(4, 4, 3, 30, None) == 3  # no history yet -> no Easy


def test_exam_cap_and_final_mode():
    settings = Settings()
    at = dt.datetime(2026, 10, 4, 10, tzinfo=CET)
    s = sch.scheduler_for(course("2026-10-21"), settings, at)
    assert s.maximum_interval == 16 and s.desired_retention == 0.90
    s = sch.scheduler_for(course("2026-10-07"), settings, at)  # 3 days to go: final mode
    assert s.maximum_interval == 2 and s.desired_retention == settings.final_mode_retention
    assert sch.scheduler_for(course("2026-10-05"), settings, at).maximum_interval == 1
    assert sch.scheduler_for(course(None), settings, at).maximum_interval == 36500
    assert sch.scheduler_for(course("2026-10-21", "archived"), settings, at).maximum_interval == 36500


def test_no_review_scheduled_after_the_exam():
    settings = Settings()
    c = course("2026-10-21")
    t = dt.datetime(2026, 10, 4, 10, tzinfo=CET)
    card = sch.new_card("c:x/01", t)
    for _ in range(8):  # keep answering Easy: intervals want to grow far past the exam
        card = sch.review(card, 4, t, sch.scheduler_for(c, settings, t))
        assert card.due.astimezone(CET).date() < dt.date(2026, 10, 21)
        t = card.due.astimezone(CET)
        if t.date() >= dt.date(2026, 10, 20):
            break


def test_deterministic_cards():
    settings = Settings()
    t = dt.datetime(2026, 10, 4, 10, tzinfo=CET)

    def run():
        card = sch.new_card("c:x/01", t)
        now = t
        for r in (3, 3, 1, 3, 4):
            card = sch.review(card, r, now, sch.scheduler_for(course(None), settings, now))
            now = card.due
        return card.to_dict()

    assert run() == run()
    assert sch.card_id_for("c:x/01") == sch.card_id_for("c:x/01") != sch.card_id_for("c:x/02")


def test_lapse_comes_back_same_day():
    settings = Settings()
    t = dt.datetime(2026, 10, 4, 10, tzinfo=CET)
    card = sch.review(sch.new_card("c:x/01", t), 3, t, sch.scheduler_for(course(None), settings, t))
    t2 = card.due
    card = sch.review(card, 1, t2, sch.scheduler_for(course(None), settings, t2))
    assert card.due - t2 == dt.timedelta(minutes=10)
