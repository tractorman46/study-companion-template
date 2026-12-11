"""Pydantic models for course content (SPEC 4)."""

from __future__ import annotations

import datetime as dt
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

SLUG_PATTERN = r"^[a-z0-9][a-z0-9-]{0,39}$"
PREFIX_PATTERN = r"^[a-z][a-z0-9]{0,9}$"
RESERVED_PREFIXES = {"shared"}
ITEM_TYPES = ("recall", "explain", "perturb", "calc", "paper", "novel_paper", "exam_q")


class Exam(BaseModel):
    model_config = ConfigDict(extra="forbid")

    date: dt.date | None = None
    format: str | None = None
    closed_book: bool | None = None
    formula_sheet: bool | None = None
    resit_date: dt.date | None = None


class Signal(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=1)
    source: str = Field(min_length=1)
    text: str = Field(min_length=1)
    weight: Literal["high", "medium", "low"]


class Reading(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ref: str = Field(min_length=1)
    scope: str | None = None
    status: Literal["required", "recommended", "background"]
    lecture: int | None = None
    # Path under sources/ once the user has uploaded it (set by /ingest). None = not available yet.
    file: str | None = None


class DifficultyEstimate(BaseModel):
    """Claude's assessment of how demanding a course is (written by /assess-difficulty, after
    the user has seen it). The user's own rating in settings.yaml takes precedence."""

    model_config = ConfigDict(extra="forbid")

    level: int = Field(ge=1, le=5)
    reason: str = Field(min_length=1)
    assessed: dt.date | None = None


class Lecture(BaseModel):
    """One entry of the course schedule, known before its slides are uploaded."""

    model_config = ConfigDict(extra="forbid")

    n: int = Field(ge=1)
    date: dt.date | None = None
    title: str | None = None


class Course(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=SLUG_PATTERN)
    prefix: str = Field(pattern=PREFIX_PATTERN)
    code: str | None = None
    title: str = Field(min_length=1)
    lecturer: str | None = None
    status: Literal["active", "archived", "done"] = "active"
    exam: Exam = Field(default_factory=Exam)
    recordings: Literal["yes", "no", "unknown"] = "unknown"
    task_mix: dict[str, float] = Field(default_factory=dict)
    spine: str | None = None
    signals: list[Signal] = Field(default_factory=list)
    readings: list[Reading] = Field(default_factory=list)
    lectures: list[Lecture] = Field(default_factory=list)  # the full schedule, incl. future lectures
    difficulty_estimate: DifficultyEstimate | None = None

    @field_validator("recordings", mode="before")
    @classmethod
    def _yaml_bools(cls, v: object) -> object:
        # Unquoted `yes` / `no` in YAML becomes a boolean; accept it.
        if v is True:
            return "yes"
        if v is False:
            return "no"
        if v is None:
            return "unknown"
        return v

    @field_validator("code", "lecturer", "spine", mode="before")
    @classmethod
    def _stringify(cls, v: object) -> object:
        # e.g. a numeric course code
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return str(v)
        return v

    @field_validator("prefix")
    @classmethod
    def _not_reserved(cls, v: str) -> str:
        if v in RESERVED_PREFIXES:
            raise ValueError(f"prefix '{v}' is reserved for cross-course concepts")
        return v

    @field_validator("task_mix")
    @classmethod
    def _check_task_mix(cls, v: dict[str, float]) -> dict[str, float]:
        unknown = set(v) - set(ITEM_TYPES)
        if unknown:
            raise ValueError(f"unknown item types in task_mix: {sorted(unknown)}")
        if any(x < 0 for x in v.values()):
            raise ValueError("task_mix weights cannot be negative")
        return v

    @model_validator(mode="after")
    def _unique_signal_ids(self) -> "Course":
        seen: set[str] = set()
        for s in self.signals:
            if s.id in seen:
                raise ValueError(f"duplicate signal id '{s.id}'")
            seen.add(s.id)
        return self

    def days_to_exam(self, today: dt.date) -> int | None:
        if self.exam.date is None:
            return None
        return (self.exam.date - today).days


# --- Concept graph (SPEC 4.2) --------------------------------------------------

CONCEPT_ID_PATTERN = r"^[a-z][a-z0-9]*:[a-z0-9][a-z0-9-]*$"
TERM_ID_PATTERN = r"^[a-z0-9][a-z0-9-]*$"
ItemType = Literal["recall", "explain", "perturb", "calc", "paper", "novel_paper", "exam_q"]


def parse_pages(spec: object) -> list[int]:
    """``"15-17, 20"`` -> ``[15, 16, 17, 20]``. Raises ValueError on nonsense."""
    if isinstance(spec, bool):
        raise ValueError("page must be a number")
    if isinstance(spec, int):
        pages = [spec]
    elif isinstance(spec, list):
        pages = [p for x in spec for p in parse_pages(x)]
    else:
        pages = []
        for part in str(spec).replace(" ", "").split(","):
            if not part:
                continue
            if "-" in part:
                a, b = part.split("-", 1)
                lo, hi = int(a), int(b)
                if lo > hi:
                    raise ValueError(f"page range {part!r} runs backwards")
                pages.extend(range(lo, hi + 1))
            else:
                pages.append(int(part))
    if any(p < 1 for p in pages):
        raise ValueError("page numbers start at 1")
    return pages


class SourceRef(BaseModel):
    """A file relative to the course's ``sources/`` folder, plus 1-based pages.

    In ``shared/`` content the path starts with the course id:
    ``investments/slides/L01.pdf``.
    """

    model_config = ConfigDict(extra="forbid")

    file: str = Field(min_length=1)
    pages: list[int] = Field(default_factory=list)

    @field_validator("pages", mode="before")
    @classmethod
    def _pages(cls, v: object) -> object:
        return parse_pages(v) if v is not None else []


class Concept(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=CONCEPT_ID_PATTERN)
    title: str = Field(min_length=1)
    kind: Literal["definition", "mechanism", "model", "method", "paper", "calculation"]
    prereqs: list[str] = Field(default_factory=list)
    exam_weight: int = Field(2, ge=1, le=3)
    weight_reason: str | None = None
    signals: list[str] = Field(default_factory=list)
    lecture: int | None = None
    sources: list[SourceRef] = Field(default_factory=list)
    est_minutes: int = Field(15, ge=1, le=120)
    task_types: list[ItemType] = Field(default_factory=list)
    diagnostic: bool = False  # candidate for the "do you already know this?" quiz

    @property
    def prefix(self) -> str:
        return self.id.split(":", 1)[0]

    @property
    def slug(self) -> str:
        return self.id.split(":", 1)[1]


class Graph(BaseModel):
    model_config = ConfigDict(extra="forbid")

    concepts: list[Concept] = Field(default_factory=list)


# --- Glossary (SPEC 4.3) -------------------------------------------------------


class GlossaryEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=TERM_ID_PATTERN)
    term: str = Field(min_length=1)
    short: str = Field(min_length=1)
    introduced_in: str = Field(pattern=CONCEPT_ID_PATTERN)


