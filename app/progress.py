"""Learning progress from the event history: FSRS cards, calc stages, mastery (SPEC 6.1-6.3).

A pure function of (events, content, settings). Review events carry the item type and,
for calc items, the stage at the time of the attempt, so later content edits do not
rewrite history.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

from fsrs import Card

from app import scheduler as sch
from app.config import Settings
from app.content.loader import Library
from app.items import ItemRef, all_items
from app.state.events import ReviewEvent, State

STAGES = ("worked", "faded", "solo")
STAGE_FACTOR = {"worked": 0.4, "faded": 0.7, "solo": 1.0}
SUCCESS = 3  # rating >= Good counts as a success for stage progression
STREAK_TO_ADVANCE = 2


@dataclass
class Progress:
    cards: dict[str, Card] = field(default_factory=dict)  # item id -> FSRS card
    reviews: dict[str, list[ReviewEvent]] = field(default_factory=dict)  # item id -> its reviews
    calc_stage: dict[str, str] = field(default_factory=dict)  # concept id -> current stage
    calc_streak: dict[str, int] = field(default_factory=dict)
    durations_by_type: dict[str, list[float]] = field(default_factory=dict)

    def stage(self, concept_id: str) -> str:
        return self.calc_stage.get(concept_id, "worked")

    def median_duration(self, item_type: str) -> float | None:
        return sch.median_or_none(self.durations_by_type.get(item_type, []))


def event_item_type(e: ReviewEvent, items: dict[str, ItemRef]) -> str | None:
    extra = getattr(e, "item_type", None)
    if extra:
        return extra
    ref = items.get(e.item)
    return ref.item.type if ref else None


def event_stage(e: ReviewEvent, items: dict[str, ItemRef]) -> str | None:
    extra = getattr(e, "stage", None)
    if extra:
        return extra
    ref = items.get(e.item)
    return ref.item.stage if ref else None


def build_progress(state: State, lib: Library, settings: Settings) -> Progress:
    items = all_items(lib)
    courses = {key: cs.course for key, cs in lib.sets.items()}
    p = Progress()
    for e in state.reviews:  # already in (ts, id) order
        itype = event_item_type(e, items)
        p.reviews.setdefault(e.item, []).append(e)
        p.durations_by_type.setdefault(itype or "?", []).append(e.duration_s)
        concept = e.item.split("/", 1)[0]
        stage = event_stage(e, items) if itype == "calc" else None

        if itype == "calc" and stage in ("worked", "faded"):
            # Drill attempt: only attempts at the concept's current stage move it forward.
            current = p.stage(concept)
            if stage == current:
                if e.rating >= SUCCESS:
                    p.calc_streak[concept] = p.calc_streak.get(concept, 0) + 1
                    if p.calc_streak[concept] >= STREAK_TO_ADVANCE:
                        p.calc_stage[concept] = STAGES[STAGES.index(current) + 1]
                        p.calc_streak[concept] = 0
                else:
                    p.calc_streak[concept] = 0
            continue  # worked/faded attempts are drills, not FSRS cards (SPEC 6.3)

        card = p.cards.get(e.item) or sch.new_card(e.item, e.ts)
        scheduler = sch.scheduler_for(courses.get(e.course), settings, e.ts)
        p.cards[e.item] = sch.review(card, e.rating, e.ts, scheduler)
    return p


def is_calc_concept(concept_id: str, items: dict[str, ItemRef]) -> bool:
    return any(r.concept_id == concept_id and r.item.type == "calc" for r in items.values())


def mastery(concept_id: str, state: State, progress: Progress, items: dict[str, ItemRef],
            now: dt.datetime) -> float:
    """SPEC 6.2. 0 until the lesson is done (or known via diagnostic); then the mean
    retrievability of the concept's introduced items. Before any item has been reviewed:
    0.8 if known via diagnostic, else 0.6 x the lesson's check score. Calc concepts are
    multiplied by the stage factor (worked 0.4, faded 0.7, solo 1.0)."""
    done = state.lessons_done.get(concept_id)
    known = state.known.get(concept_id, False)
    if not done and not known:
        return 0.0
    cards = [c for item_id, c in progress.cards.items() if item_id.split("/", 1)[0] == concept_id]
    if cards:
        m = sum(sch.retrievability(c, now) for c in cards) / len(cards)
    elif known:
        m = 0.8
    else:
        score = done.check_correct / done.check_total if done.check_total else 1.0
        m = 0.6 * score
    if is_calc_concept(concept_id, items):
        m *= STAGE_FACTOR[progress.stage(concept_id)]
    return max(0.0, min(1.0, m))


@dataclass
class DueEntry:
    ref: ItemRef
    card: Card | None
    kind: str  # "review" (FSRS due), "new" (not yet introduced), "drill" (calc worked/faded)


def due_reviews(progress: Progress, items: dict[str, ItemRef], now: dt.datetime) -> list[DueEntry]:
    now_utc = sch.to_utc(now)
    out = [DueEntry(items[i], c, "review") for i, c in progress.cards.items()
           if i in items and c.due <= now_utc]
    return sorted(out, key=lambda d: d.card.due)


def available_new(state: State, progress: Progress, items: dict[str, ItemRef]) -> list[DueEntry]:
    """Items of concepts whose lesson is done (or known) that are not FSRS cards yet.
    Calc items are offered only at the concept's current stage."""
    out = []
    for ref in items.values():
        cid = ref.concept_id
        if not (cid in state.lessons_done or state.known.get(cid)):
            continue
        it = ref.item
        if it.id in progress.cards:
            continue
        if it.type == "calc":
            current = progress.stage(cid)
            if it.stage != current:
                continue
            out.append(DueEntry(ref, None, "drill" if current != "solo" else "new"))
        else:
            out.append(DueEntry(ref, None, "new"))
    return sorted(out, key=lambda d: d.ref.item.id)
