"""Routes for studying: course content, lessons (+ comments, lesson done), items, reviews."""

from __future__ import annotations

import datetime as dt
import re
from html import escape
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse

from app import scheduler as sch
from app import views
from app.items import render_item
from app.progress import STAGES, available_new, due_reviews, mastery
from app.render import render_body
from app.state.events import EventError
from app.study import Study, comment_views, load_answers, load_study, render_answer
from app.templating import templates

CONFIDENCE_LABELS = {1: "Guessing", 2: "Fairly sure", 3: "Sure"}
RATING_LABELS = {1: "Again", 2: "Hard", 3: "Good", 4: "Easy"}


def register(app: FastAPI, root: Path, render, redirect, local) -> None:
    # --- Course content -----------------------------------------------------------

    @app.get("/c/{key}", response_class=HTMLResponse)
    def course_content(request: Request, key: str, core: int = 0):
        st = load_study(root)
        cs = st.lib.sets.get(key)
        if cs is None:
            return redirect("/courses", err=f"no course '{key}' (or its course.yaml has errors)")
        title = cs.course.title if cs.course else "Shared prerequisites"
        concept_mastery = {cid: mastery(cid, st.state, st.progress, st.items, st.now) for cid in cs.concepts}
        done = {cid for cid in cs.concepts if cid in st.state.lessons_done or st.state.known.get(cid)}
        core_only = bool(core and cs.focus)
        return render(request, "course_content.html", cs=cs, title=title,
                      groups=views.build_course_content(st.lib, cs, core_only=core_only), load_errors=cs.errors,
                      mastery=concept_mastery, done=done, focus=views.build_focus(st.lib, cs), core_only=core_only)

    @app.get("/c/{key}/papers", response_class=HTMLResponse)
    def papers_page(request: Request, key: str):
        st = load_study(root)
        cs = st.lib.sets.get(key)
        if cs is None or not cs.papers_file:
            return redirect(f"/c/{key}" if cs else "/courses", err=f"no papers page for '{key}'")
        html, error, toc = None, None, []
        try:
            html = render_body(cs.papers_file.read_text(encoding="utf-8"), views.make_context(st.lib, cs))
            toc = re.findall(r"<h2>(.*?)</h2>", html)  # one jump link per lecture
            n = iter(range(len(toc)))
            html = re.sub(r"<h2>", lambda m: f'<h2 id="sec-{next(n)}">', html)
        except Exception as e:  # never crash on bad content
            error = f"Could not render {cs.rel(cs.papers_file)}: {type(e).__name__}: {e}"
        title = cs.course.title if cs.course else key
        return render(request, "papers.html", cs=cs, title=title, html=html, error=error, toc=toc)

    @app.get("/c/{key}/glossary", response_class=HTMLResponse)
    def glossary_page(request: Request, key: str, all: int = 0):
        st = load_study(root)
        cs = st.lib.sets.get(key)
        if cs is None:
            return redirect("/courses", err=f"no course '{key}'")
        ctx = views.make_context(st.lib, cs)
        lectures = views.build_course_content(st.lib, cs)
        groups = {g.label: [] for g in lectures}  # lecture order and labels
        label_of = {r.concept.id: g.label for g in lectures for r in g.rows}
        n_key = 0
        for g in cs.glossary.values():
            c = cs.concepts.get(g.introduced_in)
            is_key = c is not None and c.exam_weight == 3  # key = taught by a weight-3 (exam-critical) concept
            n_key += is_key
            if not (is_key or all):
                continue
            try:
                short = views.inline_md(g.short, ctx)
            except Exception as e:  # never crash on bad content
                short = escape(f"(could not render: {e})")
            groups.setdefault(label_of.get(g.introduced_in, "Not tied to a lecture"), []).append(
                dict(term=g.term, short=short, key=is_key, concept=c.title if c else g.introduced_in,
                     url=views.lesson_url(st.lib, g.introduced_in)))
        groups = {k: sorted(v, key=lambda t: t["term"].lower()) for k, v in groups.items() if v}
        title = cs.course.title if cs.course else key
        return render(request, "glossary.html", cs=cs, title=title, groups=groups, show_all=bool(all),
                      n_key=n_key, n_all=len(cs.glossary))

    @app.get("/focus", response_class=HTMLResponse)
    def focus_page(request: Request):
        st = load_study(root)
        sets = _focus_sets(st)
        summaries = [s for s in (views.build_focus(st.lib, cs) for cs in sets) if s]
        missing = [cs for cs in sets if not cs.focus]
        done = {cid for cid in st.lib.all_concepts() if cid in st.state.lessons_done or st.state.known.get(cid)}
        return render(request, "focus.html", summaries=summaries, missing=missing, done=done)

    # --- Lessons ----------------------------------------------------------------------

    @app.get("/lessons/{key}/{slug}", response_class=HTMLResponse)
    def lesson_page(request: Request, key: str, slug: str, session: str = "", focus: str = ""):
        st = load_study(root)
        cs = st.lib.sets.get(key)
        if cs is None:
            return redirect("/courses", err=f"no course '{key}'")
        concept_id = f"{cs.prefix}:{slug}"
        answers = load_answers(st.lib)
        by_block: dict[str, list] = {}
        for cv in comment_views(st, answers):
            if cv.event.lesson == concept_id:
                if cv.answer:
                    cv.answer_html = render_answer(st, cv.answer)
                by_block.setdefault(cv.event.block, []).append(cv)

        def button(bid: str) -> str:
            n = len(by_block.get(bid, []))
            label = f"💬 {n}" if n else "💬"
            return (f'<button type="button" class="btn small-btn comment-btn" data-block="{escape(bid)}" '
                    f'title="Comment on this block">{label}</button>')

        def after(bid: str) -> str:
            return templates.get_template("_block_comments.html").render(
                comments=sorted(by_block.get(bid, []), key=lambda c: c.event.ts),
                block=bid, course=key, lesson=concept_id,
            )

        view = views.build_lesson_view(st.lib, cs, slug, block_button=button, after_block=after)
        if view.concept is None and slug not in cs.lesson_files:
            return redirect(f"/c/{key}", err=f"no concept or lesson '{slug}' in {key}")
        course_title = cs.course.title if cs.course else "Shared prerequisites"
        done = st.state.lessons_done.get(concept_id)
        n_items = len(cs.items.get(slug, []))
        session = session if session.isalnum() else ""
        focus_next = None
        if focus and not session:
            # focus=1 walks every course's core lessons; focus=<course key> stays within that course
            scope = st.lib.sets.get(focus)
            urls = _focus_lesson_urls(st, scope)
            here = f"/lessons/{key}/{slug}"
            if here in urls:
                i = urls.index(here)
                end = f"/c/{scope.key}?core=1" if scope else "/focus"
                focus_next = (f"{urls[i + 1]}?focus={quote(focus)}" if i + 1 < len(urls) else end, i + 1, len(urls))
        return render(request, "lesson.html", v=view, course_title=course_title,
                      lesson_done=done, n_items=n_items, practice_url=f"/practice/{key}/{slug}",
                      session=session, focus_next=focus_next)

    @app.post("/lessons/{key}/{slug}/done")
    async def lesson_done(request: Request, key: str, slug: str):
        form = await request.form()
        st = load_study(root)
        cs = st.lib.sets.get(key)
        if cs is None:
            return redirect("/courses", err=f"no course '{key}'")
        try:
            correct = max(0, int(form.get("check_correct", 0)))
            total = max(correct, int(form.get("check_total", 0)))
            duration = max(0.0, float(form.get("duration_s", 0)))
            st.record("lesson_done", course=key, concept=f"{cs.prefix}:{slug}",
                      check_correct=correct, check_total=total, duration_s=round(duration, 1))
        except (ValueError, EventError, RuntimeError) as e:
            return redirect(f"/lessons/{key}/{slug}", err=f"could not save: {e}")
        back = str(form.get("next") or "")
        if back.startswith(("/session/", "/lessons/", "/focus", "/c/")):
            return redirect(back, msg=f"Lesson done ({correct}/{total} checks).")
        n_items = len(cs.items.get(slug, []))
        nxt = f" Practice its {n_items} items next." if n_items else ""
        return redirect(f"/lessons/{key}/{slug}", msg=f"Lesson marked done ({correct}/{total} checks).{nxt}")

    # --- Comments ------------------------------------------------------------------------

    @app.post("/comments", response_class=HTMLResponse)
    async def comment_create(request: Request):
        form = await request.form()
        course, lesson, block = form.get("course", ""), form.get("lesson", ""), form.get("block", "")
        text = str(form.get("text", "")).strip()
        st = load_study(root)
        back = f"/lessons/{course}/{lesson.split(':', 1)[-1]}#{block}"
        if not text:
            return redirect(back, err="empty comment not saved")
        try:
            event = st.record("comment", course=course, lesson=lesson, block=block, text=text)
        except (EventError, RuntimeError) as e:
            return redirect(back, err=f"could not save comment: {e}")
        if request.headers.get("HX-Request"):
            st = load_study(root)
            cv = next(c for c in comment_views(st, {}) if c.event.id == event["id"])
            return templates.get_template("_comment.html").render(c=cv)
        return redirect(back, msg="Comment saved. Run /answer-comments in Claude Code to get it answered.")

    @app.post("/comments/{comment_id}/close")
    async def comment_close(request: Request, comment_id: str):
        st = load_study(root)
        e = st.state.comments.get(comment_id)
        if e is None:
            return redirect("/comments", err="no such comment")
        st.record("comment_closed", comment_id=comment_id)
        form = await request.form()
        back = form.get("back") or "/comments"
        return redirect(str(back), msg="Marked as read.")

    @app.get("/comments", response_class=HTMLResponse)
    def comments_page(request: Request):
        st = load_study(root)
        answers = load_answers(st.lib)
        cvs = comment_views(st, answers)
        for cv in cvs:
            if cv.answer:
                cv.answer_html = render_answer(st, cv.answer)
        groups = {s: [c for c in cvs if c.status == s] for s in ("answered_unread", "open", "closed")}
        return render(request, "comments.html", groups=groups, lesson_url=_lesson_url_for(st))

    # --- Items ----------------------------------------------------------------------------

    @app.get("/practice/{key}/{slug}", response_class=HTMLResponse)
    def practice_concept(request: Request, key: str, slug: str):
        st = load_study(root)
        cs = st.lib.sets.get(key)
        if cs is None:
            return redirect("/courses", err=f"no course '{key}'")
        concept_id = f"{cs.prefix}:{slug}"
        rows = []
        for it in cs.items.get(slug, []):
            card = st.progress.cards.get(it.id)
            rows.append({"item": it, "card": card, "reviews": len(st.progress.reviews.get(it.id, [])),
                         "url": _item_url(key, it.id)})
        concept = cs.concepts.get(concept_id)
        return render(request, "practice.html", rows=rows, concept=concept, key=key, slug=slug,
                      stage=st.progress.stage(concept_id), streak=st.progress.calc_streak.get(concept_id, 0),
                      mastery=mastery(concept_id, st.state, st.progress, st.items, st.now),
                      lesson_done=concept_id in st.state.lessons_done, now=dt.datetime.now(dt.timezone.utc))

    @app.get("/item/{key}/{item_id:path}", response_class=HTMLResponse)
    def item_page(request: Request, key: str, item_id: str, seed: int | None = None, next: str = ""):
        st = load_study(root)
        ref = st.items.get(item_id)
        if ref is None or ref.cs.key != key:
            return redirect("/review", err=f"no item '{item_id}'")
        rendered = render_item(ref, seed)
        ctx = views.make_context(st.lib, ref.cs)
        attempt_box = ref.item.type in ("calc", "explain", "perturb", "paper", "novel_paper", "exam_q")
        return render(
            request, "item.html", ref=ref, item=ref.item, rendered=rendered,
            prompt_html=render_body(rendered.prompt, ctx), answer_html=render_body(rendered.answer, ctx),
            rubric_html=[views.inline_md(r, ctx) for r in ref.item.rubric],
            attempt_box=attempt_box, rubric_graded=ref.item.type in sch.RUBRIC_GRADED,
            confidence_labels=CONFIDENCE_LABELS, rating_labels=RATING_LABELS,
            card=st.progress.cards.get(item_id), next=next,
            post_url=_item_url(key, item_id), source_html=views.item_sources_html(st.lib, ref),
        )

    @app.post("/item/{key}/{item_id:path}")
    async def item_submit(request: Request, key: str, item_id: str):
        form = await request.form()
        st = load_study(root)
        ref = st.items.get(item_id)
        if ref is None or ref.cs.key != key:
            return redirect("/review", err=f"no item '{item_id}'")
        item = ref.item
        try:
            confidence = int(form.get("confidence", 0))
            if confidence not in (1, 2, 3):
                raise ValueError("choose your confidence before revealing the answer")
            duration = max(0.0, float(form.get("duration_s", 0) or 0))
            fields = dict(course=key, item=item_id, confidence=confidence, duration_s=round(duration, 1),
                          item_type=item.type)
            if item.type in sch.RUBRIC_GRADED:
                hits = sorted({int(h) for h in form.getlist("rubric") if str(h).isdigit()})
                hits = [h for h in hits if 0 <= h < len(item.rubric)]
                rating = sch.rubric_rating(len(hits), len(item.rubric), confidence, duration,
                                           st.progress.median_duration(item.type))
                fields["rubric_hits"] = hits
            else:
                rating = int(form.get("rating", 0))
                if rating not in (1, 2, 3, 4):
                    raise ValueError("choose a rating")
            fields["rating"] = rating
            if item.stage:
                fields["stage"] = item.stage
            if form.get("seed"):
                fields["seed"] = int(form.get("seed"))
            st.record("review", **fields)
        except (ValueError, EventError, RuntimeError) as e:
            return redirect(_item_url(key, item_id), err=str(e))

        after = load_study(root)
        card = after.progress.cards.get(item_id)
        if card is not None:
            what = f"next review {templates.env.filters['due'](card.due)}"
        else:
            concept = item.concept
            what = f"drill stage for this concept: {after.progress.stage(concept)}"
        msg = f"Saved: {RATING_LABELS[rating]} ({what})."
        nxt = str(form.get("next") or "/review")
        return redirect(nxt if nxt.startswith("/") else "/review", msg=msg)

    # --- Review all due (temporary until the planner exists) ----------------------------------

    @app.get("/review", response_class=HTMLResponse)
    def review_page(request: Request):
        st = load_study(root)
        now = st.now
        due = due_reviews(st.progress, st.items, now)
        fresh = available_new(st.state, st.progress, st.items)
        upcoming = sorted(
            [(i, c) for i, c in st.progress.cards.items() if i in st.items and c.due > sch.to_utc(now)],
            key=lambda x: x[1].due,
        )[:10]
        return render(request, "review.html", due=due, new=[d for d in fresh if d.kind == "new"],
                      drills=[d for d in fresh if d.kind == "drill"], upcoming=upcoming,
                      items=st.items, item_url=_item_url, now=dt.datetime.now(dt.timezone.utc),
                      problems=st.problems)


def _item_url(key: str, item_id: str) -> str:
    return f"/item/{quote(key)}/{quote(item_id, safe=':/')}"


def _focus_sets(st: Study) -> list:
    """Active courses, earliest exam first: the order of the Focus page."""
    sets = [cs for cs in st.lib.sets.values() if cs.course and cs.course.status == "active"]
    sets.sort(key=lambda cs: (cs.course.exam.date is None, cs.course.exam.date or dt.date.max, cs.key))
    return sets


def _focus_lesson_urls(st: Study, only=None) -> list[str]:
    """Every written core lesson (of one course if `only` is given), in Focus page order, for 'Next focus lesson'."""
    return [r.lesson_url for cs in ([only] if only else _focus_sets(st)) if (f := views.build_focus(st.lib, cs))
            for r in f.rows if r.lesson_url]


def _lesson_url_for(st: Study):
    def url(concept_id: str, block: str = "") -> str | None:
        found = st.lib.concept(concept_id)
        if not found:
            return None
        cs, c = found
        return f"/lessons/{cs.key}/{c.slug}" + (f"#{block}" if block else "")

    return url


__all__ = ["register", "STAGES"]
