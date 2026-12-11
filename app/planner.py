"""The session planner (SPEC 6.4). Deterministic and explainable.

Given content, a snapshot of learning state, settings and the current time, it computes
per-course pressure (earliest deadline first; nothing is ever dropped), candidate tasks, their scores,
and the next session: warm-up reviews, a main block, a drill block and a close.
Every step carries a reason string.

The planner works on a `PlanState` (cards, lessons done, known concepts, skips, calc
stages, minutes studied today) rather than on files, so the 14-day forecast can run it on
a simulated copy.
"""

from __future__ import annotations

import copy
import datetime as dt
import math
from dataclasses import dataclass, field, replace

from fsrs import Card

from app import scheduler as sch
from app.config import DIFFICULTY_FACTORS, DIFFICULTY_LABELS, WEEKDAYS, Settings
from app.content.loader import SHARED, Library
from app.content.models import Concept, Course
from app.items import ItemRef

NO_EXAM_HORIZON_DAYS = 60
DEFAULT_LECTURE_MINUTES = 180
DRILL_MINUTES_PER_CONCEPT = 10
DIAGNOSTIC_MINUTES = 10
LEARNED_THRESHOLD = 0.6  # prerequisites must reach this mastery (or be known)
DRILL_THRESHOLD = 0.8
# Session blocks: each block is one course's lessons in lecture order. The first block may use
# this share of the session; later blocks fill the rest, other courses first (interleaving).
BLOCK_SHARE = 0.6
MAX_BLOCKS = 3
MAX_BLOCK_LESSONS = 8
RECENT_DAYS = 7  # course balance looks at the minutes spent per course over this window
PACE_MIN_LESSONS = 2
COURSE_PACE_BOUNDS = (0.4, 2.25)  # a course's own measured pace (difficulty included)
STAGE_FACTOR = {"worked": 0.4, "faded": 0.7, "solo": 1.0}
DRILL_TYPES = ("calc", "perturb", "paper")
ITEM_MINUTES = {"recall": 1.0, "explain": 3.0, "perturb": 3.0, "calc": 3.0, "paper": 6.0, "novel_paper": 6.0}
# Workload model (SPEC 6.4 step 1): besides lessons, practice and reviews, also for questions
# not written yet, and exam preparation (practice exams and problems) before each exam.
INTERVAL_GROWTH = 2.5  # how much a question's interval grows per successful review (rough)
PENDING_ITEMS_PER_CONCEPT = 3  # questions a concept will get once /build-items has run
PENDING_ITEM_MINUTES = 1.5
DEFAULT_CONCEPTS_PER_LECTURE = 6
PAPER_HOURS = 3.0  # sit a 2-hour practice exam, then mark it and study the mistakes
PROBLEM_HOURS = 3.0
PAPERS_MIN, PAPERS_MAX = 2, 3


def expected_reviews(days_left: float, interval_days: float) -> float:
    """How often a question is still reviewed before the exam, roughly."""
    if days_left <= 0:
        return 0.0
    return math.log(1 + days_left / max(1.0, interval_days)) / math.log(INTERVAL_GROWTH)


def practice_papers(cs) -> int:
    """Practice/past exams on file (sources of type exam, not formula sheets)."""
    return sum(1 for e in cs.sources_index if e.type == "exam" and "formula" not in e.file.lower())


def default_prep_hours(cs) -> float:
    papers = min(PAPERS_MAX, max(PAPERS_MIN, practice_papers(cs)))
    return papers * PAPER_HOURS + PROBLEM_HOURS


@dataclass
class Workload:
    """Remaining minutes for one course, by kind."""
    lessons_ready: float = 0.0
    lessons_unwritten: float = 0.0  # concepts without lessons + lectures not built yet
    drills: float = 0.0
    reviews: float = 0.0
    pending: float = 0.0  # the part of drills + reviews whose questions are not written yet
    prep: float = 0.0  # practice exams and problems, in the last exam_prep_days
    prep_from_settings: bool = False

    @property
    def material(self) -> float:
        return self.lessons_ready + self.lessons_unwritten + self.drills + self.reviews

    @property
    def total(self) -> float:
        return self.material + self.prep

    @property
    def unplannable(self) -> float:
        """Material the planner cannot put in a session yet: it has no lesson or no questions."""
        return self.lessons_unwritten + self.pending


def item_minutes(ref: ItemRef) -> float:
    if ref.item.type == "exam_q":
        return float(ref.item.minutes or 10)
    return ITEM_MINUTES.get(ref.item.type, 3.0)


# --- State snapshot -------------------------------------------------------------------


@dataclass
class PlanState:
    cards: dict[str, Card] = field(default_factory=dict)
    lessons_done: dict[str, float] = field(default_factory=dict)  # concept -> check score (0..1)
    known: dict[str, bool] = field(default_factory=dict)  # concept -> diagnostic answer
    irrelevant: set[str] = field(default_factory=set)  # targets skipped as irrelevant
    calc_stage: dict[str, str] = field(default_factory=dict)
    calc_streak: dict[str, int] = field(default_factory=dict)
    overconfident: dict[str, int] = field(default_factory=dict)  # concept -> recent conf-3 misses
    minutes_today: float = 0.0
    pace: float = 1.0  # actual lesson time / estimate, learned from lesson_done events
    pace_lessons: int = 0
    timed: dict[str, float] = field(default_factory=dict)  # concept -> actual lesson minutes
    recent: list[tuple[dt.date, str, float]] = field(default_factory=list)  # (day, course, minutes) studied

    def stage(self, concept_id: str) -> str:
        return self.calc_stage.get(concept_id, "worked")

    def learned(self, concept_id: str) -> bool:
        return concept_id in self.lessons_done or self.known.get(concept_id, False)

    def copy(self) -> "PlanState":
        return copy.deepcopy(self)


