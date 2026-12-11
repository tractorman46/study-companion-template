"""Progress page (SPEC 7, Progress): per course, how much is done, what is left, the daily
pace that is needed to finish before the exam, and how that compares with your recent pace
and with the planner's forecast. The remaining work is the planner's own estimate
(`Planner.workload`, SPEC 6.4 step 1), so this page, the calendar and the planner agree.

Everything is recomputed on every view; nothing is stored.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

from app.forecast import forecast, horizon_days
from app.planner import (PlanState, Planner, default_prep_hours, expected_reviews,  # noqa: F401 (re-exported)
                         plan_state_from_study, practice_papers)

RECENT_DAYS = 7
MAX_FORECAST_DAYS = 60


def study_days(planner: Planner, start: dt.date, end: dt.date) -> int:
    """Days in [start, end) with study time available."""
    n, d = 0, start
    while d < end:
        n += planner.day_minutes(d) > 0
        d += dt.timedelta(days=1)
    return n


@dataclass
class CourseProgress:
    key: str
    title: str
    exam: dt.date | None
    exam_assumed: bool  # no exam date: planned as if 60 days away
    days_left: int
    prep_start: dt.date
    # concepts
    learned: int = 0
    total: int = 0
    future_lectures: int = 0
    # minutes
    done_lessons: float = 0.0
    lessons_ready: float = 0.0
    lessons_unwritten: float = 0.0  # concepts without lessons + lectures not built yet
    drills: float = 0.0
    reviews: float = 0.0
    prep: float = 0.0
    prep_from_settings: bool = False
    papers: int = 0
    # pace
    material_days: int = 0
    prep_days: int = 0
    recent_minutes: float = 0.0
    forecast_minutes: float = 0.0  # what the planner's simulation fits in before the exam
    expected_fraction: float | None = None  # where a steady pace would put you today
    finish: dt.date | None = None  # material done at your recent pace
    too_slow: bool = False  # at your recent pace the material is not done before the exam
    notes: list[str] = field(default_factory=list)

    @property
    def material(self) -> float:
        return self.lessons_ready + self.lessons_unwritten + self.drills + self.reviews

    @property
    def remaining(self) -> float:
        return self.material + self.prep

    @property
    def fraction(self) -> float:
        """Share of lesson material learned (time-weighted)."""
        total = self.done_lessons + self.lessons_ready + self.lessons_unwritten
        return self.done_lessons / total if total else 0.0

    @property
    def material_per_day(self) -> float | None:
        return self.material / self.material_days if self.material_days else None

    @property
    def prep_per_day(self) -> float | None:
        return self.prep / self.prep_days if self.prep_days else None

    @property
    def recent_per_day(self) -> float:
        return self.recent_minutes / RECENT_DAYS

    @property
    def status(self) -> str:
        """ok / behind / idle / passed / short."""
        if self.days_left < 0:
            return "passed"
        if self.material > 0 and self.material_days == 0:
            return "short"
        if self.material <= 0:
            return "ok"
        if self.finish is None:
            return "behind" if self.too_slow else "idle"
        return "ok" if self.finish <= self.prep_start else "behind"

    @property
    def days_late(self) -> int:
        if self.finish is None:
            return 0
        return max(0, (self.finish - self.prep_start).days)

    @property
    def forecast_cover(self) -> float | None:
        """Share of the remaining work (prep included) that the forecast schedules."""
        return min(1.0, self.forecast_minutes / self.remaining) if self.remaining > 0 else None


@dataclass
class Deadline:
    date: dt.date
    titles: list[str]
    needed: float  # cumulative: this exam and every earlier one
    available: float

    @property
    def short(self) -> float:
        return max(0.0, self.needed - self.available)


@dataclass
class Dashboard:
    courses: list[CourseProgress]
    deadlines: list[Deadline]
    available_per_day: float
    needed_per_day: float | None  # all courses together, until the last exam
    first_day: dt.date
    prep_days: int


def build_dashboard(st) -> Dashboard:  # st: app.study.Study
    now, today = st.now, st.now.date()
    s = st.settings
    planner = Planner(st.lib, st.items, s)
    ps = plan_state_from_study(st, now)
    status = planner.course_status(ps, now)
    first_day = min((e.ts.astimezone(now.tzinfo).date() for e in st.state.events), default=today)

    # Recent minutes per course, from timed events.
    since = now - dt.timedelta(days=RECENT_DAYS)
    recent: dict[str, float] = {}
    for e in st.state.events:
        if e.ts < since or e.type not in ("review", "lesson_done"):
            continue
        if e.type == "lesson_done":
            key = planner.owner.get(e.concept, e.course)
        else:
            ref = st.items.get(e.item)
            key = planner.owner.get(ref.concept_id, e.course) if ref else e.course
        recent[key] = recent.get(key, 0.0) + e.duration_s / 60

    # The planner's own forecast, through the last exam.
    exams = {k: planner.exam_date(k, today) for k in planner.active}
    horizon = horizon_days(planner, today, minimum=0, cap=MAX_FORECAST_DAYS)
    planned: dict[str, float] = {}
    for day in (forecast(planner, ps, now, days=horizon) if horizon > 0 else []):
        for step in day.steps:
            for k, m in planner.step_minutes_by_course(step).items():
                if k in exams and day.date < exams[k]:
                    planned[k] = planned.get(k, 0.0) + m
        for k, m in day.reserved_by.items():
            planned[k] = planned.get(k, 0.0) + m

    courses = []
    for key in sorted(planner.active, key=lambda k: (exams[k], k)):
        courses.append(course_progress(st, planner, ps, key, status[key], exams[key], now, first_day,
                                       recent.get(key, 0.0), planned.get(key, 0.0)))

    # Earliest deadline first: everything due by each exam against the time until it.
    deadlines: list[Deadline] = []
    cum = 0.0
    for cp in courses:
        if cp.days_left < 0:
            continue
        cum += cp.remaining
        avail = planner.available_minutes(now, exams[cp.key], ps)
        if deadlines and deadlines[-1].date == exams[cp.key]:
            deadlines[-1].titles.append(cp.title)
            deadlines[-1].needed = cum
        else:
            deadlines.append(Deadline(exams[cp.key], [cp.title], cum, avail))
    last = max((d.date for d in deadlines), default=today)
    days = study_days(planner, today, last)
    week = [planner.day_minutes(today + dt.timedelta(days=i)) for i in range(7)]
    return Dashboard(courses, deadlines, sum(week) / 7, (cum / days) if days else None, first_day, s.exam_prep_days)


def course_progress(st, planner: Planner, ps: PlanState, key: str, cstat, exam: dt.date, now: dt.datetime,
                    first_day: dt.date, recent: float, planned: float) -> CourseProgress:
    today = now.date()
    s = st.settings
    course = planner.active[key]
    cs = st.lib.sets[key]
    days_left = (exam - today).days
    prep_start = max(today, exam - dt.timedelta(days=s.exam_prep_days))
    cp = CourseProgress(key, course.title, course.exam.date, course.exam.date is None, days_left, prep_start)
    if course.exam.date is None:
        cp.notes.append("No exam date yet: planned as if the exam were 60 days away.")
    owned = [cid for cid, o in planner.owner.items() if o == key]
    cp.total = len(owned)
    cp.learned = sum(1 for c in owned if ps.learned(c))
    cp.done_lessons = sum(planner.lesson_minutes(c, ps) for c in owned if ps.learned(c))
    cp.future_lectures = len(planner.future_lectures(key))
    w = cstat.workload  # the planner's own estimate (SPEC 6.4 step 1)
    cp.lessons_ready, cp.lessons_unwritten = w.lessons_ready, w.lessons_unwritten
    cp.drills, cp.reviews, cp.prep, cp.prep_from_settings = w.drills, w.reviews, w.prep, w.prep_from_settings
    cp.papers = practice_papers(cs)

    cp.material_days = study_days(planner, today, prep_start)
    cp.prep_days = study_days(planner, prep_start, exam)
    cp.recent_minutes = recent
    cp.forecast_minutes = planned
    span = (prep_start - first_day).days
    if span > 0 and first_day < today:
        cp.expected_fraction = min(1.0, (today - first_day).days / span)

    # At your recent pace (the last 7 days' minutes, spread over study days), when is the material done?
    if recent > 0 and cp.material > 0:
        per_study_day = recent / max(1, study_days(planner, today - dt.timedelta(days=RECENT_DAYS), today))
        left, d = cp.material, today
        while d < exam:
            if planner.day_minutes(d) > 0:
                left -= per_study_day
                if left <= 0:
                    break
            d += dt.timedelta(days=1)
        cp.finish = d if left <= 0 else None  # None: not before the exam at this pace
        cp.too_slow = left > 0
    return cp
