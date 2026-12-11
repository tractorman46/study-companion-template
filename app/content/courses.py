"""Course folders: load, create, edit, archive, delete, and upload sources.

Loading never raises on bad content: a broken ``course.yaml`` becomes a
``CourseEntry`` with an ``error`` message so the UI can show an error card.
"""

from __future__ import annotations

import os
import re
import shutil
import stat
from dataclasses import dataclass
from pathlib import Path

import yaml
from pydantic import ValidationError

from app.content.models import Course

SOURCE_SUBFOLDERS = ("slides", "readings", "exams", "notes", "admin")
UPLOAD_SUFFIXES = (".pdf",)


class CourseError(Exception):
    """A user-facing error (shown as a message, never a crash)."""


@dataclass
class CourseEntry:
    folder: str
    path: Path
    course: Course | None = None
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.course is not None


def courses_dir(root: Path) -> Path:
    return root / "courses"


def format_validation_error(e: ValidationError) -> str:
    parts = []
    for err in e.errors():
        loc = ".".join(str(x) for x in err["loc"]) or "(file)"
        parts.append(f"{loc}: {err['msg']}")
    return "; ".join(parts)


def load_course_file(path: Path) -> Course:
    """Parse one course.yaml. Raises CourseError with a readable message."""
    try:
        with path.open("r", encoding="utf-8") as f:
            data = yaml.load(f, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    except yaml.YAMLError as e:
        raise CourseError(f"YAML syntax error: {e}") from e
    except OSError as e:
        raise CourseError(f"cannot read file: {e}") from e
    if not isinstance(data, dict):
        raise CourseError("file is empty or not a mapping of fields")
    try:
        return Course.model_validate(data)
    except ValidationError as e:
        raise CourseError(format_validation_error(e)) from e


def load_courses(root: Path) -> list[CourseEntry]:
    base = courses_dir(root)
    entries: list[CourseEntry] = []
    if not base.is_dir():
        return entries
    for folder in sorted(p for p in base.iterdir() if p.is_dir()):
        yml = folder / "course.yaml"
        entry = CourseEntry(folder=folder.name, path=folder)
        if not yml.exists():
            entry.error = "course.yaml is missing"
        else:
            try:
                course = load_course_file(yml)
                if course.id != folder.name:
                    entry.error = (
                        f"id '{course.id}' does not match folder name '{folder.name}'"
                    )
                else:
                    entry.course = course
            except CourseError as e:
                entry.error = str(e)
        entries.append(entry)
    return entries


def get_course(root: Path, course_id: str) -> CourseEntry:
    for entry in load_courses(root):
        if entry.folder == course_id:
            return entry
    raise CourseError(f"no course '{course_id}'")


def _course_to_yaml(course: Course, raw: dict | None = None) -> str:
    data = course.model_dump(mode="python")
    if raw:
        # Keep any key order the file already had.
        ordered = {k: data[k] for k in raw if k in data}
        ordered.update({k: v for k, v in data.items() if k not in ordered})
        data = ordered
    # Drop optional reading scopes that are unset, to keep files tidy.
    for r in data.get("readings", []):
        for key in ("scope", "file"):
            if r.get(key) is None:
                r.pop(key, None)
    if not data.get("lectures"):
        data.pop("lectures", None)
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000)


def _write_text(path: Path, text: str) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)


def create_course(root: Path, course: Course) -> Path:
    base = courses_dir(root)
    folder = base / course.id
    if folder.exists():
        raise CourseError(f"a folder named '{course.id}' already exists")
    for entry in load_courses(root):
        if entry.course and entry.course.prefix == course.prefix:
            raise CourseError(
                f"prefix '{course.prefix}' is already used by course '{entry.folder}'"
            )
    folder.mkdir(parents=True)
    for sub in SOURCE_SUBFOLDERS:
        d = folder / "sources" / sub
        d.mkdir(parents=True)
        (d / ".gitkeep").touch()
    _write_text(folder / "course.yaml", _course_to_yaml(course))
    return folder


