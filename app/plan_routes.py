"""Routes for the planner: Home (next session), session runner, diagnostic, calendar, settings."""

from __future__ import annotations

import datetime as dt
import uuid
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, Response
from pydantic import ValidationError

from app import gitsync
from app.config import DIFFICULTY_FACTORS, DIFFICULTY_LABELS, WEEKDAYS, Settings, load_settings, save_settings
from app.content.courses import format_validation_error, load_courses
from app.dashboard import build_dashboard, default_prep_hours, practice_papers
from app.forecast import forecast, horizon_days, to_ics
from app.lecture_map import build_maps
from app.planner import Plan, Planner, Step, plan_state_from_study
from app.state.events import DiagnosticEvent, EventError, SessionEvent
from app.study import Study, comment_views, load_answers, load_study
from app.views import lesson_url

SKIP_REASONS = {"not_now": "Not now", "too_hard": "Too hard right now", "irrelevant": "Not relevant for me"}
LENGTHS = (25, 50, 90)


def build_plan(st: Study, length: float | None = None) -> tuple[Planner, Plan]:
    now = st.now
    planner = Planner(st.lib, st.items, st.settings)
    return planner, planner.plan(plan_state_from_study(st, now), now, length)


def star_data(st: Study, planner: Planner, plan: Plan, courses: list) -> dict:
    """What the Home star draws: one ray per course and one per lesson the planned session
    touches (the concept of a learn step, a drill's or check's concepts, the concepts of
    review questions), in step order, each under the course that owns it."""
    lessons: list[dict] = []
    seen: set[str] = set()
    for s in plan.steps:
        cids = ([s.concept] if s.concept else []) + list(s.concepts)
        cids += [st.items[i].concept_id if i in st.items else i.split("/", 1)[0] for i in s.items]
        for cid in cids:
            found = st.lib.concept(cid) if cid and cid not in seen else None
            if not found:
                continue
            seen.add(cid)
            cs, c = found
            lessons.append({"id": cid, "title": c.title, "url": lesson_url(st.lib, cid), "kind": s.kind,
                            "course": planner.owner.get(cid, cs.key)})
    return {
        "courses": [{"key": c.key, "title": c.title, "url": f"/c/{c.key}", "days": c.days_to_exam,
                     "progress": round(c.progress * 100)} for c in courses],
        "lessons": lessons,
    }


# --- Sessions ----------------------------------------------------------------------------------


@dataclass
class StepState:
    index: int
    step: Step
    status: str  # done / skipped / todo
    done_items: list[str]
    url: str | None  # where to go next for this step


@dataclass
class SessionView:
    session_id: str
    start: SessionEvent
    end: SessionEvent | None
    steps: list[StepState]

    @property
    def current(self) -> StepState | None:
        return next((s for s in self.steps if s.status == "todo"), None)

    @property
    def finished(self) -> bool:
        return self.current is None


def find_session(st: Study, sid: str) -> tuple[SessionEvent | None, SessionEvent | None]:
    start = next((s for s in st.state.sessions if s.type == "session_start" and s.session_id == sid), None)
    end = next((s for s in st.state.sessions if s.type == "session_end" and s.session_id == sid), None)
    return start, end


def session_view(st: Study, sid: str) -> SessionView | None:
    start, end = find_session(st, sid)
    if start is None:
        return None
    t0 = start.ts
    skipped = {getattr(s, "step", None) for s in st.state.skips if getattr(s, "session_id", None) == sid}
    diag_after = {e.concept for e in st.state.events if isinstance(e, DiagnosticEvent) and e.ts >= t0}
    out = []
    for i, d in enumerate(start.planned_steps):
        step = Step.from_dict(d)
        done_items = [it for it in step.items
                      if any(e.ts >= t0 for e in st.progress.reviews.get(it, []))]
        if i in skipped:
            status = "skipped"
        elif step.kind == "learn":
            ev = st.state.lessons_done.get(step.concept)
            status = "done" if ev and ev.ts >= t0 else "todo"
        elif step.kind == "diagnostic":
            status = "done" if set(step.concepts) <= diag_after else "todo"
        else:
            status = "done" if step.items and len(done_items) == len(step.items) else "todo"
        out.append(StepState(i, step, status, done_items, step_url(st, sid, i, step, done_items)))
    return SessionView(sid, start, end, out)


