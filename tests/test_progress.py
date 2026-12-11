"""Replay of review / lesson events into cards, calc stages and mastery."""

from __future__ import annotations

import datetime as dt
import json
import random
import uuid

from app.study import load_study
from app.progress import available_new, due_reviews, mastery
from app.state.events import load_state

CET = dt.timezone(dt.timedelta(hours=2))
T0 = dt.datetime(2026, 10, 4, 9, 0, tzinfo=CET)


def ev(device, etype, minutes, **fields):
    return {"id": str(uuid.UUID(int=random.getrandbits(128))), "ts": (T0 + dt.timedelta(minutes=minutes)).isoformat(),
            "device": device, "type": etype, **fields}


def write_log(root, device, events):
    path = root / "state" / f"events-{device}.jsonl"
    with path.open("a", encoding="utf-8") as f:
        for e in events:
            f.write(json.dumps(e) + "\n")


def review(device, minutes, item, rating, **extra):
    return ev(device, "review", minutes, course="testcourse", item=item, rating=rating,
              confidence=2, duration_s=30, **extra)


def test_calc_stage_progression(content_root):
    # tc:sdf/02 in the fixture is a solo calc item; add a worked and a faded one.
    items = content_root / "courses" / "testcourse" / "items" / "sdf.yaml"
    items.write_text(items.read_text(encoding="utf-8") + (
        "- {id: tc:sdf/03, type: calc, stage: worked, prompt: 'w', answer: 'a'}\n"
        "- {id: tc:sdf/04, type: calc, stage: faded, prompt: 'f', answer: 'a'}\n"), encoding="utf-8")
    write_log(content_root, "laptop", [
        ev("laptop", "lesson_done", 0, course="testcourse", concept="tc:sdf", check_correct=1, check_total=1, duration_s=600),
        review("laptop", 1, "tc:sdf/03", 3),  # worked: success 1
        review("laptop", 2, "tc:sdf/03", 1),  # failure resets
        review("laptop", 3, "tc:sdf/03", 3),
        review("laptop", 4, "tc:sdf/03", 4),  # two in a row -> faded
        review("laptop", 5, "tc:sdf/04", 3),
    ])
    st = load_study(content_root)
    assert st.progress.stage("tc:sdf") == "faded"
    assert st.progress.calc_streak["tc:sdf"] == 1
    assert "tc:sdf/03" not in st.progress.cards  # drills never become FSRS cards
    offered = {d.ref.item.id: d.kind for d in available_new(st.state, st.progress, st.items)}
    assert offered["tc:sdf/04"] == "drill" and "tc:sdf/03" not in offered and "tc:sdf/02" not in offered
    write_log(content_root, "laptop", [review("laptop", 6, "tc:sdf/04", 3)])
    st = load_study(content_root)
    assert st.progress.stage("tc:sdf") == "solo"
    offered = {d.ref.item.id: d.kind for d in available_new(st.state, st.progress, st.items)}
    assert offered["tc:sdf/02"] == "new"


def test_mastery_rules(content_root):
    now = T0 + dt.timedelta(days=1)
    st = load_study(content_root)
    assert mastery("tc:sdf", st.state, st.progress, st.items, now) == 0.0  # nothing done
    write_log(content_root, "laptop", [
        ev("laptop", "lesson_done", 0, course="testcourse", concept="tc:sdf", check_correct=3, check_total=4, duration_s=600),
        ev("laptop", "diagnostic", 1, concept="tc:returns", known=True),
    ])
    st = load_study(content_root)
    # calc concept (has calc items), stage worked (0.4): 0.6 * 3/4 * 0.4
    assert abs(mastery("tc:sdf", st.state, st.progress, st.items, now) - 0.6 * 0.75 * 0.4) < 1e-9
    assert mastery("tc:returns", st.state, st.progress, st.items, now) == 0.8  # known via diagnostic
    write_log(content_root, "laptop", [review("laptop", 2, "tc:sdf/01", 3)])
    st = load_study(content_root)
    # FSRS counts elapsed whole days: same day = full recall; days later it has decayed.
    assert abs(mastery("tc:sdf", st.state, st.progress, st.items, now) - 0.4) < 1e-9
    later = mastery("tc:sdf", st.state, st.progress, st.items, T0 + dt.timedelta(days=6))
    assert 0 < later < 0.4  # retrievability (< 1) x stage factor 0.4


def test_due_counts_survive_restart(content_root):
    write_log(content_root, "laptop", [
        ev("laptop", "lesson_done", 0, course="testcourse", concept="tc:sdf", check_correct=1, check_total=1, duration_s=60),
        review("laptop", 1, "tc:sdf/01", 3, item_type="explain"),
    ])
    later = T0 + dt.timedelta(days=30)
    a = load_study(content_root)
    b = load_study(content_root)  # a "restart": everything rebuilt from the files
    assert [d.ref.item.id for d in due_reviews(a.progress, a.items, later)] == ["tc:sdf/01"]
    assert a.progress.cards["tc:sdf/01"].to_dict() == b.progress.cards["tc:sdf/01"].to_dict()


def test_two_devices_merge_to_identical_state(content_root, tmp_path):
    """Two devices review on their own; after sync each replays both logs. The resulting
    state must be identical whichever device replays it and in whatever file order."""
    write_log(content_root, "laptop", [
        ev("laptop", "lesson_done", 0, course="testcourse", concept="tc:sdf", check_correct=2, check_total=2, duration_s=60),
        review("laptop", 10, "tc:sdf/01", 3),
        review("laptop", 60 * 24 * 3, "tc:sdf/01", 1),
    ])
    write_log(content_root, "desktop", [
        review("desktop", 60 * 24 * 2, "tc:sdf/01", 3),  # interleaves with the laptop's reviews
        review("desktop", 60 * 24 * 3 + 30, "tc:sdf/01", 4),
        ev("desktop", "comment", 5, course="testcourse", lesson="tc:sdf", block="b-int", text="Why?"),
    ])
    s1 = load_study(content_root)

    # The other machine: same files, read from a copy whose logs were written in reverse order.
    import shutil

    other = tmp_path / "other"
    shutil.copytree(content_root, other)
    for p in (other / "state").glob("events-*.jsonl"):
        lines = p.read_text(encoding="utf-8").splitlines()
        p.write_text("\n".join(reversed(lines)) + "\n", encoding="utf-8")
    s2 = load_study(other)

    assert [e.id for e in s1.state.events] == [e.id for e in s2.state.events]
    assert {k: c.to_dict() for k, c in s1.progress.cards.items()} == {k: c.to_dict() for k, c in s2.progress.cards.items()}
    assert set(s1.state.comments) == set(s2.state.comments)
    assert len(s1.progress.reviews["tc:sdf/01"]) == 4
    # The merged history is in time order, regardless of which device wrote what.
    times = [e.ts for e in load_state(content_root / "state")[0].reviews]
    assert times == sorted(times)