def save_course(root: Path, course: Course) -> None:
    """Overwrite an existing course.yaml (the folder must already exist)."""
    folder = courses_dir(root) / course.id
    yml = folder / "course.yaml"
    if not folder.is_dir():
        raise CourseError(f"no course folder '{course.id}'")
    raw = None
    if yml.exists():
        try:
            with yml.open("r", encoding="utf-8") as f:
                raw = yaml.load(f, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        except yaml.YAMLError:
            raw = None
    _write_text(yml, _course_to_yaml(course, raw if isinstance(raw, dict) else None))


def set_status(root: Path, course_id: str, status: str) -> Course:
    entry = get_course(root, course_id)
    if not entry.course:
        raise CourseError(f"course '{course_id}' has errors: {entry.error}")
    course = entry.course.model_copy(update={"status": status})
    course = Course.model_validate(course.model_dump())
    save_course(root, course)
    return course


def _force_remove_readonly(func, path, exc):  # noqa: ANN001
    # Windows: files marked read-only (e.g. by git) block deletion.
    os.chmod(path, stat.S_IWRITE)
    func(path)


def delete_course(root: Path, course_id: str, confirmation: str) -> None:
    """Delete a course folder. ``confirmation`` must equal the course id."""
    if confirmation.strip() != course_id:
        raise CourseError(f"type '{course_id}' exactly to confirm deletion")
    base = courses_dir(root).resolve()
    folder = (base / course_id).resolve()
    if folder.parent != base or not folder.is_dir():
        raise CourseError(f"no course folder '{course_id}'")
    shutil.rmtree(folder, onexc=_force_remove_readonly)


_UNSAFE_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def safe_filename(name: str) -> str:
    # Browsers may send a full path ("C:\\fakepath\\x.pdf"); keep the last part.
    name = re.split(r"[\\/]", name)[-1]
    name = _UNSAFE_CHARS.sub("_", name).strip().strip(".")
    if not name:
        raise CourseError("empty file name")
    return name


def save_upload(root: Path, course_id: str, subfolder: str, filename: str, data: bytes) -> Path:
    """Save an uploaded PDF into courses/<id>/sources/<subfolder>/. Never overwrites."""
    if subfolder not in SOURCE_SUBFOLDERS:
        raise CourseError(f"unknown folder '{subfolder}'; use one of {', '.join(SOURCE_SUBFOLDERS)}")
    entry = get_course(root, course_id)
    name = safe_filename(filename)
    if Path(name).suffix.lower() not in UPLOAD_SUFFIXES:
        raise CourseError(f"'{name}' is not a PDF")
    if not data.startswith(b"%PDF"):
        raise CourseError(f"'{name}' does not look like a PDF file")
    target_dir = entry.path / "sources" / subfolder
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / name
    stem, suffix = Path(name).stem, Path(name).suffix
    n = 2
    while target.exists():
        target = target_dir / f"{stem} ({n}){suffix}"
        n += 1
    with target.open("wb") as f:
        f.write(data)
    return target


def list_sources(course_path: Path) -> dict[str, list[str]]:
    """File names per source subfolder (hidden files excluded)."""
    out: dict[str, list[str]] = {}
    for sub in SOURCE_SUBFOLDERS:
        d = course_path / "sources" / sub
        out[sub] = (
            sorted(p.name for p in d.iterdir() if p.is_file() and not p.name.startswith("."))
            if d.is_dir()
            else []
        )
    return out


def resolve_source(root: Path, course_id: str, rel: str) -> Path:
    """Path of a source file, refusing anything outside the course's sources folder."""
    base = (courses_dir(root) / course_id / "sources").resolve()
    target = (base / rel).resolve()
    if not target.is_relative_to(base) or not target.is_file():
        raise CourseError("file not found")
    return target