def step_url(st: Study, sid: str, i: int, step: Step, done_items: list[str]) -> str | None:
    back = f"/session/{sid}/next"  # after an item, carry straight on with the session
    if step.kind == "learn" and step.concept:
        found = st.lib.concept(step.concept)
        if found:
            cs, c = found
            return f"/lessons/{cs.key}/{c.slug}?session={sid}"
    if step.kind == "diagnostic":
        return f"/session/{sid}/diagnostic/{i}"
    for it in step.items:
        if it not in done_items and it in st.items:
            ref = st.items[it]
            return f"/item/{quote(ref.cs.key)}/{quote(it, safe=':/')}?next={quote(back)}"
    return None


def open_session(st: Study) -> str | None:
    """A session started today and not ended yet."""
    ended = {s.session_id for s in st.state.sessions if s.type == "session_end"}
    today = st.now.date()
    for s in reversed(st.state.sessions):
        if s.type == "session_start" and s.session_id not in ended and s.ts.astimezone(st.now.tzinfo).date() == today:
            return s.session_id
    return None


# --- Routes ----------------------------------------------------------------------------------


def register(app: FastAPI, root: Path, render, redirect, local) -> None:
    @app.get("/", response_class=HTMLResponse)
    def home(request: Request, length: int | None = None):
        st = load_study(root)
        if length is not None and length not in LENGTHS:
            length = None
        planner, plan = build_plan(st, length)
        answers = load_answers(st.lib)
        unread = sum(1 for c in comment_views(st, answers) if c.status == "answered_unread")
        broken = [e.folder for e in load_courses(root) if not e.ok]
        courses = sorted(plan.courses.values(), key=lambda c: (c.exam or dt.date.max, c.title))
        return render(request, "home.html", plan=plan, length=length, lengths=LENGTHS, courses=courses,
                      star=star_data(st, planner, plan, courses),
                      unread=unread, open_session=open_session(st), today=st.now.date(),
                      default_length=st.settings.default_session_minutes, broken=broken)

    @app.post("/session/start")
    async def session_start(request: Request):
        form = await request.form()
        st = load_study(root)
        try:
            length = int(form.get("length") or 0) or None
        except ValueError:
            length = None
        _planner, plan = build_plan(st, length)
        if not plan.steps:
            return redirect("/", err="Nothing to plan right now.")
        sid = uuid.uuid4().hex[:12]
        try:
            st.record("session_start", session_id=sid, planned_steps=[s.to_dict() for s in plan.steps],
                      length=plan.length)
        except (EventError, RuntimeError) as e:
            return redirect("/", err=f"could not start: {e}")
        return redirect(f"/session/{sid}")

    @app.get("/session/{sid}", response_class=HTMLResponse)
    def session_page(request: Request, sid: str):
        st = load_study(root)
        view = session_view(st, sid)
        if view is None:
            return redirect("/", err="No such session.")
        if view.end is not None:
            return redirect(f"/session/{sid}/summary")
        elapsed = (st.now - view.start.ts).total_seconds() / 60
        return render(request, "session.html", v=view, skip_reasons=SKIP_REASONS, elapsed=elapsed)

    @app.get("/session/{sid}/next")
    def session_next(sid: str, msg: str | None = None):
        """Open the session's current step directly; the session page when none is left to open."""
        st = load_study(root)
        view = session_view(st, sid)
        if view is None:
            return redirect("/", err="No such session.")
        if view.end is not None:
            return redirect(f"/session/{sid}/summary")
        step = view.current
        if step is None:
            return redirect(f"/session/{sid}", msg=" ".join(filter(None, [msg, "All steps done."])))
        if step.url is None:
            return redirect(f"/session/{sid}", msg=msg)
        return redirect(step.url, msg=msg)

    @app.post("/session/{sid}/skip")
    async def session_skip(request: Request, sid: str):
        form = await request.form()
        st = load_study(root)
        view = session_view(st, sid)
        if view is None:
            return redirect("/", err="No such session.")
        try:
            i = int(form.get("step", -1))
            step = view.steps[i].step
            reason = str(form.get("reason", "not_now"))
            targets = ([step.concept] if step.concept else step.concepts) or [step.kind]
            for target in targets:
                st.record("skip", course=step.course, target=target, reason=reason, session_id=sid, step=i)
        except (ValueError, IndexError, EventError) as e:
            return redirect(f"/session/{sid}", err=f"could not skip: {e}")
        return redirect(f"/session/{sid}", msg=f"Skipped ({SKIP_REASONS.get(reason, reason)}).")

    @app.post("/session/{sid}/end")
    def session_end(request: Request, sid: str):
        st = load_study(root)
        view = session_view(st, sid)
        if view is None:
            return redirect("/", err="No such session.")
        if view.end is None:
            reasons = {getattr(s, "step", None): s.reason for s in st.state.skips if getattr(s, "session_id", None) == sid}
            st.record("session_end", session_id=sid,
                      planned_steps=[s.step.to_dict() for s in view.steps],
                      completed_steps=[s.index for s in view.steps if s.status == "done"],
                      skipped=[{"step": i, "reason": r} for i, r in reasons.items()])
        return redirect(f"/session/{sid}/summary")

    @app.get("/session/{sid}/summary", response_class=HTMLResponse)
    def session_summary(request: Request, sid: str):
        st = load_study(root)
        view = session_view(st, sid)
        if view is None:
            return redirect("/", err="No such session.")
        t0 = view.start.ts
        t1 = view.end.ts if view.end else st.now
        in_window = [e for e in st.state.events if t0 <= e.ts <= t1]
        reviews = [e for e in in_window if e.type == "review"]
        introduced = [e.item for e in reviews if st.progress.reviews.get(e.item) and st.progress.reviews[e.item][0].id == e.id]
        learned = [e.concept for e in in_window if e.type == "lesson_done"]
        diag = [e for e in in_window if e.type == "diagnostic"]
        minutes = (t1 - t0).total_seconds() / 60
        studied = sum(getattr(e, "duration_s", 0) for e in in_window) / 60
        titles = {cid: c.title for cid, c in st.lib.all_concepts().items()}
        return render(request, "session_summary.html", v=view, reviews=reviews, introduced=introduced,
                      learned=learned, diag=diag, minutes=minutes, studied=studied, titles=titles,
                      skip_reasons=SKIP_REASONS)

    # --- Diagnostic -----------------------------------------------------------------------------

    @app.get("/session/{sid}/diagnostic/{i}", response_class=HTMLResponse)
    def diagnostic_page(request: Request, sid: str, i: int):
        st = load_study(root)
        view = session_view(st, sid)
        if view is None or not (0 <= i < len(view.steps)) or view.steps[i].step.kind != "diagnostic":
            return redirect("/", err="No such diagnostic.")
        concepts = []
        for cid in view.steps[i].step.concepts:
            found = st.lib.concept(cid)
            if not found:
                continue
            cs, c = found
            terms = [g for s in st.lib.sets.values() for g in s.glossary.values() if g.introduced_in == cid]
            concepts.append({"concept": c, "terms": terms, "has_lesson": c.slug in cs.lesson_files,
                             "answer": st.state.known.get(cid)})
        return render(request, "diagnostic.html", concepts=concepts, sid=sid, i=i,
                      course=view.steps[i].step.course)

    @app.post("/session/{sid}/diagnostic/{i}")
    async def diagnostic_submit(request: Request, sid: str, i: int):
        form = await request.form()
        st = load_study(root)
        view = session_view(st, sid)
        if view is None or not (0 <= i < len(view.steps)):
            return redirect("/", err="No such diagnostic.")
        missing = []
        for cid in view.steps[i].step.concepts:
            choice = form.get(f"c::{cid}")
            if choice not in ("know", "recap"):
                missing.append(cid)
                continue
            st.record("diagnostic", concept=cid, known=(choice == "know"))
        if missing:
            return redirect(f"/session/{sid}/diagnostic/{i}", err="Answer every concept, please.")
        return redirect(f"/session/{sid}/next", msg="Background check saved.")

    # --- Calendar ---------------------------------------------------------------------------------

    def make_forecast(st: Study, leftover: dict | None = None):
        planner = Planner(st.lib, st.items, st.settings)
        ps = plan_state_from_study(st, st.now)
        return planner, forecast(planner, ps, st.now, horizon_days(planner, st.now.date()), leftover)

    @app.get("/calendar", response_class=HTMLResponse)
    def calendar_page(request: Request):
        st = load_study(root)
        leftover: dict[str, float] = {}
        planner, days = make_forecast(st, leftover)
        plan = planner.plan(plan_state_from_study(st, st.now), st.now)
        pending = sum(c.missing_lessons for c in plan.courses.values())
        future = sum(c.future_lectures for c in plan.courses.values())
        short = sorted(((planner.active[k].title, m) for k, m in leftover.items()), key=lambda x: -x[1])
        return render(request, "calendar.html", days=days, weekdays=WEEKDAYS, pending=pending, future=future,
                      total=sum(d.minutes for d in days), reserved=sum(d.reserved for d in days), short=short)

    @app.post("/calendar/export")
    def calendar_export():
        st = load_study(root)
        _planner, days = make_forecast(st)
        out = root / "exports"
        out.mkdir(exist_ok=True)
        with (out / "plan.ics").open("w", encoding="utf-8", newline="") as f:
            f.write(to_ics(days, st.now))
        return redirect("/calendar", msg="Saved exports/plan.ics. Use the download link to import it into your calendar.")

    @app.get("/calendar.ics")
    def calendar_ics():
        st = load_study(root)
        _planner, days = make_forecast(st)
        return Response(to_ics(days, st.now), media_type="text/calendar",
                        headers={"Content-Disposition": 'attachment; filename="plan.ics"'})

    # --- Progress -------------------------------------------------------------------------------------

    @app.get("/progress", response_class=HTMLResponse)
    def progress_page(request: Request):
        st = load_study(root)
        return render(request, "progress.html", d=build_dashboard(st), today=st.now.date())

    @app.get("/map", response_class=HTMLResponse)
    def map_page(request: Request):
        st = load_study(root)
        planner = Planner(st.lib, st.items, st.settings)
        return render(request, "map.html", maps=build_maps(planner, plan_state_from_study(st, st.now), st.now.date()))

    # --- Settings -------------------------------------------------------------------------------------

    def difficulty_rows() -> list[dict]:
        """Every course with a readable course.yaml, for the difficulty dials."""
        try:
            lib = load_study(root).lib
        except Exception:
            return []
        rows = []
        for key, cs in sorted(lib.sets.items()):
            if cs.course is None:
                continue
            est = cs.course.difficulty_estimate
            rows.append({"key": key, "title": cs.course.title, "status": cs.course.status,
                         "estimate": est.level if est else None, "reason": est.reason if est else None,
                         "prep_default": default_prep_hours(cs), "papers": practice_papers(cs)})
        return rows

    def settings_ctx(s: Settings, error: str | None) -> dict:
        return dict(s=s, weekdays=WEEKDAYS, error=error, courses=difficulty_rows(),
                    factors=DIFFICULTY_FACTORS, labels=DIFFICULTY_LABELS)

    @app.get("/settings", response_class=HTMLResponse)
    def settings_page(request: Request):
        try:
            s = load_settings(root)
            error = None
        except Exception as e:
            s, error = Settings(), f"settings.yaml has a problem ({e}); showing defaults."
        return render(request, "settings.html", **settings_ctx(s, error))

    @app.post("/settings", response_class=HTMLResponse)
    async def settings_save(request: Request):
        form = await request.form()
        try:
            data = {
                "availability_minutes": {d: int(form.get(f"avail_{d}", 0) or 0) for d in WEEKDAYS},
                "default_session_minutes": int(form.get("default_session_minutes", 50)),
                "lenience_days": int(form.get("lenience_days", 2)),
                "final_mode_days": int(form.get("final_mode_days", 4)),
                "desired_retention": float(form.get("desired_retention", 0.9)),
                "final_mode_retention": float(form.get("final_mode_retention", 0.95)),
                "course_difficulty": {k[len("diff_"):]: int(v) for k, v in form.items()
                                      if k.startswith("diff_") and v},
                "exam_prep_days": int(form.get("exam_prep_days", 3)),
                "exam_prep_hours": {k[len("prep_"):]: float(v) for k, v in form.items()
                                    if k.startswith("prep_") and k != "prep_days" and str(v).strip()},
            }
            s = Settings.model_validate(data)
        except ValueError as e:
            msg = format_validation_error(e) if isinstance(e, ValidationError) else str(e)
            return render(request, "settings.html", status_code=400, **settings_ctx(Settings(), f"Not saved: {msg}"))
        save_settings(root, s)
        return redirect("/settings", msg="Settings saved. Press Sync to share them with your other computer.")


__all__ = ["register", "build_plan", "gitsync"]
