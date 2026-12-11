from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

import pytest

from app.state.events import (
    EventError,
    append_event,
    event_file,
    load_state,
    new_event,
    read_events,
    record,
    replay,
)


def _ev(etype: str, device: str, ts: str, eid: str, **fields) -> dict:
    return {"id": eid, "ts": ts, "device": device, "type": etype, **fields}


def test_append_and_read_roundtrip_utf8(tmp_path):
    state = tmp_path / "state"
    e = record(state, "laptop", "comment", course="investments", lesson="inv:sdf",
               block="b-int", text="Why is β = cov(R, m)/var(m)? Σ ≥ 0")
    raw = event_file(state, "laptop").read_bytes().decode("utf-8")
    assert "β = cov" in raw and raw.endswith("\n")
    loaded = read_events(state)
    assert not loaded.problems
    assert len(loaded.events) == 1
    assert loaded.events[0].id == e["id"]
    assert loaded.events[0].text.endswith("Σ ≥ 0")


def test_new_event_has_common_fields():
    e = new_event("diagnostic", "desk", concept="shared:expectation", known=True)
    assert set(e) >= {"id", "ts", "device", "type"}
    ts = datetime.fromisoformat(e["ts"])
    assert ts.tzinfo is not None


def test_append_only_never_truncates(tmp_path):
    state = tmp_path / "state"
    for i in range(5):
        record(state, "laptop", "skip", course="c", target=f"t{i}", reason="not_now")
    lines = event_file(state, "laptop").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 5
    first = lines[0]
    record(state, "laptop", "skip", course="c", target="t5", reason="not_now")
    lines2 = event_file(state, "laptop").read_text(encoding="utf-8").splitlines()
    assert lines2[:5] == lines and lines2[0] == first and len(lines2) == 6


def test_refuses_to_write_another_devices_file(tmp_path):
    e = new_event("diagnostic", "desktop", concept="x", known=True)
    with pytest.raises(EventError):
        append_event(tmp_path, "laptop", e)


def test_rejects_invalid_events(tmp_path):
    with pytest.raises(EventError):
        new_event("review", "laptop", course="c", item="i", rating=7, confidence=2, duration_s=3)
    with pytest.raises(EventError):
        new_event("not_a_type", "laptop")
    with pytest.raises(EventError):
        event_file(tmp_path, "../evil")


def test_replay_sorts_by_instant_across_offsets_and_devices(tmp_path):
    state = tmp_path / "state"
    state.mkdir()
    # 10:00+02:00 is 08:00 UTC, which is earlier than 09:00+00:00.
    a = _ev("diagnostic", "laptop", "2026-10-01T10:00:00+02:00", "b", concept="k", known=True)
    b = _ev("diagnostic", "desktop", "2026-10-01T09:00:00+00:00", "a", concept="k", known=False)
    (state / "events-laptop.jsonl").write_text(json.dumps(a) + "\n", encoding="utf-8")
    (state / "events-desktop.jsonl").write_text(json.dumps(b) + "\n", encoding="utf-8")
    s, problems = load_state(state)
    assert not problems
    assert [e.device for e in s.events] == ["laptop", "desktop"]
    assert s.known["k"] is False  # the later event wins


def test_replay_ties_broken_by_id():
    ts = "2026-10-01T09:00:00+00:00"
    evs = [
        _ev("diagnostic", "x", ts, "zzz", concept="k", known=True),
        _ev("diagnostic", "y", ts, "aaa", concept="k", known=False),
    ]
    from app.state.events import parse_event

    s = replay([parse_event(e) for e in evs])
    assert [e.id for e in s.events] == ["aaa", "zzz"]
    assert s.known["k"] is True


def test_replay_is_order_independent_and_deduplicates():
    from app.state.events import parse_event

    base = datetime(2026, 10, 1, tzinfo=timezone.utc)
    raw = [
        _ev("review", "laptop", (base + timedelta(minutes=i)).isoformat(), f"id{i}",
            course="c", item=f"c:k/{i:02d}", rating=3, confidence=2, duration_s=10)
        for i in range(10)
    ]
    forward = replay([parse_event(e) for e in raw])
    backward = replay([parse_event(e) for e in reversed(raw + raw[:3])])
    assert [e.id for e in forward.events] == [e.id for e in backward.events]
    assert len(backward.reviews) == 10


def test_bad_lines_are_reported_not_fatal(tmp_path):
    state = tmp_path / "state"
    state.mkdir()
    good = _ev("comment_closed", "laptop", "2026-10-01T09:00:00+00:00", "1", comment_id="c1")
    content = "\n".join([
        json.dumps(good),
        "{not json",
        json.dumps({"id": "2", "ts": "2026-10-01T09:00:00", "device": "laptop",
                    "type": "comment_closed", "comment_id": "x"}),  # no timezone
        "",
    ])
    (state / "events-laptop.jsonl").write_text(content, encoding="utf-8")
    loaded = read_events(state)
    assert len(loaded.events) == 1
    assert [p.line for p in loaded.problems] == [2, 3]


def test_append_after_partial_line_starts_fresh(tmp_path):
    state = tmp_path / "state"
    state.mkdir()
    (state / "events-laptop.jsonl").write_text('{"partial": ', encoding="utf-8")
    record(state, "laptop", "diagnostic", concept="k", known=True)
    loaded = read_events(state)
    assert len(loaded.events) == 1 and len(loaded.problems) == 1


def test_comment_status(tmp_path):
    state = tmp_path / "state"
    c = record(state, "laptop", "comment", course="c", lesson="c:k", block="b1", text="?")
    s, _ = load_state(state)
    assert s.comment_status(c["id"], has_answer=False) == "open"
    assert s.comment_status(c["id"], has_answer=True) == "answered_unread"
    record(state, "laptop", "comment_closed", comment_id=c["id"])
    s, _ = load_state(state)
    assert s.comment_status(c["id"], has_answer=True) == "closed"


def test_last_ts_by_device(tmp_path):
    state = tmp_path / "state"
    record(state, "laptop", "diagnostic", concept="k", known=True)
    e2 = record(state, "desktop", "diagnostic", concept="k", known=True)
    s, _ = load_state(state)
    assert set(s.last_ts_by_device) == {"laptop", "desktop"}
    assert s.last_ts_by_device["desktop"] == datetime.fromisoformat(e2["ts"])
