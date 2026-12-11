"""Exam Centre: timed mock exams (``courses/<id>/mocks/*.yaml``), submission and self-marking."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse

from app import views
from app.content.loader import ContentSet
from app.content.models import MockExam
from app.render import render_body, source_links_html
from app.state.events import EventError, ExamGradedEvent, ExamSubmittedEvent
from app.study import load_study


@dataclass
class AttemptView:
    attempt: ExamSubmittedEvent
    grade: ExamGradedEvent | None
    total: float

    @property
    def score(self) -> float | None:
        return sum(self.grade.scores.values()) if self.grade else None

    @property
    def minutes_used(self) -> int:
        return round(self.attempt.duration_s / 60)


def _attempts(st, key: str, slug: str, mock: MockExam) -> list[AttemptView]:
    out = [
        AttemptView(a, st.state.exam_grades.get(a.id), mock.points)
        for a in st.state.exam_attempts.values()
        if a.course == key and a.exam == slug
    ]
    return sorted(out, key=lambda v: v.attempt.ts, reverse=True)


def _md(cs: ContentSet, ctx, text: str | None) -> str:
    if not text:
        return ""
    try:
        return render_body(text, ctx)
    except Exception as e:  # never crash on bad content
        return f'<div class="banner error">Could not render this text: {e}</div>'


def _rendered_mock(st, cs: ContentSet, mock: MockExam) -> dict:
    """All Markdown fields of a mock rendered to HTML, keyed for the templates."""
    ctx = views.make_context(st.lib, cs)
    out = {
        "instructions": _md(cs, ctx, mock.instructions),
        "coverage_note": _md(cs, ctx, mock.coverage_note),
        "formula_sheet": _md(cs, ctx, mock.formula_sheet),
    }
    for q in mock.questions:
        out[q.id] = _md(cs, ctx, q.intro)
        for p in q.parts:
            k = f"{q.id}{p.id}"
            out[k] = _md(cs, ctx, p.prompt)
            out[k + ":answer"] = _md(cs, ctx, p.answer)
            out[k + ":rubric"] = [_md(cs, ctx, r) for r in p.rubric]
            out[k + ":sources"] = source_links_html(p.sources, ctx) if p.sources else ""
    return out


def _fmt_points(x: float | None) -> str:
    if x is None:
        return "–"
    return str(int(x)) if float(x).is_integer() else f"{x:.1f}"


def register(app: FastAPI, root: Path, render, redirect, local) -> None:
    def find(st, key: str, slug: str):
        cs = st.lib.sets.get(key)
        mock = cs.mocks.get(slug) if cs else None
        return cs, mock

    @app.get("/exams", response_class=HTMLResponse)
    def exam_centre(request: Request):
        st = load_study(root)
        groups = []
        for key, cs in st.lib.sets.items():
            if cs.is_shared or not cs.course or cs.course.status != "active":
                continue
            mocks = [(slug, m, _attempts(st, key, slug, m)) for slug, m in sorted(cs.mocks.items())]
            errors = [(w, m) for w, m in cs.errors if "/mocks/" in w]
            groups.append((cs, mocks, errors))
        return render(request, "exams.html", groups=groups, pts=_fmt_points, today=st.now.date())

    # Registered before /exams/{key}/{slug}, which would otherwise match it.
    @app.get("/exams/attempt/{attempt_id}", response_class=HTMLResponse)
    def exam_attempt(request: Request, attempt_id: str):
        st = load_study(root)
        attempt = st.state.exam_attempts.get(attempt_id)
        if attempt is None:
            return redirect("/exams", err="attempt not found")
        cs, mock = find(st, attempt.course, attempt.exam)
        if mock is None:
            return redirect("/exams", err=f"the mock exam '{attempt.exam}' no longer exists")
        grade = st.state.exam_grades.get(attempt_id)
        view = AttemptView(attempt, grade, mock.points)
        q_scores = {}
        if grade:
            for q in mock.questions:
                q_scores[q.id] = sum(grade.scores.get(f"{q.id}{p.id}", 0) for p in q.parts)
        return render(request, "exam_attempt.html", cs=cs, mock=mock, view=view,
                      html=_rendered_mock(st, cs, mock), q_scores=q_scores, pts=_fmt_points)

    @app.get("/exams/{key}/{slug}", response_class=HTMLResponse)
    def exam_intro(request: Request, key: str, slug: str):
        st = load_study(root)
        cs, mock = find(st, key, slug)
        if mock is None:
            return redirect("/exams", err=f"no mock exam '{slug}' in course '{key}'")
        return render(request, "exam_intro.html", cs=cs, slug=slug, mock=mock,
                      html=_rendered_mock(st, cs, mock), attempts=_attempts(st, key, slug, mock),
                      pts=_fmt_points)

    @app.get("/exams/{key}/{slug}/take", response_class=HTMLResponse)
    def exam_take(request: Request, key: str, slug: str):
        st = load_study(root)
        cs, mock = find(st, key, slug)
        if mock is None:
            return redirect("/exams", err=f"no mock exam '{slug}' in course '{key}'")
        return render(request, "exam_take.html", cs=cs, slug=slug, mock=mock,
                      html=_rendered_mock(st, cs, mock), pts=_fmt_points)

    @app.post("/exams/{key}/{slug}/submit")
    async def exam_submit(request: Request, key: str, slug: str):
        st = load_study(root)
        cs, mock = find(st, key, slug)
        if mock is None:
            return redirect("/exams", err=f"no mock exam '{slug}' in course '{key}'")
        form = await request.form()
        answers = {k: str(form.get(f"ans_{k}", "")).strip() for k in mock.part_keys()}
        try:
            started = dt.datetime.fromisoformat(str(form.get("started", "")))
            if started.tzinfo is None:
                raise ValueError
        except ValueError:
            started = st.now
        duration = max(0.0, (st.now - started).total_seconds())
        try:
            event = st.record("exam_submitted", course=key, exam=slug, started=started.isoformat(),
                              duration_s=round(duration, 1), timed_out=form.get("timed_out") == "1",
                              answers=answers)
        except (EventError, RuntimeError) as e:
            return redirect(f"/exams/{key}/{slug}", err=f"could not save your attempt: {e}")
        return redirect(f"/exams/attempt/{event['id']}", msg="Submitted. Now mark your answers against the model answers.")

    @app.post("/exams/attempt/{attempt_id}/grade")
    async def exam_grade(request: Request, attempt_id: str):
        st = load_study(root)
        attempt = st.state.exam_attempts.get(attempt_id)
        if attempt is None:
            return redirect("/exams", err="attempt not found")
        cs, mock = find(st, attempt.course, attempt.exam)
        if mock is None:
            return redirect("/exams", err=f"the mock exam '{attempt.exam}' no longer exists")
        form = await request.form()
        scores: dict[str, float] = {}
        for q in mock.questions:
            for p in q.parts:
                k = f"{q.id}{p.id}"
                try:
                    v = float(str(form.get(f"score_{k}", "0")).replace(",", ".") or 0)
                except ValueError:
                    v = 0.0
                scores[k] = min(max(v, 0.0), p.points)
        try:
            st.record("exam_graded", attempt_id=attempt_id, scores=scores)
        except (EventError, RuntimeError) as e:
            return redirect(f"/exams/attempt/{attempt_id}", err=f"could not save marks: {e}")
        total = sum(scores.values())
        return redirect(f"/exams/attempt/{attempt_id}#score",
                        msg=f"Marks saved: {_fmt_points(total)} / {_fmt_points(mock.points)}.")
