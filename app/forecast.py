"""14-day forecast (SPEC 6.4 step 5) and the .ics export.

Simulates each day with the real planner on a copy of the learning state, assuming every
planned session is completed with Good ratings. Recomputed on every view.
"""

from __future__ import annotations

import datetime as dt
import uuid
from dataclasses import dataclass, field

from app import scheduler as sch
from app.planner import PlanState, Planner, Step

MAX_SESSIONS_PER_DAY = 8
MIN_SESSION = 10


@dataclass
class DayPlan:
    date: dt.date
    available: float
    minutes: float = 0.0
    steps: list[Step] = field(default_factory=list)
    arrivals: list[str] = field(default_factory=list)
    reserved: float = 0.0  # time kept for work that cannot be planned yet, and exam prep
    reserved_by: dict[str, float] = field(default_factory=dict)  # the same, per course
    reserved_labels: list[str] = field(default_factory=list)

    @property
    def targets(self) -> list[str]:
        out = []
        reviews = sum(len(s.items) for s in self.steps if s.kind == "review")
        if reviews:
            out.append(f"{reviews} reviews")
        for s in self.steps:
            if s.kind in ("learn", "exam_sim", "diagnostic"):
                out.append(s.title.replace("Lesson: ", ""))
        drills = [s for s in self.steps if s.kind == "drill"]
        if drills:
            out.append(f"{sum(len(s.items) for s in drills)} drill items")
        return out


def simulate_step(planner: Planner, step: Step, ps: PlanState, at: dt.datetime) -> None:
    if step.kind == "learn" and step.concept:
        ps.lessons_done[step.concept] = 1.0
    elif step.kind == "diagnostic":
        for cid in step.concepts:
            ps.known[cid] = True
    for item_id in step.items:
        ref = planner.items.get(item_id)
        if ref is None:
            continue
        cid = ref.concept_id
        if ref.item.type == "calc" and ref.item.stage in ("worked", "faded"):
            if ref.item.stage == ps.stage(cid):
                ps.calc_streak[cid] = ps.calc_streak.get(cid, 0) + 1
                if ps.calc_streak[cid] >= 2:
                    ps.calc_stage[cid] = {"worked": "faded", "faded": "solo"}[ps.stage(cid)]
                    ps.calc_streak[cid] = 0
            continue
        card = ps.cards.get(item_id) or sch.new_card(item_id, at)
        course = planner.active.get(planner.owner.get(cid, ref.cs.key))
        ps.cards[item_id] = sch.review(card, 3, at, sch.scheduler_for(course, planner.settings, at))


def horizon_days(planner: Planner, today: dt.date, minimum: int = 14, cap: int = 60) -> int:
    """Forecast length: at least `minimum` days, and through the last exam (at most `cap`)."""
    last = max((planner.exam_date(k, today) for k in planner.active), default=today)
    return max(minimum, min(cap, (last - today).days + 1))


