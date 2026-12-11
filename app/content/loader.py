"""Load all course content (graphs, glossaries, notation, sources index, lessons, items).

Nothing here raises on bad content. Problems are collected per content set as
``(where, message)`` pairs, so the app can show error cards and the validator can
report them.
"""

from __future__ import annotations

import os
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import TypeVar

import yaml

# libyaml's C parser is several times faster; fall back to the pure-Python one if missing.
YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
from pydantic import BaseModel, ValidationError

from app.content.courses import format_validation_error, load_courses
from app.content.models import (
    Concept,
    Course,
    Focus,
    GlossaryEntry,
    Graph,
    Item,
    MockExam,
    NotationEntry,
    SourceIndexEntry,
)

SHARED = "shared"
M = TypeVar("M", bound=BaseModel)


@dataclass
class ContentSet:
    """One course's content, or the cross-course ``shared/`` content."""

    key: str  # course id, or "shared"
    base: Path  # courses/<id>/ or shared/
    prefix: str  # concept id prefix ("shared" for shared)
    course: Course | None = None
    concepts: dict[str, Concept] = field(default_factory=dict)
    glossary: dict[str, GlossaryEntry] = field(default_factory=dict)
    notation: list[NotationEntry] = field(default_factory=list)
    sources_index: list[SourceIndexEntry] = field(default_factory=list)
    lesson_files: dict[str, Path] = field(default_factory=dict)  # slug -> path
    items: dict[str, list[Item]] = field(default_factory=dict)  # slug -> items
    mocks: dict[str, MockExam] = field(default_factory=dict)  # slug -> mock exam
    focus: Focus | None = None  # focus.yaml: the core (80/20) lessons
    papers_file: Path | None = None  # papers.md: the course's literature digest
    errors: list[tuple[str, str]] = field(default_factory=list)  # (where, message)

    @property
    def is_shared(self) -> bool:
        return self.key == SHARED

    def rel(self, path: Path) -> str:
        """Path relative to the repository root, for messages."""
        root = self.base.parent if self.is_shared else self.base.parent.parent
        try:
            return path.relative_to(root).as_posix()
        except ValueError:
            return path.as_posix()


@dataclass
class Library:
    root: Path
    sets: dict[str, ContentSet] = field(default_factory=dict)

    def by_prefix(self, prefix: str) -> ContentSet | None:
        for s in self.sets.values():
            if s.prefix == prefix:
                return s
        return None

    def concept(self, concept_id: str) -> tuple[ContentSet, Concept] | None:
        prefix = concept_id.split(":", 1)[0]
        s = self.by_prefix(prefix)
        if s and concept_id in s.concepts:
            return s, s.concepts[concept_id]
        return None

    def all_concepts(self) -> dict[str, Concept]:
        out: dict[str, Concept] = {}
        for s in self.sets.values():
            out.update(s.concepts)
        return out

    def lookup_term(self, set_key: str, term_id: str) -> GlossaryEntry | None:
        """Course glossary first, then shared."""
        s = self.sets.get(set_key)
        if s and term_id in s.glossary:
            return s.glossary[term_id]
        shared = self.sets.get(SHARED)
        if shared and term_id in shared.glossary:
            return shared.glossary[term_id]
        return None

    def ancestors(self, concept_id: str) -> set[str]:
        """All transitive prerequisites (cycle-safe; unknown ids are skipped)."""
        allc = self.all_concepts()
        seen: set[str] = set()
        stack = list(allc[concept_id].prereqs) if concept_id in allc else []
        while stack:
            c = stack.pop()
            if c in seen:
                continue
            seen.add(c)
            if c in allc:
                stack.extend(allc[c].prereqs)
        return seen

    def lesson_path(self, concept_id: str) -> Path | None:
        found = self.concept(concept_id)
        if not found:
            return None
        s, c = found
        return s.lesson_files.get(c.slug)


def _read_yaml(path: Path, cs: ContentSet) -> object | None:
    try:
        with path.open("r", encoding="utf-8") as f:
            return yaml.load(f, Loader=YAML_LOADER)
    except yaml.YAMLError as e:
        cs.errors.append((cs.rel(path), f"YAML syntax error: {e}"))
    except OSError as e:
        cs.errors.append((cs.rel(path), f"cannot read file: {e}"))
    return None


def _load_list(path: Path, model: type[M], cs: ContentSet) -> list[M]:
    """A YAML file holding a list of records; bad records are reported and skipped."""
    if not path.exists():
        return []
    data = _read_yaml(path, cs)
    if data is None:
        return []
    if not isinstance(data, list):
        cs.errors.append((cs.rel(path), "expected a list of entries (each starting with '- ')"))
        return []
    out: list[M] = []
    for i, raw in enumerate(data, start=1):
        try:
            out.append(model.model_validate(raw))
        except ValidationError as e:
            label = (raw.get("id") or raw.get("file") or raw.get("symbol")) if isinstance(raw, dict) else None
            cs.errors.append(
                (cs.rel(path), f"entry {i}{f' ({label})' if label else ''}: {format_validation_error(e)}")
            )
    return out