# --- Notation and sources index (SPEC 4.6, 4.7) ----------------------------------


class Alias(BaseModel):
    model_config = ConfigDict(extra="forbid")

    symbol: str = Field(min_length=1)
    source: str = Field(min_length=1)  # e.g. "Cochrane (2005) ch.1"


class FirstSeen(BaseModel):
    model_config = ConfigDict(extra="forbid")

    file: str = Field(min_length=1)
    page: int = Field(ge=1)


class NotationEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    symbol: str = Field(min_length=1)  # LaTeX, without dollar signs
    meaning: str = Field(min_length=1)
    first: FirstSeen | None = None
    aliases: list[Alias] = Field(default_factory=list)
    note: str | None = None


class ExamQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=1)  # e.g. "Q1" or "Q2b"
    pages: list[int] = Field(default_factory=list)
    topic: str | None = None
    solution_pages: list[int] = Field(default_factory=list)

    @field_validator("pages", "solution_pages", mode="before")
    @classmethod
    def _pages(cls, v: object) -> object:
        return parse_pages(v) if v is not None else []


class SourceIndexEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    file: str = Field(min_length=1)  # relative to sources/, e.g. "slides/L01.pdf"
    type: Literal["slides", "reading", "exam", "notes", "admin"]
    title: str | None = None
    lecture: int | None = None
    sha256: str | None = None  # of the file when it was indexed
    page_count: int | None = Field(None, ge=0)
    pages: dict[str, str] = Field(default_factory=dict)  # "3" or "3-5" -> topic
    questions: list[ExamQuestion] = Field(default_factory=list)
    solutions_included: bool | None = None
    notes: str | None = None

    @field_validator("pages", mode="before")
    @classmethod
    def _page_keys(cls, v: object) -> object:
        if isinstance(v, dict):
            out = {}
            for k, topic in v.items():
                parse_pages(str(k))  # raises on bad keys
                out[str(k)] = topic
            return out
        return v


# --- Lessons (SPEC 4.4) ----------------------------------------------------------

BLOCK_TYPES = (
    "pretest", "intuition", "visual", "formal", "worked",
    "breaks", "connections", "check", "exam", "summary", "sources",
)
INNER_BLOCK_TYPES = ("answer", "why", "note")
# Blocks that must cite sources (src="...") or be marked source=general.
CITED_BLOCK_TYPES = ("intuition", "visual", "formal", "worked", "breaks")


