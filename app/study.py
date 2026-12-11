"""Everything the study pages need: content + replayed events + progress, plus comments.

The app replays all event logs on every request (they are small), so the state is always
exactly what the files say, also right after a Sync.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field
from pathlib import Path

from pydantic import ValidationError

from app.config import Settings, load_local, load_settings
from app.content.loader import ContentSet, Library, load_library
from app.content.models import CommentAnswerMeta
from app.items import ItemRef, all_items
from app.progress import Progress, build_progress
from app.render import render_body, split_frontmatter
from app.state.events import CommentEvent, LogProblem, State, load_state, record


@dataclass
class Study:
    root: Path
    lib: Library
    settings: Settings
    device: str | None
    state: State
    problems: list[LogProblem]
    progress: Progress
    items: dict[str, ItemRef]
    now: dt.datetime = field(default_factory=lambda: dt.datetime.now().astimezone())

    def record(self, etype: str, **fields) -> dict:
        if not self.device:
            raise RuntimeError("no device id set")
        return record(self.root / "state", self.device, etype, **fields)


def load_study(root: Path) -> Study:
    lib = load_library(root)
    try:
        settings = load_settings(root)
    except Exception:
        settings = Settings()  # bad settings.yaml: validator reports it; app keeps working
    state, problems = load_state(root / "state")
    return Study(
        root=root, lib=lib, settings=settings, device=load_local(root).device_id,
        state=state, problems=problems, progress=build_progress(state, lib, settings),
        items=all_items(lib),
    )


# --- Comments -------------------------------------------------------------------


@dataclass
class Answer:
    comment_id: str
    meta: CommentAnswerMeta
    body: str
    cs: ContentSet


def load_answers(lib: Library) -> dict[str, Answer]:
    out: dict[str, Answer] = {}
    for cs in lib.sets.values():
        d = cs.base / "answers"
        if not d.is_dir():
            continue
        for path in sorted(d.glob("*.md")):
            try:
                data, body, _, err = split_frontmatter(path.read_text(encoding="utf-8"))
                if err or data is None:
                    continue
                meta = CommentAnswerMeta.model_validate(data)
            except (OSError, ValidationError):
                continue  # the validator reports broken answer files
            out[meta.comment_id] = Answer(meta.comment_id, meta, body, cs)
    return out


@dataclass
class CommentView:
    event: CommentEvent
    status: str  # open / answered_unread / closed
    answer: Answer | None
    answer_html: str = ""


def comment_views(study: Study, answers: dict[str, Answer]) -> list[CommentView]:
    out = []
    for cid, e in study.state.comments.items():
        ans = answers.get(cid)
        out.append(CommentView(e, study.state.comment_status(cid, ans is not None), ans))
    return sorted(out, key=lambda v: v.event.ts, reverse=True)


def render_answer(study: Study, ans: Answer) -> str:
    from app.views import make_context  # local import: views imports this module's peers

    return render_body(ans.body, make_context(study.lib, ans.cs))
