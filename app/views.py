"""View models for the content pages: lesson page, course content page, status panel."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from app.content.loader import SHARED, ContentSet, Library, resolve_source_file
from app.content.models import Concept, SourceRef
from app.content.validate import Finding, Report
from app.extract import extraction_state, find_pdfs
from app.render import RenderContext, RenderedLesson, render_lesson, source_href, source_links_html


def lesson_url(lib: Library, concept_id: str) -> str | None:
    found = lib.concept(concept_id)
    if not found:
        return None
    cs, c = found
    return f"/lessons/{cs.key}/{c.slug}" if c.slug in cs.lesson_files else None


def source_title(lib: Library, course_id: str, rel: str) -> str:
    cs = lib.sets.get(course_id)
    if cs:
        for entry in cs.sources_index:
            if entry.file == rel and entry.title:
                return entry.title
    return PurePosixPath(rel).stem


def make_context(lib: Library, cs: ContentSet) -> RenderContext:
    def src_url(ref: SourceRef, page: int | None) -> str:
        course_id, rel, _ = resolve_source_file(lib, cs, ref.file)
        return source_href(course_id, rel, page)

    def src_label(ref: SourceRef) -> str:
        course_id, rel, _ = resolve_source_file(lib, cs, ref.file)
        return source_title(lib, course_id, rel)

    return RenderContext(
        set_key=cs.key,
        lookup_term=lib.lookup_term,
        lesson_url=lambda cid: lesson_url(lib, cid),
        source_url=src_url,
        source_label=src_label,
        figure_url=lambda src: f"/content/{cs.key}/{src}",
    )


def inline_md(text: str, ctx: RenderContext) -> str:
    from app.render import render_inline

    return render_inline(text, ctx)


def item_sources_html(lib: Library, ref) -> str:  # ref: app.items.ItemRef
    if not ref.item.sources:
        return ""
    return source_links_html(ref.item.sources, make_context(lib, ref.cs))


@dataclass
class PrereqLink:
    id: str
    title: str
    url: str | None
    exists: bool


@dataclass
class LessonView:
    cs: ContentSet
    concept: Concept | None
    slug: str
    rendered: RenderedLesson | None
    error: str | None
    prereqs: list[PrereqLink] = field(default_factory=list)
    concept_sources_html: str = ""
    all_sources_html: str = ""


def build_lesson_view(lib: Library, cs: ContentSet, slug: str,
                      block_button=None, after_block=None) -> LessonView:
    concept = cs.concepts.get(f"{cs.prefix}:{slug}")
    view = LessonView(cs=cs, concept=concept, slug=slug, rendered=None, error=None)
    path = cs.lesson_files.get(slug)
    if concept:
        allc = lib.all_concepts()
        for p in concept.prereqs:
            c = allc.get(p)
            view.prereqs.append(PrereqLink(p, c.title if c else p, lesson_url(lib, p), c is not None))
    if path is None:
        view.error = "This concept has no lesson yet."
        return view
    ctx = make_context(lib, cs)
    ctx.block_button, ctx.after_block = block_button, after_block
    try:
        view.rendered = render_lesson(path.read_text(encoding="utf-8"), ctx)
    except Exception as e:  # never crash on bad content
        view.error = f"Could not render {cs.rel(path)}: {type(e).__name__}: {e}"
        return view
    merged: dict[str, set[int]] = {}
    refs = list(view.rendered.sources) + (list(concept.sources) if concept else [])
    for ref in refs:
        merged.setdefault(ref.file, set()).update(ref.pages)
    if merged:
        view.all_sources_html = "<br>".join(
            source_links_html([SourceRef(file=f, pages=sorted(p))], ctx) for f, p in merged.items()
        )
    return view


@dataclass
class ConceptRow:
    concept: Concept
    lesson_url: str | None
    items: int
    core_reason: str | None = None  # set when focus.yaml lists the concept as core (80/20)


@dataclass
class LectureGroup:
    label: str
    rows: list[ConceptRow]
    note: str | None = None  # e.g. "Slides not uploaded yet"


def build_course_content(lib: Library, cs: ContentSet, core_only: bool = False) -> list[LectureGroup]:
    core = {e.id: e.reason for e in cs.focus.core} if cs.focus else {}
    groups: dict[int | None, list[ConceptRow]] = {}
    for c in cs.concepts.values():
        if core_only and c.id not in core:
            continue
        groups.setdefault(c.lecture, []).append(
            ConceptRow(c, lesson_url(lib, c.id), len(cs.items.get(c.slug, [])), core.get(c.id))
        )
    schedule = {lec.n: lec for lec in cs.course.lectures} if cs.course else {}
    slide_lectures = {e.lecture for e in cs.sources_index if e.type == "slides" and e.lecture}
    keys = set(groups) | (set() if core_only else set(schedule))
    out = []
    for lec in sorted(keys, key=lambda x: (x is None, x or 0)):
        if lec is None:
            label = "Shared prerequisites" if cs.key == SHARED else "Not tied to a lecture"
        else:
            info = schedule.get(lec)
            label = f"Lecture {lec}" + (f": {info.title}" if info and info.title else "")
        note = None
        if lec is not None and lec not in groups:
            note = ("Slides uploaded; concepts not built yet." if lec in slide_lectures
                    else "Slides not uploaded yet.")
        out.append(LectureGroup(label, groups.get(lec, []), note))
    return out


@dataclass
class FocusSummary:
    """One course's core (80/20) lessons, in lecture order, with time totals."""

    cs: ContentSet
    rows: list[ConceptRow]
    core_minutes: int
    total_minutes: int
    total_concepts: int


