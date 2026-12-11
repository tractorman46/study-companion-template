"""FastAPI app and the ``study`` console entry point."""

from __future__ import annotations

import argparse
import datetime as dt
import socket
import threading
import webbrowser
from pathlib import Path
from urllib.parse import quote

import uvicorn
from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError

from app import exam_routes, gitsync, plan_routes, study_routes, views
from app.config import (
    DEVICE_ID_RE,
    LocalSettings,
    find_root,
    load_local,
    save_local,
    slugify_device,
)
from app.content import courses as course_store
from app.content.courses import SOURCE_SUBFOLDERS, CourseError, format_validation_error
from app.content.loader import SHARED, load_library
from app.content.models import Course
from app.content.validate import Report, validate_content_cached
from app.state.events import event_file

from app.templating import APP_DIR, countdown, fmt_date, fmt_dt, templates  # noqa: F401

HOST = "127.0.0.1"
DEFAULT_PORT = 8765


def _tri(value: str) -> bool | None:
    return {"yes": True, "no": False}.get(value)


def _opt_date(value: str) -> str | None:
    return value.strip() or None


def _opt_str(value: str) -> str | None:
    return value.strip() or None


# --- App --------------------------------------------------------------------


def create_app(root: Path | None = None, startup_pull: gitsync.GitResult | None = None) -> FastAPI:
    root = (root or find_root()).resolve()
    app = FastAPI(title="Study Companion", docs_url=None, redoc_url=None)
    app.state.root = root
    app.state.startup_pull = startup_pull
    app.mount("/static", StaticFiles(directory=APP_DIR / "static"), name="static")

    def local() -> LocalSettings:
        return load_local(root)

    def render(request: Request, template: str, status_code: int = 200, **ctx) -> HTMLResponse:
        ctx.setdefault("msg", request.query_params.get("msg"))
        ctx.setdefault("err", request.query_params.get("err"))
        ctx["device"] = local().device_id
        ctx["startup_pull"] = app.state.startup_pull
        ctx["sync"] = gitsync.status(root)
        return templates.TemplateResponse(request, template, ctx, status_code=status_code)

    def redirect(url: str, msg: str | None = None, err: str | None = None) -> RedirectResponse:
        path, _, fragment = url.partition("#")
        params = [f"{k}={quote(v)}" for k, v in (("msg", msg), ("err", err)) if v]
        if params:
            path += ("&" if "?" in path else "?") + "&".join(params)
        return RedirectResponse(path + (f"#{fragment}" if fragment else ""), status_code=303)

    @app.middleware("http")
    async def require_device(request: Request, call_next):
        path = request.url.path
        if not path.startswith(("/static", "/setup")) and not local().device_id:
            return RedirectResponse("/setup", status_code=303)
        return await call_next(request)

    # --- First run ---------------------------------------------------------

    @app.get("/setup", response_class=HTMLResponse)
    def setup_form(request: Request):
        return render(request, "setup.html", name="", existing=_existing_devices(root))

    @app.post("/setup", response_class=HTMLResponse)
    def setup_save(request: Request, name: str = Form(""), same_device: str = Form("")):
        device = slugify_device(name)
        existing = _existing_devices(root)
        error = None
        if not device or not DEVICE_ID_RE.match(device):
            error = "Please enter a name using letters or digits, e.g. 'laptop' or 'desktop'."
        elif device in existing and same_device != "yes" and device != local().device_id:
            error = (
                f"A device called '{device}' already exists (from your other computer). "
                "Pick a different name, or tick the box if this really is the same computer."
            )
        if error:
            return render(
                request, "setup.html", status_code=400, name=name, error=error, existing=existing
            )
        current = local()
        current.device_id = device
        save_local(root, current)
        # Claim the name: an (empty) event file shows up on the other machine after sync.
        path = event_file(root / "state", device)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)
        return redirect("/", msg=f"This computer is now called '{device}'.")

    # --- Home --------------------------------------------------------------

    # Home (next session), session runner, diagnostic, calendar, settings: app/plan_routes.py
    plan_routes.register(app, root, render, redirect, local)

    # --- Courses -----------------------------------------------------------

    @app.get("/courses", response_class=HTMLResponse)
    def courses_page(request: Request):
        entries = course_store.load_courses(root)
        order = {"active": 0, "done": 1, "archived": 2}
        entries.sort(key=lambda e: (order.get(e.course.status, 3) if e.course else -1, e.folder))
        sources = {e.folder: course_store.list_sources(e.path) for e in entries}
        report = Report()
        try:
            lib, report = validate_content_cached(root)
            status = {
                e.folder: views.build_content_status(lib, report, e.folder, e.path)
                for e in entries if e.ok
            }
            status_error = None
        except Exception as ex:  # the page must still load
            status, status_error = {}, f"{type(ex).__name__}: {ex}"
        shared_findings = report.for_scope(SHARED)
        return render(request, "courses.html", entries=entries, sources=sources, status=status,
                      status_error=status_error, shared_findings=shared_findings)

    # --- Content: course overview, lessons, figures ------------------------

    # Course content, lessons, items, reviews, comments (Phase 3): see app/study_routes.py
    study_routes.register(app, root, render, redirect, local)

    # Exam Centre: timed mock exams and self-marking (app/exam_routes.py)
    exam_routes.register(app, root, render, redirect, local)

    @app.get("/content/{key}/figures/{name}")
    def figure_file(key: str, name: str):
        base = root / (SHARED if key == SHARED else f"courses/{key}")
        fig_dir = (base / "figures").resolve()
        target = (fig_dir / name).resolve()
        if target.parent != fig_dir or not target.is_file():
            return Response("Figure not found", status_code=404)
        return FileResponse(target)

    @app.get("/courses/new", response_class=HTMLResponse)
    def course_new(request: Request):
        return render(request, "course_form.html", mode="new", form={}, errors=None)

    def _form_to_course(form: dict, base: Course | None) -> Course:
        data = base.model_dump() if base else {}
        if not base:
            data["id"] = form.get("id", "").strip()
            data["prefix"] = form.get("prefix", "").strip()
            data["status"] = "active"
        else:
            data["status"] = form.get("status", base.status)
        data["title"] = form.get("title", "").strip()
        data["code"] = _opt_str(form.get("code", ""))
        data["lecturer"] = _opt_str(form.get("lecturer", ""))
        data["recordings"] = form.get("recordings", "unknown")
        data["spine"] = _opt_str(form.get("spine", ""))
        exam = dict(data.get("exam") or {})
        exam["date"] = _opt_date(form.get("exam_date", ""))
        exam["resit_date"] = _opt_date(form.get("resit_date", ""))
        exam["format"] = _opt_str(form.get("exam_format", ""))
        exam["closed_book"] = _tri(form.get("closed_book", ""))
        exam["formula_sheet"] = _tri(form.get("formula_sheet", ""))
        data["exam"] = exam
        return Course.model_validate(data)

    @app.post("/courses/new", response_class=HTMLResponse)
    async def course_create(request: Request):
        form = {k: str(v) for k, v in (await request.form()).items()}
        try:
            course = _form_to_course(form, None)
            course_store.create_course(root, course)
        except ValidationError as e:
            return render(request, "course_form.html", status_code=400, mode="new",
                          form=form, errors=format_validation_error(e))
        except CourseError as e:
            return render(request, "course_form.html", status_code=400, mode="new",
                          form=form, errors=str(e))
        return redirect("/courses", msg=f"Created course '{course.id}' in courses/{course.id}/.")

    @app.get("/courses/{course_id}/edit", response_class=HTMLResponse)
    def course_edit(request: Request, course_id: str):
        try:
            entry = course_store.get_course(root, course_id)
        except CourseError as e:
            return redirect("/courses", err=str(e))
        if not entry.course:
            return redirect("/courses", err=f"{course_id}: {entry.error}")
        c = entry.course
        form = {
            "id": c.id, "prefix": c.prefix, "title": c.title, "code": c.code or "",
            "lecturer": c.lecturer or "", "status": c.status, "recordings": c.recordings,
            "spine": c.spine or "",
            "exam_date": c.exam.date.isoformat() if c.exam.date else "",
            "resit_date": c.exam.resit_date.isoformat() if c.exam.resit_date else "",
            "exam_format": c.exam.format or "",
            "closed_book": {True: "yes", False: "no", None: ""}[c.exam.closed_book],
            "formula_sheet": {True: "yes", False: "no", None: ""}[c.exam.formula_sheet],
        }
        return render(request, "course_form.html", mode="edit", form=form, errors=None)

    @app.post("/courses/{course_id}/edit", response_class=HTMLResponse)
    async def course_update(request: Request, course_id: str):
        form = {k: str(v) for k, v in (await request.form()).items()}
        form["id"] = course_id
        try:
            entry = course_store.get_course(root, course_id)
            if not entry.course:
                raise CourseError(f"{course_id}: {entry.error}")
            form["prefix"] = entry.course.prefix
            course = _form_to_course(form, entry.course)
            course_store.save_course(root, course)
        except ValidationError as e:
            return render(request, "course_form.html", status_code=400, mode="edit",
                          form=form, errors=format_validation_error(e))
        except CourseError as e:
            return render(request, "course_form.html", status_code=400, mode="edit",
                          form=form, errors=str(e))
        return redirect("/courses", msg=f"Saved '{course_id}'.")

    @app.post("/courses/{course_id}/status")
    def course_status(course_id: str, status: str = Form(...)):
        if status not in ("active", "archived", "done"):
            return redirect("/courses", err=f"unknown status '{status}'")
        try:
            course_store.set_status(root, course_id, status)
        except CourseError as e:
            return redirect("/courses", err=str(e))
        return redirect("/courses", msg=f"'{course_id}' is now {status}.")

    @app.get("/courses/{course_id}/delete", response_class=HTMLResponse)
    def course_delete_form(request: Request, course_id: str):
        try:
            entry = course_store.get_course(root, course_id)
        except CourseError as e:
            return redirect("/courses", err=str(e))
        files = sum(len(v) for v in course_store.list_sources(entry.path).values())
        return render(request, "course_delete.html", entry=entry, files=files, error=None)

    @app.post("/courses/{course_id}/delete", response_class=HTMLResponse)
    def course_delete(request: Request, course_id: str, confirm: str = Form("")):
        try:
            course_store.delete_course(root, course_id, confirm)
        except CourseError as e:
            try:
                entry = course_store.get_course(root, course_id)
            except CourseError:
                return redirect("/courses", err=str(e))
            files = sum(len(v) for v in course_store.list_sources(entry.path).values())
            return render(request, "course_delete.html", status_code=400,
                          entry=entry, files=files, error=str(e))
        return redirect("/courses", msg=f"Deleted course '{course_id}' and its folder.")

    @app.post("/courses/{course_id}/upload")
    async def course_upload(
        course_id: str,
        subfolder: str = Form(...),
        files: list[UploadFile] = File(default=[]),
    ):
        saved, problems = [], []
        for up in files:
            if not up.filename:
                continue
            try:
                path = course_store.save_upload(
                    root, course_id, subfolder, up.filename, await up.read()
                )
                saved.append(path.name)
            except CourseError as e:
                problems.append(str(e))
        if not saved and not problems:
            problems.append("no file selected")
        msg = (
            f"Saved {len(saved)} file(s) to courses/{course_id}/sources/{subfolder}/: "
            + ", ".join(saved)
            if saved
            else None
        )
        return redirect(f"/courses#course-{course_id}", msg=msg, err="; ".join(problems) or None)

    @app.get("/sources/{course_id}/{rel:path}")
    def source_file(course_id: str, rel: str):
        try:
            path = course_store.resolve_source(root, course_id, rel)
        except CourseError:
            return Response("File not found", status_code=404)
        return FileResponse(path, content_disposition_type="inline")

    # --- Sync --------------------------------------------------------------

    @app.post("/sync", response_class=HTMLResponse)
    def do_sync(request: Request):
        result = gitsync.sync(root, local().device_id or "unknown")
        if request.headers.get("HX-Request"):
            return render(request, "_sync.html", result=result)
        if result.ok:
            return redirect("/", msg=f"Synced: {result.message}")
        return redirect("/", err=result.message)

    return app


def _existing_devices(root: Path) -> list[str]:
    state = root / "state"
    if not state.is_dir():
        return []
    return sorted(p.stem.removeprefix("events-") for p in state.glob("events-*.jsonl"))


# --- Console entry point ----------------------------------------------------


def _port_in_use(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex((HOST, port)) == 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="study", description="Start the Study Companion app.")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--no-browser", action="store_true", help="don't open the browser")
    parser.add_argument("--no-pull", action="store_true", help="skip git pull at start")
    args = parser.parse_args()

    url = f"http://{HOST}:{args.port}/"
    if _port_in_use(args.port):
        print(f"Study Companion is already running at {url}; opening it.")
        if not args.no_browser:
            webbrowser.open(url)
        return

    root = find_root()
    pull_result = None
    if not args.no_pull:
        print("Pulling latest content and progress from git...")
        pull_result = gitsync.pull(root)
        print(("  OK: " if pull_result.ok else "  WARNING: ") + pull_result.message)

    app = create_app(root, startup_pull=pull_result)
    if not args.no_browser:
        threading.Timer(1.5, webbrowser.open, args=(url,)).start()
    print(f"Study Companion running at {url}  (close this window or press Ctrl+C to stop)")
    uvicorn.run(app, host=HOST, port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