def forecast(planner: Planner, ps: PlanState, now: dt.datetime, days: int = 14,
             leftover: dict[str, float] | None = None) -> list[DayPlan]:
    """`leftover`, if given, receives per course the reserved work (not-yet-written material and
    exam prep) that did not fit before its exam, for exams inside the forecast."""
    ps = ps.copy()
    out: list[DayPlan] = []
    # Work that cannot be planned yet (lessons or questions not written, lectures not built),
    # used up in exam order before each exam; exam prep spread over each exam's prep window.
    status = planner.course_status(ps, now)
    unbuilt = {k: st.workload.unplannable for k, st in status.items()}
    prep = {k: st.workload.prep for k, st in status.items()}
    exams = {k: planner.exam_date(k, now.date()) for k in planner.active}
    prep_from = {k: planner.prep_start(k, now.date()) for k in planner.active}
    course_titles = {k: c.title for k, c in planner.active.items()}
    for d in range(days):
        day = now.date() + dt.timedelta(days=d)
        if d == 0:
            t = now
        else:
            t = dt.datetime.combine(day, dt.time(9, 0), tzinfo=now.tzinfo)
            ps.minutes_today = 0.0
        avail = max(0.0, planner.day_minutes(day) - ps.minutes_today)
        dp = DayPlan(day, avail, arrivals=arrivals_on(planner, day))
        last_titles = None
        for _ in range(MAX_SESSIONS_PER_DAY):
            left = avail - dp.minutes
            if left < MIN_SESSION:
                break
            plan = planner.plan(ps, t, length=min(planner.settings.default_session_minutes, left))
            if not plan.steps or plan.minutes < 1:
                break
            titles = [s.title for s in plan.steps]
            if titles == last_titles:
                break  # nothing changes any more today
            last_titles = titles
            for step in plan.steps:
                simulate_step(planner, step, ps, t)
                for k, m in planner.step_minutes_by_course(step).items():
                    ps.recent.append((day, k, m))  # course balance carries over to later days
            dp.steps.extend(plan.steps)
            dp.minutes += plan.minutes
            ps.minutes_today += plan.minutes
            t += dt.timedelta(minutes=plan.minutes + 10)
        free = max(0.0, dp.available - dp.minutes)

        def reserve(k: str, take: float, label: str) -> None:
            nonlocal free
            take = min(free, take)
            if take < 1:
                return
            free -= take
            dp.reserved += take
            dp.reserved_by[k] = dp.reserved_by.get(k, 0.0) + take
            dp.reserved_labels.append(f"{label}: {course_titles[k]} {take:.0f} min")

        for k in sorted(prep, key=lambda k: (exams[k], k)):
            if prep[k] >= 1 and prep_from[k] <= day < exams[k]:
                days_left = max(1, sum(1 for i in range((exams[k] - day).days)
                                       if planner.day_minutes(day + dt.timedelta(days=i)) > 0))
                before = free
                reserve(k, prep[k] / days_left, "Practice exams and problems")
                prep[k] -= before - free
        for k in sorted(unbuilt, key=lambda k: (exams[k], k)):
            if unbuilt[k] >= 1 and day < exams[k]:
                before = free
                reserve(k, unbuilt[k], "Not written yet")
                unbuilt[k] -= before - free
        out.append(dp)
    if leftover is not None:
        end = now.date() + dt.timedelta(days=days)
        for k in planner.active:
            rest = unbuilt[k] + prep[k]
            if exams[k] <= end and rest >= 1:
                leftover[k] = rest
    return out


def arrivals_on(planner: Planner, day: dt.date) -> list[str]:
    out = []
    for key, course in planner.active.items():
        future = set(planner.future_lectures(key))
        for lec in course.lectures:
            if lec.date == day and lec.n in future:
                out.append(f"{course.title}: lecture {lec.n}" + (f" ({lec.title})" if lec.title else ""))
        if course.exam.date == day:
            out.append(f"EXAM: {course.title}")
    return out


def to_ics(days: list[DayPlan], stamp: dt.datetime) -> str:
    def esc(s: str) -> str:
        return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Study Companion//Plan//EN", "CALSCALE:GREGORIAN"]
    dtstamp = stamp.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for dp in days:
        if dp.minutes < 1 and not dp.arrivals:
            continue
        summary = f"Study {dp.minutes:.0f} min" if dp.minutes >= 1 else "Course milestone"
        if dp.targets:
            summary += ": " + ", ".join(dp.targets[:3])
        desc = "\n".join(f"- {s.title} ({s.minutes:.0f} min): {s.reason}" for s in dp.steps)
        if dp.arrivals:
            desc = "\n".join(dp.arrivals) + ("\n\n" + desc if desc else "")
        uid = uuid.uuid5(uuid.NAMESPACE_URL, f"study-companion/{dp.date.isoformat()}")
        lines += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{dtstamp}",
            f"DTSTART;VALUE=DATE:{dp.date:%Y%m%d}",
            f"DTEND;VALUE=DATE:{dp.date + dt.timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{esc(summary)}",
            f"DESCRIPTION:{esc(desc)}",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"