def build_focus(lib: Library, cs: ContentSet) -> FocusSummary | None:
    if not cs.focus:
        return None
    rows = [r for g in build_course_content(lib, cs, core_only=True) for r in g.rows]
    with_lesson = [c for c in cs.concepts.values() if c.slug in cs.lesson_files]  # totals over written lessons
    return FocusSummary(
        cs=cs,
        rows=rows,
        core_minutes=sum(r.concept.est_minutes for r in rows),
        total_minutes=sum(c.est_minutes for c in with_lesson),
        total_concepts=len(with_lesson),
    )


@dataclass
class SourceStatus:
    rel: str
    indexed: bool
    extracted: str  # extracted / stale / missing


@dataclass
class LectureStatus:
    n: int
    date: object
    title: str | None
    has_slides: bool
    concepts: int
    lessons: int


@dataclass
class PendingLesson:
    slug: str
    title: str
    waiting_for: list[str]  # reading refs still missing
    now_available: list[str]  # reading refs uploaded since: lesson should be revised


@dataclass
class ContentStatus:
    sources: list[SourceStatus]
    concepts: int
    lessons: int
    items: int
    errors: list[Finding]
    warnings: list[Finding]
    lectures: list[LectureStatus] = field(default_factory=list)
    readings_total: int = 0
    readings_available: int = 0
    pending: list[PendingLesson] = field(default_factory=list)

    @property
    def indexed(self) -> int:
        return sum(1 for s in self.sources if s.indexed)

    @property
    def extracted(self) -> int:
        return sum(1 for s in self.sources if s.extracted == "extracted")


def build_content_status(lib: Library, report: Report, course_id: str, course_path: Path) -> ContentStatus:
    cs = lib.sets.get(course_id)
    indexed = {e.file for e in cs.sources_index} if cs else set()
    sources = []
    for pdf in find_pdfs(course_path):
        rel = pdf.relative_to(course_path / "sources").as_posix()
        sources.append(SourceStatus(rel, rel in indexed, extraction_state(course_path, pdf)))
    findings = report.for_scope(course_id)
    status = ContentStatus(
        sources=sources,
        concepts=len(cs.concepts) if cs else 0,
        lessons=sum(1 for slug in cs.lesson_files if f"{cs.prefix}:{slug}" in cs.concepts) if cs else 0,
        items=sum(len(v) for v in cs.items.values()) if cs else 0,
        errors=[f for f in findings if f.level == "error"],
        warnings=[f for f in findings if f.level == "warning"],
    )
    if not cs or not cs.course:
        return status

    # Schedule: which lectures have slides, concepts and lessons so far.
    slide_lectures = {e.lecture for e in cs.sources_index if e.type == "slides" and e.lecture}
    numbers = sorted({lec.n for lec in cs.course.lectures} | slide_lectures
                     | {c.lecture for c in cs.concepts.values() if c.lecture})
    by_n = {lec.n: lec for lec in cs.course.lectures}
    for n in numbers:
        concepts = [c for c in cs.concepts.values() if c.lecture == n]
        status.lectures.append(LectureStatus(
            n=n, date=by_n[n].date if n in by_n else None, title=by_n[n].title if n in by_n else None,
            has_slides=n in slide_lectures, concepts=len(concepts),
            lessons=sum(1 for c in concepts if c.slug in cs.lesson_files),
        ))

    # Readings: which assigned readings have been uploaded.
    available = {r.ref for r in cs.course.readings if r.file and (course_path / "sources" / r.file).is_file()}
    status.readings_total = len(cs.course.readings)
    status.readings_available = len(available)

    # Lessons written before some of their readings existed.
    for slug, path in cs.lesson_files.items():
        meta = lesson_meta(path)
        if meta and meta.pending_sources:
            status.pending.append(PendingLesson(
                slug=slug, title=meta.title,
                waiting_for=[r for r in meta.pending_sources if r not in available],
                now_available=[r for r in meta.pending_sources if r in available],
            ))
    return status


def lesson_meta(path: Path):
    """The frontmatter of a lesson file, or None if it is unreadable."""
    from app.content.models import LessonMeta
    from app.render import split_frontmatter

    try:
        data, _, _, err = split_frontmatter(path.read_text(encoding="utf-8"))
        return LessonMeta.model_validate(data) if data is not None and not err else None
    except Exception:
        return None
