"""Event log: append and replay (SPEC 5).

Each device writes only to ``state/events-<device>.jsonl``, one JSON object per
line. Lines are only ever appended. The current state is a pure function of the
merged history: all events from all files, sorted by ``(ts, id)``.
"""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

from app.config import DEVICE_ID_RE

# --- Event schemas ----------------------------------------------------------


class _Base(BaseModel):
    # Unknown extra fields are kept, so newer app versions can add fields
    # without older replays failing.
    model_config = ConfigDict(extra="allow")

    id: str
    ts: datetime
    device: str

    @field_validator("ts")
    @classmethod
    def _aware(cls, v: datetime) -> datetime:
        if v.tzinfo is None:
            raise ValueError("ts must include a timezone offset")
        return v


class ReviewEvent(_Base):
    type: Literal["review"]
    course: str
    item: str
    rating: int = Field(ge=1, le=4)
    confidence: int = Field(ge=1, le=3)
    duration_s: float = Field(ge=0)
    rubric_hits: list[int] | None = None


class LessonDoneEvent(_Base):
    type: Literal["lesson_done"]
    course: str
    concept: str
    check_correct: int = Field(ge=0)
    check_total: int = Field(ge=0)
    duration_s: float = Field(ge=0)


class DiagnosticEvent(_Base):
    type: Literal["diagnostic"]
    concept: str
    known: bool


class CommentEvent(_Base):
    type: Literal["comment"]
    course: str
    lesson: str
    block: str
    text: str = Field(min_length=1)


class CommentClosedEvent(_Base):
    type: Literal["comment_closed"]
    comment_id: str


class SessionEvent(_Base):
    type: Literal["session_start", "session_end"]
    session_id: str
    planned_steps: list[Any] = Field(default_factory=list)
    completed_steps: list[Any] = Field(default_factory=list)
    skipped: list[Any] = Field(default_factory=list)


class SkipEvent(_Base):
    type: Literal["skip"]
    course: str
    target: str
    reason: Literal["too_hard", "not_now", "irrelevant"]


class ExamSubmittedEvent(_Base):
    """A finished mock-exam attempt. ``answers`` maps part keys (``Q1a``) to text."""

    type: Literal["exam_submitted"]
    course: str
    exam: str  # mock slug
    started: datetime
    duration_s: float = Field(ge=0)
    timed_out: bool = False
    answers: dict[str, str] = Field(default_factory=dict)


class ExamGradedEvent(_Base):
    """Self-marking of an attempt. A later grading of the same attempt replaces it."""

    type: Literal["exam_graded"]
    attempt_id: str  # id of the exam_submitted event
    scores: dict[str, float] = Field(default_factory=dict)  # part key -> points


EVENT_MODELS: dict[str, type[_Base]] = {
    "review": ReviewEvent,
    "lesson_done": LessonDoneEvent,
    "diagnostic": DiagnosticEvent,
    "comment": CommentEvent,
    "comment_closed": CommentClosedEvent,
    "session_start": SessionEvent,
    "session_end": SessionEvent,
    "skip": SkipEvent,
    "exam_submitted": ExamSubmittedEvent,
    "exam_graded": ExamGradedEvent,
}


class EventError(Exception):
    pass


def parse_event(data: dict) -> _Base:
    etype = data.get("type")
    model = EVENT_MODELS.get(etype)  # type: ignore[arg-type]
    if model is None:
        raise EventError(f"unknown event type {etype!r}")
    try:
        return model.model_validate(data)
    except ValidationError as e:
        raise EventError(str(e)) from e


# --- Writing ----------------------------------------------------------------


def now_iso() -> str:
    """Current local time, ISO 8601 with timezone offset."""
    return datetime.now().astimezone().isoformat()


def new_event(etype: str, device: str, **fields: Any) -> dict:
    """Build and validate a new event (does not write it)."""
    data = {"id": str(uuid.uuid4()), "ts": now_iso(), "device": device, "type": etype, **fields}
    parse_event(data)
    return data


def event_file(state_dir: Path, device: str) -> Path:
    if not DEVICE_ID_RE.match(device):
        raise EventError(f"invalid device id {device!r}")
    return state_dir / f"events-{device}.jsonl"


def append_event(state_dir: Path, device: str, event: dict) -> None:
    """Append one event to this device's own log. Never rewrites anything."""
    if event.get("device") != device:
        raise EventError(
            f"event belongs to device {event.get('device')!r}; this device is {device!r}"
        )
    parse_event(event)
    path = event_file(state_dir, device)
    state_dir.mkdir(parents=True, exist_ok=True)
    line = json.dumps(event, ensure_ascii=False, separators=(",", ":"))
    # If the file somehow lacks a trailing newline (e.g. a crash mid-write),
    # start on a fresh line so we never glue onto a partial line.
    prefix = ""
    if path.exists() and path.stat().st_size > 0:
        with path.open("rb") as f:
            f.seek(-1, 2)
            if f.read(1) != b"\n":
                prefix = "\n"
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(prefix + line + "\n")
        f.flush()


