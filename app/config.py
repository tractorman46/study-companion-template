"""Settings loading.

Two files live in the repository root:

- ``settings.yaml``: synced between devices (availability, session length, ...).
- ``settings.local.yaml``: gitignored, one per device (device id, last sync time).
"""

from __future__ import annotations

import os
import re
from datetime import datetime
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator

WEEKDAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
# Course difficulty, 1 (easy) to 5 (very hard), scales a course's time estimates (SPEC 6.4).
DIFFICULTY_FACTORS = {1: 0.7, 2: 0.85, 3: 1.0, 4: 1.25, 5: 1.5}
DIFFICULTY_LABELS = {1: "easy", 2: "fairly easy", 3: "average", 4: "hard", 5: "very hard"}
DEVICE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,39}$")


def find_root() -> Path:
    """The repository root: ``STUDY_ROOT`` if set, else the folder above ``app/``."""
    env = os.environ.get("STUDY_ROOT")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")

    availability_minutes: dict[str, int] = Field(
        default_factory=lambda: {d: 120 for d in WEEKDAYS}
    )
    default_session_minutes: int = Field(50, ge=5, le=240)
    lenience_days: int = Field(2, ge=0, le=14)
    final_mode_days: int = Field(4, ge=0, le=30)
    desired_retention: float = Field(0.90, gt=0.5, lt=1.0)
    final_mode_retention: float = Field(0.95, gt=0.5, lt=1.0)
    # How hard the user finds each course (course id -> 1..5). Missing: Claude's estimate, else 3.
    course_difficulty: dict[str, int] = Field(default_factory=dict)
    # Progress page: the last N days before each exam go to practice exams and problems.
    exam_prep_days: int = Field(3, ge=0, le=21)
    # Hours of practice exams + problems per course (course id -> hours). Missing: computed
    # from the practice papers on file (app/dashboard.py).
    exam_prep_hours: dict[str, float] = Field(default_factory=dict)

    @field_validator("course_difficulty")
    @classmethod
    def _check_difficulty(cls, v: dict[str, int]) -> dict[str, int]:
        bad = {k: x for k, x in v.items() if x not in DIFFICULTY_FACTORS}
        if bad:
            raise ValueError(f"course difficulty must be 1 to 5, got {bad}")
        return v

    @field_validator("exam_prep_hours")
    @classmethod
    def _check_prep(cls, v: dict[str, float]) -> dict[str, float]:
        if any(not 0 <= x <= 200 for x in v.values()):
            raise ValueError("exam preparation hours must be between 0 and 200")
        return v

    @field_validator("availability_minutes")
    @classmethod
    def _check_weekdays(cls, v: dict[str, int]) -> dict[str, int]:
        unknown = set(v) - set(WEEKDAYS)
        if unknown:
            raise ValueError(f"unknown weekday keys: {sorted(unknown)}; use {list(WEEKDAYS)}")
        missing = set(WEEKDAYS) - set(v)
        if missing:
            raise ValueError(f"missing weekday keys: {sorted(missing)}")
        if any(m < 0 for m in v.values()):
            raise ValueError("availability minutes cannot be negative")
        return v


class LocalSettings(BaseModel):
    model_config = ConfigDict(extra="ignore")

    device_id: str | None = None
    last_sync: datetime | None = None

    @field_validator("device_id")
    @classmethod
    def _check_device(cls, v: str | None) -> str | None:
        if v is not None and not DEVICE_ID_RE.match(v):
            raise ValueError(
                "device_id must be lowercase letters, digits and dashes (max 40 characters)"
            )
        return v


def _read_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data or {}


def load_settings(root: Path) -> Settings:
    path = root / "settings.yaml"
    if not path.exists():
        return Settings()
    return Settings.model_validate(_read_yaml(path))


def save_settings(root: Path, settings: Settings) -> None:
    path = root / "settings.yaml"
    data = settings.model_dump(mode="json")
    tmp = path.with_suffix(".yaml.tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# Synced between devices. Edit here or on the Settings page.\n")
        yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)
    os.replace(tmp, path)


def load_local(root: Path) -> LocalSettings:
    path = root / "settings.local.yaml"
    if not path.exists():
        return LocalSettings()
    try:
        return LocalSettings.model_validate(_read_yaml(path))
    except Exception:
        # A broken local file must not stop the app; the user is asked again.
        return LocalSettings()


def save_local(root: Path, local: LocalSettings) -> None:
    path = root / "settings.local.yaml"
    data = local.model_dump(mode="json", exclude_none=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# This device only. Gitignored: never commit this file.\n")
        yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)


def slugify_device(name: str) -> str:
    """Turn a free-text device name ("Danyl's Laptop") into an id ("danyl-s-laptop")."""
    slug = re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")
    return slug[:40].strip("-")
