"""The Jinja2 environment and template helpers, shared by routes and view code."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

from fastapi.templating import Jinja2Templates

from app.content.courses import SOURCE_SUBFOLDERS
from app.content.models import Course

APP_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=APP_DIR / "templates")


def fmt_dt(value: dt.datetime | None) -> str:
    if value is None:
        return "never"
    local = value.astimezone()
    return f"{local:%a} {local.day} {local:%b %Y, %H:%M}"


def fmt_date(value: dt.date | None) -> str:
    if value is None:
        return "not set"
    return f"{value:%a} {value.day} {value:%b %Y}"


def fmt_due(value: dt.datetime | None, now: dt.datetime | None = None) -> str:
    """'now', 'in 3 h', 'tomorrow', 'in 5 days', '2 days ago'."""
    if value is None:
        return ""
    now = now or dt.datetime.now(dt.timezone.utc)
    secs = (value - now).total_seconds()
    if abs(secs) < 3600:
        return "now"
    if secs < 0:
        days = int(-secs // 86400)
        return f"{days} day{'s' if days != 1 else ''} overdue" if days else "overdue"
    if secs < 86400:
        return f"in {int(secs // 3600)} h"
    days = round(secs / 86400)
    return "tomorrow" if days == 1 else f"in {days} days"


def countdown(course: Course, today: dt.date | None = None) -> str:
    days = course.days_to_exam(today or dt.date.today())
    if days is None:
        return "Exam date not set"
    if days > 1:
        return f"{days} days"
    if days == 1:
        return "Tomorrow"
    if days == 0:
        return "Today"
    return "Exam passed"


templates.env.filters["dt"] = fmt_dt
templates.env.filters["date"] = fmt_date
templates.env.filters["due"] = fmt_due
templates.env.globals["countdown"] = countdown
templates.env.globals["SOURCE_SUBFOLDERS"] = SOURCE_SUBFOLDERS