def record(state_dir: Path, device: str, etype: str, **fields: Any) -> dict:
    """Create and append an event in one go. Returns the event."""
    event = new_event(etype, device, **fields)
    append_event(state_dir, device, event)
    return event


# --- Reading and replay -----------------------------------------------------


@dataclass
class LogProblem:
    file: str
    line: int
    message: str


@dataclass
class LoadedEvents:
    events: list[_Base] = field(default_factory=list)
    problems: list[LogProblem] = field(default_factory=list)
    files: dict[str, int] = field(default_factory=dict)  # file name -> event count


def read_events(state_dir: Path) -> LoadedEvents:
    """Read every ``events-*.jsonl`` file. Bad lines are reported, never fatal."""
    out = LoadedEvents()
    if not state_dir.is_dir():
        return out
    for path in sorted(state_dir.glob("events-*.jsonl")):
        count = 0
        with path.open("r", encoding="utf-8") as f:
            for n, raw in enumerate(f, start=1):
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    data = json.loads(raw)
                    if not isinstance(data, dict):
                        raise EventError("line is not a JSON object")
                    out.events.append(parse_event(data))
                    count += 1
                except (json.JSONDecodeError, EventError) as e:
                    msg = str(e).splitlines()[0] if str(e) else type(e).__name__
                    out.problems.append(LogProblem(path.name, n, msg))
        out.files[path.name] = count
    return out


def sort_events(events: list[_Base]) -> list[_Base]:
    """Order by (ts, id). Timestamps are compared as instants, across offsets."""
    seen: set[str] = set()
    unique = []
    for e in events:
        if e.id in seen:  # the same event can't count twice
            continue
        seen.add(e.id)
        unique.append(e)
    return sorted(unique, key=lambda e: (e.ts, e.id))


@dataclass
class State:
    """Everything derived from the event history (Phase 1: the basic tallies)."""

    events: list[_Base] = field(default_factory=list)
    reviews: list[ReviewEvent] = field(default_factory=list)
    lessons_done: dict[str, LessonDoneEvent] = field(default_factory=dict)  # concept -> latest
    known: dict[str, bool] = field(default_factory=dict)  # concept -> latest diagnostic
    comments: dict[str, CommentEvent] = field(default_factory=dict)  # comment id -> event
    closed_comments: set[str] = field(default_factory=set)
    skips: list[SkipEvent] = field(default_factory=list)
    sessions: list[SessionEvent] = field(default_factory=list)
    exam_attempts: dict[str, ExamSubmittedEvent] = field(default_factory=dict)  # event id -> attempt
    exam_grades: dict[str, ExamGradedEvent] = field(default_factory=dict)  # attempt id -> latest
    last_ts_by_device: dict[str, datetime] = field(default_factory=dict)

    def comment_status(self, comment_id: str, has_answer: bool) -> str:
        """``open``, ``answered_unread`` or ``closed`` (SPEC 5)."""
        if not has_answer:
            return "open"
        if comment_id in self.closed_comments:
            return "closed"
        return "answered_unread"


def replay(events: list[_Base]) -> State:
    state = State()
    for e in sort_events(events):
        state.events.append(e)
        prev = state.last_ts_by_device.get(e.device)
        if prev is None or e.ts > prev:
            state.last_ts_by_device[e.device] = e.ts
        if isinstance(e, ReviewEvent):
            state.reviews.append(e)
        elif isinstance(e, LessonDoneEvent):
            state.lessons_done[e.concept] = e
        elif isinstance(e, DiagnosticEvent):
            state.known[e.concept] = e.known
        elif isinstance(e, CommentEvent):
            state.comments[e.id] = e
        elif isinstance(e, CommentClosedEvent):
            state.closed_comments.add(e.comment_id)
        elif isinstance(e, SkipEvent):
            state.skips.append(e)
        elif isinstance(e, SessionEvent):
            state.sessions.append(e)
        elif isinstance(e, ExamSubmittedEvent):
            state.exam_attempts[e.id] = e
        elif isinstance(e, ExamGradedEvent):
            state.exam_grades[e.attempt_id] = e
    return state


def load_state(state_dir: Path) -> tuple[State, list[LogProblem]]:
    loaded = read_events(state_dir)
    return replay(loaded.events), loaded.problems