def plan_state_from_study(study, now: dt.datetime) -> PlanState:  # study: app.study.Study
    st = study.state
    ps = PlanState(
        cards=dict(study.progress.cards),
        lessons_done={c: (e.check_correct / e.check_total if e.check_total else 1.0)
                      for c, e in st.lessons_done.items()},
        known=dict(st.known),
        irrelevant={s.target for s in st.skips if s.reason == "irrelevant"},
        calc_stage=dict(study.progress.calc_stage),
        calc_streak=dict(study.progress.calc_streak),
    )
    since = now - dt.timedelta(days=30)
    today = now.date()
    for e in st.reviews:
        if e.ts >= since and e.confidence == 3 and e.rating == 1:
            cid = e.item.split("/", 1)[0]
            ps.overconfident[cid] = ps.overconfident.get(cid, 0) + 1
    est = {cid: c.est_minutes for cid, c in study.lib.all_concepts().items()}
    timed = [(e.duration_s / 60, est[c]) for c, e in st.lessons_done.items() if c in est and e.duration_s > 60]
    if len(timed) >= PACE_MIN_LESSONS:
        ps.pace = min(1.5, max(0.4, sum(a for a, _ in timed) / sum(b for _, b in timed)))
    ps.pace_lessons = len(timed)
    ps.timed = {c: e.duration_s / 60 for c, e in st.lessons_done.items() if c in est and e.duration_s > 60}
    owner = study_owner(study)
    for e in st.events:
        if e.type not in ("review", "lesson_done"):
            continue
        day = e.ts.astimezone(now.tzinfo).date()
        minutes = getattr(e, "duration_s", 0) / 60
        if day == today:
            ps.minutes_today += minutes
        if (today - day).days < RECENT_DAYS:
            cid = e.concept if e.type == "lesson_done" else e.item.split("/", 1)[0]
            ps.recent.append((day, owner.get(cid, e.course), minutes))
    return ps


def study_owner(study) -> dict[str, str]:
    """Concept -> the course it counts toward (shared concepts: see Planner.owner)."""
    return Planner(study.lib, study.items, study.settings).owner


# --- Plan output --------------------------------------------------------------------------


@dataclass
class Step:
    kind: str  # review | diagnostic | learn | drill | exam_sim | close
    course: str
    title: str
    minutes: float
    reason: str
    concept: str | None = None
    items: list[str] = field(default_factory=list)
    concepts: list[str] = field(default_factory=list)  # diagnostic / drill: the concepts covered

    def to_dict(self) -> dict:
        return {"kind": self.kind, "course": self.course, "title": self.title,
                "minutes": round(self.minutes, 1), "reason": self.reason, "concept": self.concept,
                "items": self.items, "concepts": self.concepts}

    @staticmethod
    def from_dict(d: dict) -> "Step":
        return Step(**{k: d.get(k) for k in ("kind", "course", "title", "minutes", "reason", "concept")},
                    items=list(d.get("items") or []), concepts=list(d.get("concepts") or []))


@dataclass
class Candidate:
    kind: str
    course: str
    concept: str | None
    score: float
    minutes: float
    reason: str
    items: list[str] = field(default_factory=list)


@dataclass
class CourseStatus:
    key: str
    title: str
    exam: dt.date | None
    days_to_exam: int | None
    work_minutes: float
    available_minutes: float
    pressure: float  # own work / own time to exam: sets priority
    cumulative_pressure: float  # all work due by this exam / time to it: feasibility only
    final_mode: bool
    learned_weight: float
    total_weight: float
    missing_lessons: int
    future_lectures: int
    workload: Workload = field(default_factory=Workload)

    @property
    def progress(self) -> float:
        return self.learned_weight / self.total_weight if self.total_weight else 0.0


@dataclass
class Plan:
    length: float
    steps: list[Step]
    courses: dict[str, CourseStatus]
    candidates: list[Candidate]
    notes: list[str]
    rest_day: bool = False

    @property
    def minutes(self) -> float:
        return sum(s.minutes for s in self.steps)


# --- The planner ----------------------------------------------------------------------------


def cards_by_concept(ps: PlanState) -> dict[str, list]:
    """ps.cards grouped by concept id, in the same order as ps.cards."""
    out: dict[str, list] = {}
    for i, c in ps.cards.items():
        out.setdefault(i.split("/", 1)[0], []).append(c)
    return out