class LessonMeta(BaseModel):
    model_config = ConfigDict(extra="forbid")

    concept: str = Field(pattern=CONCEPT_ID_PATTERN)
    title: str = Field(min_length=1)
    est_minutes: int | None = Field(None, ge=1, le=120)
    # Assigned readings (exact `ref` strings from course.yaml) that were not available when
    # this lesson was written. /refresh revises the lesson once they are uploaded.
    pending_sources: list[str] = Field(default_factory=list)
    revised: dt.date | None = None
    revision_note: str | None = None


# --- Items (SPEC 4.5) ----------------------------------------------------------

RUBRIC_TYPES = ("explain", "perturb", "paper", "novel_paper")


class Item(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z][a-z0-9]*:[a-z0-9][a-z0-9-]*/[A-Za-z0-9_-]+$")
    type: ItemType
    prompt: str = Field(min_length=1)
    answer: str = Field(min_length=1)
    rubric: list[str] = Field(default_factory=list)
    sources: list[SourceRef] = Field(default_factory=list)
    difficulty: int = Field(2, ge=1, le=3)
    stage: Literal["worked", "faded", "solo"] | None = None
    generator: str | None = None  # e.g. figures/src/gen_m2.py
    minutes: int | None = Field(None, ge=1)
    origin: str | None = None
    fictional: bool | None = None  # novel_paper: must be true

    @property
    def concept(self) -> str:
        return self.id.split("/", 1)[0]

    @model_validator(mode="after")
    def _type_rules(self) -> "Item":
        if self.type in RUBRIC_TYPES and not self.rubric:
            raise ValueError(f"{self.type} items need a rubric")
        if self.type == "calc" and self.stage is None:
            raise ValueError("calc items need a stage (worked, faded or solo)")
        if self.type == "exam_q" and not self.origin:
            raise ValueError("exam_q items need an origin")
        if self.type == "novel_paper" and self.fictional is not True:
            raise ValueError("novel_paper items must set fictional: true")
        return self


# --- Comment answers -------------------------------------------------------------


class CommentAnswerMeta(BaseModel):
    model_config = ConfigDict(extra="forbid")

    comment_id: str = Field(min_length=1)
    lesson: str = Field(pattern=CONCEPT_ID_PATTERN)
    block: str = Field(min_length=1)
    answered_at: dt.datetime | dt.date | str
    action: Literal["answered", "lesson_improved", "prerequisite_added"]


# --- Mock exams (Exam Centre) ------------------------------------------------------


class MockPart(BaseModel):
    """One answerable part of a mock exam question, with its model answer."""

    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[A-Za-z0-9]+$")  # "a", "1"; unique within the question
    points: float = Field(gt=0)
    prompt: str = Field(min_length=1)
    answer: str = Field(min_length=1)  # model answer, shown after submitting
    rubric: list[str] = Field(default_factory=list)  # marking points
    sources: list[SourceRef] = Field(default_factory=list)


class MockQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[A-Za-z0-9]+$")  # "Q1"
    title: str = Field(min_length=1)
    intro: str | None = None  # shared stem (scenario, table) shown above the parts
    parts: list[MockPart] = Field(min_length=1)

    @property
    def points(self) -> float:
        return sum(p.points for p in self.parts)


class MockExam(BaseModel):
    """``courses/<id>/mocks/<slug>.yaml``: a timed mock exam."""

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1)
    minutes: int = Field(ge=1, le=600)
    created: dt.date | None = None
    instructions: str | None = None
    based_on: list[str] = Field(default_factory=list)  # what the mock was modelled on
    coverage_note: str | None = None  # what the mock does not cover, and why
    formula_sheet: str | None = None
    fictional: bool = False  # scenarios and numbers are made up for practice
    questions: list[MockQuestion] = Field(min_length=1)

    @property
    def points(self) -> float:
        return sum(q.points for q in self.questions)

    def part_keys(self) -> list[str]:
        """Stable answer keys, e.g. ``Q1a``."""
        return [f"{q.id}{p.id}" for q in self.questions for p in q.parts]

    @model_validator(mode="after")
    def _unique_ids(self) -> "MockExam":
        keys = self.part_keys()
        dup = sorted({k for k in keys if keys.count(k) > 1})
        if dup:
            raise ValueError(f"duplicate question/part ids: {dup}")
        return self


# --- Focus (80/20) -----------------------------------------------------------------


class FocusEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=CONCEPT_ID_PATTERN)
    reason: str = Field(min_length=1)  # the exam evidence: which past-paper questions, how many points


class Focus(BaseModel):
    """``courses/<id>/focus.yaml``: the few lessons expected to earn most of the exam points."""

    model_config = ConfigDict(extra="forbid")

    assessed: dt.date
    basis: str = Field(min_length=1)  # how the selection was made, and from which exams
    core: list[FocusEntry] = Field(min_length=1)
