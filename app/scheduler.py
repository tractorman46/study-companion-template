"""FSRS scheduling per course (SPEC 6.1), on top of the `fsrs` package (v6).

Everything here is deterministic given the event history: fuzzing is off, card ids
are derived from item ids, and the exam cap is computed from each review's own date.
That is what lets two devices replay the same logs into the same card states.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import statistics
from datetime import timedelta, timezone

from fsrs import Card, Rating, Scheduler

from app.config import Settings
from app.content.models import Course

# Items are introduced only after their lesson, so new cards skip minute-level learning
# steps; a lapse is retried once after 10 minutes, within the same session.
LEARNING_STEPS: tuple[timedelta, ...] = ()
RELEARNING_STEPS: tuple[timedelta, ...] = (timedelta(minutes=10),)

RUBRIC_GRADED = ("explain", "perturb", "paper", "novel_paper", "exam_q")
DIRECT_GRADED = ("recall", "calc")


def to_utc(t: dt.datetime) -> dt.datetime:
    return t.astimezone(timezone.utc)


def days_to_exam(course: Course | None, on: dt.date) -> int | None:
    if course is None or course.exam.date is None:
        return None
    return (course.exam.date - on).days


def scheduler_for(course: Course | None, settings: Settings, at: dt.datetime) -> Scheduler:
    """The scheduler that applies to a review of this course at time `at`.

    - desired retention: settings.desired_retention, or final_mode_retention within
      final_mode_days of the exam;
    - maximum interval: max(1, days_to_exam - 1) while the course is active, so no
      review is scheduled on or after the exam day.
    """
    retention = settings.desired_retention
    max_interval = 36500
    # The calendar date in the offset the event was recorded with: deterministic on every device.
    days = days_to_exam(course, at.date())
    if course is not None and course.status == "active" and days is not None:
        max_interval = max(1, days - 1)
        if days <= settings.final_mode_days:
            retention = settings.final_mode_retention
    return Scheduler(
        desired_retention=retention,
        learning_steps=LEARNING_STEPS,
        relearning_steps=RELEARNING_STEPS,
        maximum_interval=max_interval,
        enable_fuzzing=False,
    )


def card_id_for(item_id: str) -> int:
    """A stable integer id per item (fsrs otherwise uses the current clock)."""
    return int(hashlib.sha256(item_id.encode("utf-8")).hexdigest()[:12], 16)


def new_card(item_id: str, at: dt.datetime) -> Card:
    return Card(card_id=card_id_for(item_id), due=to_utc(at))


def review(card: Card, rating: int, at: dt.datetime, scheduler: Scheduler) -> Card:
    updated, _log = scheduler.review_card(card, Rating(rating), review_datetime=to_utc(at))
    return updated


def retrievability(card: Card, at: dt.datetime) -> float:
    # The value does not depend on retention or interval settings, only on the card.
    return float(Scheduler(enable_fuzzing=False).get_card_retrievability(card, to_utc(at)))


def rubric_rating(hits: int, total: int, confidence: int, duration_s: float,
                  median_duration_s: float | None) -> int:
    """SPEC 6.1: ticked rubric fraction f -> rating.

    f < 0.5 Again; 0.5 <= f < 1 Hard; f = 1 Good; f = 1 and confidence 3 and faster
    than the median duration for this item type -> Easy.
    """
    if total <= 0:
        return int(Rating.Good)
    f = hits / total
    if f < 0.5:
        return int(Rating.Again)
    if f < 1:
        return int(Rating.Hard)
    if confidence == 3 and median_duration_s is not None and duration_s < median_duration_s:
        return int(Rating.Easy)
    return int(Rating.Good)


def median_or_none(values: list[float]) -> float | None:
    return statistics.median(values) if values else None