def load_set(base: Path, key: str, prefix: str, course: Course | None = None) -> ContentSet:
    cs = ContentSet(key=key, base=base, prefix=prefix, course=course)

    graph_path = base / "graph.yaml"
    if graph_path.exists():
        data = _read_yaml(graph_path, cs)
        if isinstance(data, dict):
            raw_concepts = data.get("concepts") or []
            other = set(data) - {"concepts"}
            if other:
                cs.errors.append((cs.rel(graph_path), f"unknown top-level keys: {sorted(other)}"))
            if not isinstance(raw_concepts, list):
                cs.errors.append((cs.rel(graph_path), "'concepts' must be a list"))
                raw_concepts = []
            for i, raw in enumerate(raw_concepts, start=1):
                try:
                    c = Graph.model_validate({"concepts": [raw]}).concepts[0]
                except ValidationError as e:
                    label = raw.get("id") if isinstance(raw, dict) else None
                    cs.errors.append((cs.rel(graph_path), f"concept {i}{f' ({label})' if label else ''}: {format_validation_error(e)}"))
                    continue
                if c.id in cs.concepts:
                    cs.errors.append((cs.rel(graph_path), f"duplicate concept id '{c.id}'"))
                    continue
                cs.concepts[c.id] = c
        elif data is not None:
            cs.errors.append((cs.rel(graph_path), "expected a mapping with a 'concepts:' list"))

    for g in _load_list(base / "glossary.yaml", GlossaryEntry, cs):
        if g.id in cs.glossary:
            cs.errors.append((cs.rel(base / "glossary.yaml"), f"duplicate term id '{g.id}'"))
            continue
        cs.glossary[g.id] = g

    cs.notation = _load_list(base / "notation.yaml", NotationEntry, cs)
    cs.sources_index = _load_list(base / "sources_index.yaml", SourceIndexEntry, cs)

    lessons_dir = base / "lessons"
    if lessons_dir.is_dir():
        for p in sorted(lessons_dir.glob("*.md")):
            cs.lesson_files[p.stem] = p

    items_dir = base / "items"
    if items_dir.is_dir():
        for p in sorted(items_dir.glob("*.yaml")):
            cs.items[p.stem] = _load_list(p, Item, cs)

    mocks_dir = base / "mocks"
    if mocks_dir.is_dir():
        for p in sorted(mocks_dir.glob("*.yaml")):
            data = _read_yaml(p, cs)
            if data is None:
                continue
            try:
                cs.mocks[p.stem] = MockExam.model_validate(data)
            except ValidationError as e:
                cs.errors.append((cs.rel(p), format_validation_error(e)))

    if (base / "papers.md").is_file():
        cs.papers_file = base / "papers.md"

    focus_path = base / "focus.yaml"
    if focus_path.exists():
        data = _read_yaml(focus_path, cs)
        if data is not None:
            try:
                cs.focus = Focus.model_validate(data)
            except ValidationError as e:
                cs.errors.append((cs.rel(focus_path), format_validation_error(e)))

    return cs


_cache: dict[Path, tuple[tuple, Library]] = {}
_cache_lock = threading.Lock()


def _fingerprint(root: Path) -> tuple:
    """(path, modified time, size) of every file under courses/ and shared/: any edit,
    new file or deleted file changes it."""
    out = []
    stack = [str(root / "courses"), str(root / SHARED)]
    while stack:
        try:
            it = os.scandir(stack.pop())
        except OSError:
            continue
        with it:
            for e in it:
                if e.is_dir(follow_symlinks=False):
                    stack.append(e.path)
                else:
                    try:
                        st = e.stat()
                    except OSError:
                        continue
                    out.append((e.path, st.st_mtime_ns, st.st_size))
    out.sort()
    return tuple(out)


def load_library(root: Path, cache: bool = True) -> Library:
    """The content library. Parsing every YAML file takes a while, so the result is kept and
    reused until a file under courses/ or shared/ changes. Callers must not modify it."""
    if not cache:
        return _load_library(root)
    key = Path(root).resolve()
    fp = _fingerprint(key)
    with _cache_lock:
        hit = _cache.get(key)
        if hit and hit[0] == fp:
            return hit[1]
    lib = _load_library(root)
    with _cache_lock:
        _cache[key] = (fp, lib)
    return lib


def _load_library(root: Path) -> Library:
    lib = Library(root=root)
    lib.sets[SHARED] = load_set(root / SHARED, SHARED, SHARED)
    for entry in load_courses(root):
        if entry.course:
            lib.sets[entry.folder] = load_set(entry.path, entry.folder, entry.course.prefix, entry.course)
    return lib


def resolve_source_file(lib: Library, cs: ContentSet, file: str) -> tuple[str, str, Path]:
    """Map a cited file to (course id, path inside sources/, absolute path).

    Course content cites ``slides/L01.pdf``; shared content cites
    ``investments/slides/L01.pdf``.
    """
    if cs.is_shared:
        course_id, _, rest = file.partition("/")
    else:
        course_id, rest = cs.key, file
    return course_id, rest, lib.root / "courses" / course_id / "sources" / rest
