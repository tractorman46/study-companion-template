"""Study map: per course, how its lectures build on each other (Planner.lecture_graph), with
progress per lecture and the shared foundations each lecture needs. Rendered as Mermaid.

- Solid arrow L1 --> L3: a concept of lecture 3 builds on a concept of lecture 1.
- Dotted arrow: the next lecture in the planned order, where no prerequisite links them.
- Rounded nodes: shared foundations (background used across courses).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

from app.content.loader import SHARED
from app.planner import PlanState, Planner

CLASSES = """
classDef done fill:#d9f2df,stroke:#1d7f36,color:#1d1d1f;
classDef part fill:#fff1d6,stroke:#a14a00,color:#1d1d1f;
classDef todo fill:#eef3fb,stroke:#0071a4,color:#1d1d1f;
classDef future fill:#f2f2f4,stroke:#8e8e93,color:#3a3a3c,stroke-dasharray: 4 3;
classDef shared fill:#efe7f6,stroke:#8944ab,color:#1d1d1f;
"""


def esc(text: str) -> str:
    return text.replace('"', "#quot;").replace("<", "#lt;").replace(">", "#gt;")


@dataclass
class LectureInfo:
    n: int
    title: str
    learned: int
    total: int
    shared: list[str] = field(default_factory=list)  # shared concept titles it builds on

    @property
    def state(self) -> str:
        if self.total == 0:
            return "future"
        return "done" if self.learned == self.total else "part" if self.learned else "todo"


@dataclass
class CourseMap:
    key: str
    title: str
    order: list[int]
    lectures: dict[int, LectureInfo]
    links: list[tuple[int, int]]  # prerequisite links between lectures
    mermaid: str
    shared_with: dict[str, list[str]]  # other course title -> shared concept titles


def build_maps(planner: Planner, ps: PlanState, today: dt.date) -> list[CourseMap]:
    out = []
    users: dict[str, set[str]] = {}  # shared concept -> courses whose lectures build on it
    for cid, c in planner.concepts.items():
        key = planner.concept_set.get(cid)
        if key == SHARED or key not in planner.active:
            continue
        for p in c.prereqs:
            if planner.concept_set.get(p) == SHARED:
                users.setdefault(p, set()).add(key)
    for key in sorted(planner.active, key=lambda k: (planner.exam_date(k, today), k)):
        course = planner.active[key]
        titles = {lec.n: lec.title or "" for lec in course.lectures}
        lectures: dict[int, LectureInfo] = {}
        for n in planner.lecture_order.get(key, []):
            own = [cid for cid, c in planner.concepts.items() if planner.concept_set.get(cid) == key and c.lecture == n]
            shared = sorted({planner.concepts[p].title for cid in own for p in planner.concepts[cid].prereqs
                             if planner.concept_set.get(p) == SHARED})
            lectures[n] = LectureInfo(n, titles.get(n, ""), sum(1 for c in own if ps.learned(c)), len(own), shared)
        order = planner.lecture_order.get(key, [])
        links = sorted(planner.lecture_edges.get(key, set()))
        lines = ["flowchart LR"]
        for n in order:
            li = lectures[n]
            status = f"{li.learned}/{li.total} learned" if li.total else "not built yet"
            label = esc(f"L{n}" + (f": {li.title}" if li.title else "")) + f"<br/>{status}"
            lines.append(f'  {key}_L{n}["{label}"]:::{li.state}')
        linked = set(links)
        for a, b in links:
            lines.append(f"  {key}_L{a} --> {key}_L{b}")
        for a, b in zip(order, order[1:]):
            if (a, b) not in linked:
                lines.append(f"  {key}_L{a} -.-> {key}_L{b}")
        shared_ids = sorted({p for n in order for cid, c in planner.concepts.items()
                             if planner.concept_set.get(cid) == key and c.lecture == n
                             for p in c.prereqs if planner.concept_set.get(p) == SHARED})
        for i, p in enumerate(shared_ids):
            node = f"{key}_s{i}"
            done = "done" if ps.learned(p) else "shared"
            lines.append(f'  {node}(["{esc(planner.concepts[p].title)}"]):::{done}')
            for n in order:
                if any(planner.concept_set.get(cid) == key and c.lecture == n and p in c.prereqs
                       for cid, c in planner.concepts.items()):
                    lines.append(f"  {node} --> {key}_L{n}")
        lines.append(CLASSES.strip())
        shared_with: dict[str, list[str]] = {}
        for p in shared_ids:
            for other in sorted(users.get(p, set()) - {key}):
                shared_with.setdefault(planner.active[other].title, []).append(planner.concepts[p].title)
        out.append(CourseMap(key, course.title, order, lectures, links, "\n".join(lines), shared_with))
    return out