class Planner:
    def __init__(self, lib: Library, items: dict[str, ItemRef], settings: Settings):
        self.lib = lib
        self.items = items
        self.settings = settings
        self.concepts: dict[str, Concept] = lib.all_concepts()
        self.concept_set: dict[str, str] = {}  # concept id -> content set key
        for key, cs in lib.sets.items():
            for cid in cs.concepts:
                self.concept_set[cid] = key
        self.active: dict[str, Course] = {
            key: cs.course for key, cs in lib.sets.items()
            if cs.course is not None and cs.course.status == "active"
        }
        self.dependents: dict[str, set[str]] = {cid: set() for cid in self.concepts}
        for cid in self.concepts:
            for anc in lib.ancestors(cid):
                if anc in self.dependents:
                    self.dependents[anc].add(cid)
        self.items_by_concept: dict[str, list[ItemRef]] = {}
        for ref in items.values():
            self.items_by_concept.setdefault(ref.concept_id, []).append(ref)
        # Shared concepts count toward the earliest-exam active course that needs them.
        self.owner: dict[str, str] = {}
        for cid, key in self.concept_set.items():
            if key != SHARED:
                self.owner[cid] = key
        for cid, key in self.concept_set.items():
            if key == SHARED:
                needing = {self.concept_set[d] for d in self.dependents[cid]
                           if self.concept_set.get(d) in self.active}
                if needing:
                    self.owner[cid] = min(needing, key=lambda k: (self.exam_date(k, dt.date.today()), k))
        self.lecture_edges, self.lecture_order, self.lecture_rank = self.lecture_graph()
        # Memo for multiplier(): the forecast asks for it thousands of times. Keyed by the
        # identity of ps.timed, which is never changed after plan_state_from_study (copies get a
        # new dict); the entry keeps that dict alive so its id cannot be reused.
        self._mult_memo: dict[tuple[str, int], tuple[dict, float, float]] = {}
        self._future_memo: dict[str, list[int]] = {}
        self._future_min_memo: dict[str, float] = {}

    # -- lecture graph -----------------------------------------------------------------------------

    def lecture_graph(self) -> tuple[dict[str, set[tuple[int, int]]], dict[str, list[int]], dict[str, float]]:
        """Per course: edges a -> b when a concept of lecture b builds (directly or through
        other concepts) on a concept of lecture a; the lectures in an order that respects
        those edges (lecture number breaks ties; a cycle falls back to number order); and
        each concept's rank in that order. Concepts without a lecture (shared foundations,
        background) rank just before the earliest lecture that needs them."""
        edges: dict[str, set[tuple[int, int]]] = {}
        order: dict[str, list[int]] = {}
        rank: dict[str, float] = {}
        for key, cs in self.lib.sets.items():
            if key == SHARED or cs.course is None:
                continue
            own = [c for c in cs.concepts.values() if c.lecture]
            lectures = sorted({c.lecture for c in own} | {lec.n for lec in cs.course.lectures})
            e = set()
            for c in own:
                for anc in self.lib.ancestors(c.id):
                    a = self.concepts.get(anc)
                    if a and self.concept_set.get(anc) == key and a.lecture and a.lecture != c.lecture:
                        e.add((a.lecture, c.lecture))
            edges[key] = e
            indeg = {n: 0 for n in lectures}
            for a, b in e:
                indeg[b] = indeg.get(b, 0) + 1
            done: list[int] = []
            ready = sorted(n for n, d in indeg.items() if d == 0)
            while ready:
                n = ready.pop(0)
                done.append(n)
                for a, b in sorted(e):
                    if a == n:
                        indeg[b] -= 1
                        if indeg[b] == 0:
                            ready = sorted(ready + [b])
            done += [n for n in sorted(indeg) if n not in done]  # cycle: number order
            order[key] = done
            pos = {n: i for i, n in enumerate(done)}
            for c in own:
                rank[c.id] = float(pos[c.lecture])
        for cid in self.concepts:
            if cid not in rank:
                dep = [rank[d] for d in self.dependents.get(cid, ()) if d in rank]
                rank[cid] = (min(dep) - 0.5) if dep else 0.0
        return edges, order, rank

    # -- helpers ---------------------------------------------------------------------------

    def exam_date(self, key: str, today: dt.date) -> dt.date:
        course = self.active.get(key)
        if course is None or course.exam.date is None:
            return today + dt.timedelta(days=NO_EXAM_HORIZON_DAYS)
        return course.exam.date

    def lesson_minutes(self, cid: str, ps: PlanState) -> float:
        return self.concepts[cid].est_minutes * self.multiplier(self.owner.get(cid, self.concept_set.get(cid, SHARED)), ps)

    # -- difficulty and pace -----------------------------------------------------------------------

    def difficulty(self, key: str) -> tuple[int, str]:
        """(level 1..5, source): the user's rating, else Claude's estimate, else average."""
        if key in self.settings.course_difficulty:
            return self.settings.course_difficulty[key], "your rating"
        course = self.lib.sets[key].course if key in self.lib.sets else None
        if course is not None and course.difficulty_estimate is not None:
            return course.difficulty_estimate.level, "estimate"
        return 3, "default"

    def factor(self, key: str) -> float:
        return DIFFICULTY_FACTORS[self.difficulty(key)[0]]

    def course_pace(self, key: str, ps: PlanState) -> tuple[float, int] | None:
        """The course's own measured pace (actual / estimated lesson minutes), once it has
        enough timed lessons. It already reflects how hard the course is for this user."""
        timed = [(a, self.concepts[c].est_minutes) for c, a in ps.timed.items()
                 if c in self.concepts and self.owner.get(c, self.concept_set.get(c)) == key]
        if len(timed) < PACE_MIN_LESSONS:
            return None
        lo, hi = COURSE_PACE_BOUNDS
        return min(hi, max(lo, sum(a for a, _ in timed) / sum(b for _, b in timed))), len(timed)

    def general_speed(self, ps: PlanState) -> float:
        """The user's speed relative to difficulty-adjusted estimates, across all courses."""
        timed = [(a, self.concepts[c].est_minutes * self.factor(self.owner.get(c, self.concept_set.get(c, SHARED))))
                 for c, a in ps.timed.items() if c in self.concepts]
        if len(timed) < PACE_MIN_LESSONS:
            return ps.pace
        return min(1.5, max(0.4, sum(a for a, _ in timed) / sum(b for _, b in timed)))

    def multiplier(self, key: str, ps: PlanState) -> float:
        """Lesson-time multiplier for a course: its measured pace if known, else its
        difficulty factor times the user's general speed."""
        memo = self._mult_memo.get((key, id(ps.timed)))
        if memo is not None and memo[0] is ps.timed and memo[1] == ps.pace:
            return memo[2]
        measured = self.course_pace(key, ps)
        value = measured[0] if measured is not None else self.factor(key) * self.general_speed(ps)
        self._mult_memo[(key, id(ps.timed))] = (ps.timed, ps.pace, value)
        return value

    def has_lesson(self, cid: str) -> bool:
        key = self.concept_set.get(cid)
        c = self.concepts.get(cid)
        return bool(key and c and c.slug in self.lib.sets[key].lesson_files)

    def mastery(self, cid: str, ps: PlanState, now: dt.datetime,
                by_concept: dict[str, list] | None = None) -> float:
        if not ps.learned(cid):
            return 0.0
        if by_concept is not None:
            cards = by_concept.get(cid, [])
        else:
            cards = [c for i, c in ps.cards.items() if i.split("/", 1)[0] == cid]
        if cards:
            m = sum(sch.retrievability(c, now) for c in cards) / len(cards)
        elif ps.known.get(cid):
            m = 0.8
        else:
            m = 0.6 * ps.lessons_done.get(cid, 1.0)
        if any(r.item.type == "calc" for r in self.items_by_concept.get(cid, [])):
            m *= STAGE_FACTOR[ps.stage(cid)]
        return max(0.0, min(1.0, m))

    def available_minutes(self, start: dt.datetime, end: dt.date, ps: PlanState) -> float:
        """Study minutes from now until (not including) `end`: today's remainder, then weekdays."""
        today = start.date()
        total = max(0.0, self.day_minutes(today) - ps.minutes_today) if end > today else 0.0
        d = today + dt.timedelta(days=1)
        while d < end:
            total += self.day_minutes(d)
            d += dt.timedelta(days=1)
        return total

    def day_minutes(self, day: dt.date) -> float:
        return float(self.settings.availability_minutes.get(WEEKDAYS[day.weekday()], 0))

    def signal_boost(self, c: Concept) -> float:
        key = self.concept_set.get(c.id)
        course = self.lib.sets[key].course if key else None
        if not course or not c.signals:
            return 1.0
        weights = {s.id: s.weight for s in course.signals}
        levels = {weights.get(sid) for sid in c.signals}
        return 1.2 if "high" in levels else 1.1 if "medium" in levels else 1.0

    def final_mode(self, key: str, today: dt.date) -> bool:
        course = self.active.get(key)
        if course is None or course.exam.date is None:
            return False
        return 0 <= (course.exam.date - today).days <= self.settings.final_mode_days

    # -- course balance ---------------------------------------------------------------------------

    def course_shares(self, status: dict[str, "CourseStatus"]) -> dict[str, float]:
        """Each course's fair share of study time: its remaining work over the time left
        until its own exam, normalised over the courses that still have work."""
        rate = {k: st.work_minutes / max(1.0, st.available_minutes) for k, st in status.items()
                if st.work_minutes > 0 and (st.days_to_exam is None or st.days_to_exam >= 0)}
        total = sum(rate.values())
        return {k: r / total for k, r in rate.items()} if total else {}

    def step_minutes_by_course(self, step: "Step") -> dict[str, float]:
        """A step's minutes, attributed to courses (warm-ups and drills can mix courses)."""
        if step.items:
            out: dict[str, float] = {}
            for i in step.items:
                ref = self.items.get(i)
                if ref is not None:
                    k = self.owner.get(ref.concept_id, ref.cs.key)
                    out[k] = out.get(k, 0.0) + item_minutes(ref)
            total = sum(out.values())
            if total > 0:  # scale to the step's own minutes (drills may be cut short)
                return {k: v * step.minutes / total for k, v in out.items()}
        return {step.course: step.minutes}

    def deficits(self, ps: PlanState, today: dt.date, shares: dict[str, float], steps: list["Step"],
                 length: float) -> tuple[dict[str, float], dict[str, float]]:
        """(deficit, minutes spent) per course: share x (minutes of the last RECENT_DAYS days +
        this session) minus what the course actually got. Positive = behind its share."""
        spent: dict[str, float] = {}
        for day, k, m in ps.recent:
            if (today - day).days < RECENT_DAYS:
                spent[k] = spent.get(k, 0.0) + m
        for st in steps:
            for k, m in self.step_minutes_by_course(st).items():
                spent[k] = spent.get(k, 0.0) + m
        total = sum(spent.values()) + length
        return {k: sh * total - spent.get(k, 0.0) for k, sh in shares.items()}, spent

    def lesson_block(self, key: str, sim: PlanState, now: dt.datetime, status: dict[str, "CourseStatus"],
                     budget: float, taken: set[str]) -> list[Candidate]:
        """The course's next lessons in lecture order (prerequisites first), within the budget.
        `sim` is updated as if each chosen lesson were done, so dependents can follow."""
        out: list[Candidate] = []
        used = 0.0
        while len(out) < MAX_BLOCK_LESSONS:
            fits = [c for c in self.candidates(sim, now, status)
                    if c.kind == "learn" and c.course == key and c.concept not in taken and used + c.minutes <= budget]
            if not fits:
                break
            c = min(fits, key=lambda c: (self.lecture_rank.get(c.concept, 0.0), -c.score, c.concept))
            out.append(c)
            used += c.minutes
            taken.add(c.concept)
            sim.lessons_done[c.concept] = 1.0
        return out

    def lesson_steps(self, block: list[Candidate], course_reason: str) -> list["Step"]:
        out = []
        for i, c in enumerate(block):
            concept = self.concepts[c.concept]
            where = f"lecture {concept.lecture}" if concept.lecture else "background it needs"
            lead = f"{course_reason}; " if i == 0 else ""
            out.append(Step("learn", c.course, f"Lesson: {concept.title}", c.minutes,
                            f"{lead}next in lecture order ({where}); {c.reason}", concept=c.concept))
        return out

    def course_reason(self, key: str, shares: dict[str, float], spent: dict[str, float]) -> str:
        total = sum(spent.values())
        got = spent.get(key, 0.0) / total if total else 0.0
        return (f"{self.active[key].title} should get {shares.get(key, 0):.0%} of your time "
                f"(its share of the remaining work before its exam); it got {got:.0%} over the last "
                f"{RECENT_DAYS} days and this session")

    # -- step 1: pressure --------------------------------------------------------------------

    def course_status(self, ps: PlanState, now: dt.datetime) -> dict[str, CourseStatus]:
        today = now.date()
        by_concept = cards_by_concept(ps)
        m = {cid: self.mastery(cid, ps, now, by_concept) for cid in self.owner}
        # Nothing is ever dropped or shortened: the workload only sets pressure (priority and
        # course balance). When it exceeds the study time, Home says so.
        workloads = {key: self.workload(key, ps, now, m=m) for key in self.active}

        order = sorted(self.active, key=lambda k: (self.exam_date(k, today), k))
        out: dict[str, CourseStatus] = {}
        for key in order:
            exam = self.exam_date(key, today)
            avail = max(1.0, self.available_minutes(now, exam, ps))
            # Every course whose exam is on or before this one, same-day exams included.
            earlier = [k for k in order if self.exam_date(k, today) <= exam]

            cumulative = sum(workloads[k].total for k in earlier) / avail
            course = self.active[key]
            owned = [cid for cid, o in self.owner.items() if o == key and self.concept_set[cid] == key]
            out[key] = CourseStatus(
                key=key, title=course.title, exam=course.exam.date,
                days_to_exam=(course.exam.date - today).days if course.exam.date else None,
                work_minutes=workloads[key].total, available_minutes=avail,
                pressure=workloads[key].total / avail, cumulative_pressure=cumulative,
                final_mode=self.final_mode(key, today),
                learned_weight=sum(self.concepts[c].exam_weight for c in owned if ps.learned(c)),
                total_weight=sum(self.concepts[c].exam_weight for c in owned),
                missing_lessons=sum(1 for c, o in self.owner.items()
                                    if o == key and not self.has_lesson(c) and not ps.learned(c)
                                    and not (self.concepts[c].diagnostic and c not in ps.known)),
                future_lectures=len(self.future_lectures(key)),
                workload=workloads[key],
            )
        return out

    def prep_minutes(self, key: str) -> tuple[float, bool]:
        """(minutes of practice exams and problems, set by the user?). Off when exam_prep_days is 0."""
        if self.settings.exam_prep_days == 0:
            return 0.0, False
        if key in self.settings.exam_prep_hours:
            return self.settings.exam_prep_hours[key] * 60, True
        cs = self.lib.sets.get(key)
        return (default_prep_hours(cs) * 60 if cs else 0.0), False

    def prep_start(self, key: str, today: dt.date) -> dt.date:
        return self.exam_date(key, today) - dt.timedelta(days=self.settings.exam_prep_days)

    def workload(self, key: str, ps: PlanState, now: dt.datetime,
                 m: dict[str, float] | None = None) -> Workload:
        """Remaining work for a course until its exam (SPEC 6.4 step 1):
        - lessons: ready ones, ones not written yet, and lectures not built yet;
        - drills: DRILL_MINUTES_PER_CONCEPT x difficulty per concept below 80% mastery that has
          (or, with no questions written yet, will get) problems; weight-1 concepts without
          questions are assumed to need none;
        - reviews: each question comes back about log(1 + D / s) / log(2.5) more times before
          the exam (D days left, s its interval; questions not introduced yet start half-way);
        - exam preparation: practice exams and problems (prep_minutes)."""
        today = now.date()
        w = Workload()
        days_left = max(0, (self.exam_date(key, today) - today).days)
        half = days_left / 2
        factor = self.factor(key)
        drill = DRILL_MINUTES_PER_CONCEPT * factor
        pending_reviews = PENDING_ITEMS_PER_CONCEPT * PENDING_ITEM_MINUTES
        for cid, owner in self.owner.items():
            if owner != key:
                continue
            c = self.concepts[cid]
            items = self.items_by_concept.get(cid, [])
            has_drills = any(r.item.type in DRILL_TYPES for r in items)
            learned = ps.learned(cid)
            if not learned:
                mins = self.lesson_minutes(cid, ps)
                if self.has_lesson(cid):
                    w.lessons_ready += mins
                else:
                    w.lessons_unwritten += mins
            mastery = (m[cid] if m is not None and cid in m else self.mastery(cid, ps, now)) if learned else 0.0
            if not items:
                if c.exam_weight >= 2 and mastery < DRILL_THRESHOLD:
                    w.drills += drill
                    w.pending += drill
                r = pending_reviews * expected_reviews(days_left if learned else half, 1)
                w.reviews += r
                w.pending += r
                continue
            if has_drills and mastery < DRILL_THRESHOLD:
                w.drills += drill
            for ref in items:
                card = ps.cards.get(ref.item.id)
                if card is not None:
                    w.reviews += item_minutes(ref) * expected_reviews(days_left, card.stability or 1.0)
                elif ref.item.type in ("recall", "explain"):
                    w.reviews += item_minutes(ref) * expected_reviews(days_left if learned else half, 1)
        future = self.future_lectures(key)
        if future:
            own = [c for c in self.concepts.values() if self.concept_set.get(c.id) == key and c.lecture]
            lectures = {c.lecture for c in own}
            n = (len(own) / len(lectures) if lectures else DEFAULT_CONCEPTS_PER_LECTURE) * len(future)
            w.lessons_unwritten += self.future_lecture_minutes(key) * self.multiplier(key, ps)
            extra = n * (drill + pending_reviews * expected_reviews(half, 1))
            w.drills += n * drill
            w.reviews += extra - n * drill
            w.pending += extra
        w.prep, w.prep_from_settings = self.prep_minutes(key)
        return w

    def future_lectures(self, key: str) -> list[int]:
        """Lectures without concepts yet. The schedule comes from course.yaml `lectures`, or,
        if that is empty, from the lecture numbers on the reading list."""
        course = self.active.get(key)
        if not course:
            return []
        built = {c.lecture for c in self.concepts.values() if self.concept_set.get(c.id) == key and c.lecture}
        numbers = [lec.n for lec in course.lectures]
        if not numbers:
            top = max((r.lecture for r in course.readings if r.lecture), default=0)
            numbers = list(range(1, top + 1))
        self._future_memo[key] = [n for n in numbers if n not in built]
        return list(self._future_memo[key])

    def future_lecture_minutes(self, key: str) -> float:
        if key not in self._future_min_memo:
            self._future_min_memo[key] = self._future_lecture_minutes(key)
        return self._future_min_memo[key]

    def _future_lecture_minutes(self, key: str) -> float:
        future = self.future_lectures(key)
        if not future:
            return 0.0
        own = [c for c in self.concepts.values() if self.concept_set.get(c.id) == key and c.lecture]
        lectures = {c.lecture for c in own}
        per = sum(c.est_minutes for c in own) / len(lectures) if lectures else DEFAULT_LECTURE_MINUTES
        return per * len(future)

    # -- step 2 and 3: candidates and scores -------------------------------------------------------

    def candidates(self, ps: PlanState, now: dt.datetime, status: dict[str, CourseStatus]) -> list[Candidate]:
        today = now.date()
        by_concept = cards_by_concept(ps)
        m = {cid: self.mastery(cid, ps, now, by_concept) for cid in self.concepts}
        out: list[Candidate] = []
        for cid, c in self.concepts.items():
            key = self.owner.get(cid)
            if key not in status:
                continue
            pressure = status[key].pressure
            base = (c.exam_weight / 3) * (1 - m[cid]) * (1 + pressure)
            if cid in ps.irrelevant:
                base *= 0.5
            exam_bit = (f"exam in {status[key].days_to_exam} days (pressure {pressure:.2f})"
                        if status[key].days_to_exam is not None else f"no exam date (pressure {pressure:.2f})")
            if not ps.learned(cid):
                if not self.has_lesson(cid):
                    continue
                if not all(self.prereq_met(p, ps, m) for p in c.prereqs):
                    continue
                downstream = len(self.dependents[cid])
                score = base * (1 + 0.2 * math.log(1 + downstream)) * self.signal_boost(c)
                unlocks = f", unlocks {downstream} concept{'s' if downstream != 1 else ''}" if downstream else ""
                out.append(Candidate("learn", key, cid, score, self.lesson_minutes(cid, ps),
                                     f"Weight {c.exam_weight}{unlocks}; {exam_bit}"))
            elif m[cid] < DRILL_THRESHOLD:
                drill_items = [r.item.id for r in self.items_by_concept.get(cid, []) if r.item.type in DRILL_TYPES]
                if not drill_items:
                    continue
                boost = min(1.6, 1 + 0.2 * ps.overconfident.get(cid, 0))
                score = base * 0.9 * boost
                over = f"; {ps.overconfident[cid]} confident miss(es) recently" if ps.overconfident.get(cid) else ""
                out.append(Candidate("drill", key, cid, score, DRILL_MINUTES_PER_CONCEPT,
                                     f"Mastery {m[cid]:.0%} < 80%, weight {c.exam_weight}{over}; {exam_bit}",
                                     drill_items))
        for key, st in status.items():
            if st.final_mode:
                exam_items = [r.item.id for r in self.items.values()
                              if r.cs.key == key and r.item.type == "exam_q"]
                if exam_items:
                    out.append(Candidate("exam_sim", key, None, (1 + st.pressure) * 1.5,
                                         sum(item_minutes(self.items[i]) for i in exam_items),
                                         f"Final mode: exam in {st.days_to_exam} days", exam_items))
        return sorted(out, key=lambda c: (-c.score, c.kind, c.concept or ""))

    def due_reviews(self, ps: PlanState, now: dt.datetime) -> list[tuple[ItemRef, float]]:
        """(item, days until its lenience window closes), most urgent first."""
        now_utc = sch.to_utc(now)
        lenience = dt.timedelta(days=self.settings.lenience_days)
        out = []
        for item_id, card in ps.cards.items():
            ref = self.items.get(item_id)
            if ref is None or card.due > now_utc:
                continue
            key = self.owner.get(ref.concept_id, ref.cs.key)
            if key not in self.active and ref.cs.key != SHARED:
                continue
            out.append((ref, (card.due + lenience - now_utc).total_seconds() / 86400))
        return sorted(out, key=lambda x: (x[1], x[0].item.id))

    # -- step 4: the session ------------------------------------------------------------------------

    def plan(self, ps: PlanState, now: dt.datetime, length: float | None = None) -> Plan:
        today = now.date()
        status = self.course_status(ps, now)
        cands = self.candidates(ps, now, status)
        notes = self.notes(status)
        if ps.pace_lessons >= PACE_MIN_LESSONS:
            notes.append(f"Your pace: lessons take you {ps.pace:.2f}x the estimated time "
                         f"(from {ps.pace_lessons} lessons); all plans use this.")
        notes.extend(self.difficulty_notes(ps))
        remaining_today = max(0.0, self.day_minutes(today) - ps.minutes_today)
        rest_day = length is None and remaining_today < 1
        L = float(length) if length else min(float(self.settings.default_session_minutes), remaining_today)
        steps: list[Step] = []
        if L < 1:
            return Plan(0, [], status, cands, notes, rest_day=True)
        left = L

        # 1. Warm-up reviews, interleaved across courses and item types.
        due = self.due_reviews(ps, now)
        due_minutes = sum(item_minutes(r) for r, _ in due)
        share = 0.40 if due_minutes > 2 * 0.25 * self.settings.default_session_minutes else 0.25
        budget = share * L
        chosen, used = [], 0.0
        for ref, _days in interleave(due):
            if used + item_minutes(ref) > budget and chosen:
                break
            chosen.append(ref)
            used += item_minutes(ref)
        n_due = len(chosen)
        # Questions from lessons finished outside a session have never been introduced:
        # bring them in after the due reviews, within the same warm-up budget.
        for ref in self.unintroduced(ps):
            if used + item_minutes(ref) > budget:
                break
            chosen.append(ref)
            used += item_minutes(ref)
        if chosen:
            parts = []
            if n_due:
                closing = sum(1 for r, d in due if r in chosen and d < 1)
                parts.append(f"{len(due)} due" + (f", {closing} window{'s' if closing != 1 else ''} close within a day"
                                                  if closing else ""))
                if n_due < len(due):
                    parts.append(f"{len(due) - n_due} more wait (warm-up capped at {share:.0%} of the session)")
            if len(chosen) > n_due:
                parts.append(f"{len(chosen) - n_due} new from lessons you finished")
            steps.append(Step("review", "mixed" if len({r.cs.key for r in chosen}) > 1 else chosen[0].cs.key,
                              f"Warm-up: {len(chosen)} question{'s' if len(chosen) != 1 else ''}", used,
                              "; ".join(parts), items=[r.item.id for r in chosen]))
            left -= used

        # 2. Main block. If unchecked background concepts block a course, start with the
        # diagnostic and pick the lesson as if they turn out to be known.
        diag_key, diag = self.pending_diagnostic(ps, status, now)
        if diag:
            course = self.active[diag_key]
            steps.append(Step("diagnostic", diag_key, f"Background check for {course.title}", DIAGNOSTIC_MINUTES,
                              f"{len(diag)} background concept{'s' if len(diag) != 1 else ''} not checked yet; "
                              f"they block lessons in {course.title}", concepts=diag))
            left -= DIAGNOSTIC_MINUTES
            assumed = ps.copy()
            for cid in diag:
                assumed.known[cid] = True
            status_assumed = self.course_status(assumed, now)
            cands = self.candidates(assumed, now, status_assumed)
        main: Candidate | None = None
        final_main = False  # final mode chose the main block; lesson blocks still follow (SPEC 6.4)
        final_keys = [k for k, s in status.items() if s.final_mode]
        if final_keys:
            key = min(final_keys, key=lambda k: status[k].exam)
            sims = [c for c in cands if c.kind == "exam_sim" and c.course == key]
            if sims:
                main = sims[0]
                steps.append(Step("exam_sim", key, f"Exam practice: {status[key].title}",
                                  min(main.minutes, left), main.reason, items=main.items))
                left -= min(main.minutes, left)
            else:
                weak = sorted([c for c in cands if c.kind == "drill" and c.course == key
                               and self.concepts[c.concept].exam_weight == 3],
                              key=lambda c: self.mastery(c.concept, ps, now))
                if weak:
                    main = weak[0]
            final_main = main is not None
        # Course balance: blocks go to the course furthest below its fair share of time.
        shares = self.course_shares(status)
        sim = (assumed if diag else ps).copy()
        taken: set[str] = set()
        used_courses: list[str] = []
        first_block: list[Candidate] = []
        balance_drill = False
        if main is None:
            close_reserve = 6.0
            deficit, spent = self.deficits(ps, today, shares, steps, L)
            # A course whose lessons wait on a weak prerequisite gets a drill instead, which unblocks them.
            with_work = {c.course for c in cands if c.kind in ("learn", "drill")}
            for key in sorted(with_work, key=lambda k: (-deficit.get(k, 0.0), self.exam_date(k, today), k)):
                room = max(0.0, left - close_reserve)
                block = self.lesson_block(key, sim, now, status, max(BLOCK_SHARE * room, 1.0), taken)
                if not block:
                    block = self.lesson_block(key, sim, now, status, room if steps else left, taken)
                if block:
                    first_block = block
                    main = block[0]
                    used_courses.append(key)
                    steps.extend(self.lesson_steps(block, self.course_reason(key, shares, spent)))
                    left -= sum(c.minutes for c in block)
                    break
                main = next((c for c in cands if c.kind == "drill" and c.course == key and c.minutes <= left), None)
                if main is not None:
                    main = replace(main, reason=f"{self.course_reason(key, shares, spent)}; {main.reason}")
                    balance_drill = True
                    break
            if main is None:
                main = next((c for c in cands if c.kind == "drill" and c.minutes <= left), None)
        if main is not None and main.kind == "learn":
            pass  # the first block's lessons are already in `steps`
        elif main is not None and main.kind == "drill" and not any(s.kind == "exam_sim" for s in steps):
            items = self.drill_items([main.concept], ps)
            mins = min(left, sum(item_minutes(self.items[i]) for i in items))
            steps.append(Step("drill", main.course, f"Drill: {self.concepts[main.concept].title}", mins,
                              main.reason, concept=main.concept, items=items, concepts=[main.concept]))
            left -= mins

        # 4 (reserved). Close: 2-3 retrieval prompts on the first block's lessons.
        close_items: list[str] = []
        if first_block:
            for c in first_block:
                close_items += self.close_items(c.concept, ps)[: 3 - len(close_items)]
                if len(close_items) >= 3:
                    break
        close_minutes = sum(item_minutes(self.items[i]) for i in close_items)

        # 3. Drill block: 2-3 learned concepts of the same course, calc and perturb mixed.
        drill_left = left - close_minutes
        course_key = main.course if main is not None else (cands[0].course if cands else None)
        used_concepts = {s.concept for s in steps if s.kind == "drill"}
        drills = [c for c in cands if c.kind == "drill" and c.course == course_key and c.concept not in used_concepts][:3]
        if drill_left >= 5 and drills:
            items = self.drill_items([c.concept for c in drills], ps)
            picked, mins = [], 0.0
            for i in items:
                if mins + item_minutes(self.items[i]) > drill_left:
                    break
                picked.append(i)
                mins += item_minutes(self.items[i])
            if picked:
                names = ", ".join(self.concepts[c.concept].title for c in drills)
                steps.append(Step("drill", course_key, f"Drill: {len(picked)} mixed items", mins,
                                  f"Mastery below 80% in {names}; mixing problem types trains choosing the method",
                                  items=picked, concepts=[c.concept for c in drills]))
                left -= mins

        # More blocks while the session has room: the course now furthest below its share,
        # preferring courses not in this session yet (interleaving), each in lecture order.
        if first_block or balance_drill or final_main:
            if balance_drill:
                used_courses.append(main.course)
            while len(used_courses) < MAX_BLOCKS and left - close_minutes >= 1:
                deficit, spent = self.deficits(ps, today, shares, steps, L)
                with_lessons = {c.course for c in self.candidates(sim, now, status)
                                if c.kind == "learn" and c.concept not in taken}
                order = sorted(with_lessons, key=lambda k: (k in used_courses, -deficit.get(k, 0.0),
                                                            self.exam_date(k, today), k))
                block, key = [], None
                for key in order:
                    block = self.lesson_block(key, sim, now, status, left - close_minutes, taken)
                    if block:
                        break
                if not block:
                    break
                used_courses.append(key)
                steps.extend(self.lesson_steps(block, self.course_reason(key, shares, spent)))
                left -= sum(c.minutes for c in block)

        if close_items:
            c = self.concepts[first_block[0].concept]
            names = sorted({self.items[i].concept_id for i in close_items})
            about = c.title if len(names) == 1 else f"{len(names)} of this session's lessons"
            steps.append(Step("close", first_block[0].course, f"Close: {len(close_items)} questions on {about}",
                              close_minutes, "Retrieval right after the lesson; these become review cards",
                              concept=first_block[0].concept, items=close_items))
        return Plan(L, steps, status, cands, notes)

    def prereq_met(self, p: str, ps: PlanState, m: dict[str, float]) -> bool:
        """Learned with mastery >= 0.6, or known. A prerequisite without questions cannot
        raise its mastery through reviews, so finishing its lesson is enough."""
        if not ps.learned(p):
            return False
        return m.get(p, 0) >= LEARNED_THRESHOLD or ps.known.get(p, False) or not self.items_by_concept.get(p)

    def unintroduced(self, ps: PlanState) -> list[ItemRef]:
        """Recall/explain items of learned concepts (active courses) that never became cards.
        Drill-type items (calc, perturb, paper) are introduced through drills instead."""
        out = []
        for cid in sorted(self.concepts):
            if not ps.learned(cid) or self.owner.get(cid) not in self.active:
                continue
            for ref in self.items_by_concept.get(cid, []):
                it = ref.item
                if it.id not in ps.cards and it.type in ("recall", "explain"):
                    out.append(ref)
        return sorted(out, key=lambda r: ({"recall": 0}.get(r.item.type, 1), r.item.id))

    def unchecked_background(self, key: str, ps: PlanState) -> list[str]:
        """Diagnostic-candidate concepts behind a course's concepts that have no answer yet."""
        closure = set()
        for cid, k in self.concept_set.items():
            if k == key:
                closure |= self.lib.ancestors(cid)
        return sorted(cid for cid in closure if self.concepts.get(cid) and self.concepts[cid].diagnostic
                      and cid not in ps.known and cid not in ps.lessons_done)

    def pending_diagnostic(self, ps: PlanState, status: dict[str, CourseStatus],
                           now: dt.datetime) -> tuple[str | None, list[str]]:
        """SPEC 6.4: a diagnostic before a course's first lesson; also whenever unchecked
        background concepts block every lesson of the course. Earliest exam first."""
        for key in sorted(status, key=lambda k: (self.exam_date(k, now.date()), k)):
            pending = self.unchecked_background(key, ps)
            if not pending:
                continue
            first_lesson = not any(self.concept_set.get(c) == key for c in ps.lessons_done)
            pending_set = set(pending)
            blocks_a_lesson = any(
                self.concept_set.get(cid) == key and not ps.learned(cid) and self.has_lesson(cid)
                and self.lib.ancestors(cid) & pending_set
                for cid in self.concepts
            )
            if first_lesson or blocks_a_lesson:
                return key, pending
        return None, []

    def drill_items(self, concepts: list[str], ps: PlanState) -> list[str]:
        """Calc items at the concept's current stage and perturb/paper items, interleaved."""
        per = []
        for cid in concepts:
            lst = [r for r in self.items_by_concept.get(cid, [])
                   if (r.item.type == "calc" and r.item.stage == ps.stage(cid)) or r.item.type in ("perturb", "paper")]
            per.append(sorted(lst, key=lambda r: (r.item.type != "calc", r.item.id)))
        out = []
        for i in range(max((len(x) for x in per), default=0)):
            for lst in per:
                if i < len(lst):
                    out.append(lst[i].item.id)
        return out

    def close_items(self, cid: str, ps: PlanState) -> list[str]:
        fresh = [r for r in self.items_by_concept.get(cid, [])
                 if r.item.id not in ps.cards and r.item.type in ("recall", "explain", "perturb")]
        fresh.sort(key=lambda r: ({"recall": 0, "explain": 1, "perturb": 2}[r.item.type], r.item.id))
        return [r.item.id for r in fresh[:3]]

    def difficulty_notes(self, ps: PlanState) -> list[str]:
        out = []
        for key, course in sorted(self.active.items(), key=lambda kv: kv[1].title):
            level, source = self.difficulty(key)
            measured = self.course_pace(key, ps)
            if measured is not None:
                out.append(f"{course.title}: lessons take you {measured[0]:.2f}x the estimate "
                           f"(measured over {measured[1]} lessons); difficulty {level}/5 still scales drill time.")
            elif source != "default":
                who = "your rating" if source == "your rating" else "Claude's estimate; set your own on Settings"
                out.append(f"{course.title}: difficulty {level}/5 ({DIFFICULTY_LABELS[level]}, {who}), "
                           f"so its time estimates are x{DIFFICULTY_FACTORS[level]:g}.")
        return out

    def notes(self, status: dict[str, CourseStatus]) -> list[str]:
        out = []
        for st in status.values():
            if st.cumulative_pressure > 1:
                out.append(f"{st.title}: the estimate is more work than your study time before its exam, "
                           f"counting earlier exams too ({st.available_minutes / 60:.0f} h available; load "
                           f"{st.cumulative_pressure:.2f}). Everything stays in the plan; add study time on the "
                           f"Settings page if you fall behind.")
            if st.total_weight == 0:
                out.append(f"{st.title}: no concepts built yet, so its workload is estimated from "
                           f"{st.future_lectures} lecture{'s' if st.future_lectures != 1 else ''} "
                           "(run /ingest and /build-graph in Claude Code).")
            if st.missing_lessons:
                out.append(f"{st.title}: {st.missing_lessons} concept{'s' if st.missing_lessons != 1 else ''} "
                           "still need lessons (run /build-lessons in Claude Code).")
        return out


def interleave(due: list[tuple[ItemRef, float]]) -> list[tuple[ItemRef, float]]:
    """Round-robin across (course, item type) groups, keeping urgency order inside each group."""
    groups: dict[tuple[str, str], list[tuple[ItemRef, float]]] = {}
    for ref, days in due:
        groups.setdefault((ref.cs.key, ref.item.type), []).append((ref, days))
    keys = sorted(groups, key=lambda k: groups[k][0][1])
    out = []
    while any(groups[k] for k in keys):
        for k in keys:
            if groups[k]:
                out.append(groups[k].pop(0))
    return out
