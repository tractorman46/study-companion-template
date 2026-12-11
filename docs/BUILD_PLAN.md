# Build plan

Each phase ends with something you can see working in the browser. Do the phases in order, and run each one as a fresh Claude Code session.

Every phase follows the same loop:

1. Paste the phase prompt.
2. Read Claude Code's plan, and reply "go" (or ask questions).
3. Let it build.
4. Do the acceptance checks yourself.
5. If something is off, describe what you see in plain words: "I clicked X and got Y".

Claude Code fixes it, tests, commits and pushes.

---

## Phase 1: Skeleton, courses and sync

**You get:** an app that starts with a double-click, lets you manage courses and upload PDFs, and syncs between your two machines.

```
Read CLAUDE.md and docs/SPEC.md. We are doing Phase 1 of docs/BUILD_PLAN.md only.

Phase 1 scope:
- pyproject.toml with uv, the `study` console script, and study.bat / study.command launchers.
- FastAPI app bound to 127.0.0.1:8765 that opens the browser on start.
- settings.yaml (synced) + settings.local.yaml (gitignored). On first run, ask for a device name in the browser and save it.
- Course loading from courses/*/course.yaml with pydantic models (SPEC 4.1). Courses page: list, create, edit, archive, delete (type-to-confirm), and an upload form that saves PDFs into sources/<subfolder>/.
- Event log module: append + replay (SPEC 5), with tests.
- gitsync.py: pull on start, a Sync button with status (SPEC 8).
- scripts/doctor.py and a first scripts/validate.py that validates course.yaml files.
- Base layout and stylesheet with light/dark mode; vendor htmx, KaTeX and Mermaid into app/static/vendor.
- A Home page placeholder that lists courses with exam countdowns.

First, give me a short plan: the files you'll create and how I will test them. Wait for my OK. Then build, run pytest and validate.py, commit and push. Finally, tell me exactly how to start the app on Windows and on Mac, and what to click to check each feature.
```

**Acceptance checks:**

- Double-clicking `study.bat` opens the app in the browser.
- The four seeded courses appear with exam countdowns.
- Creating a test course makes its folder; deleting it removes the folder.
- Uploading a PDF puts it in the right `sources/` folder.
- Sync shows the last-synced time.
- On the Mac: clone the repo, run `uv run study`, and the same courses appear.

---

## Phase 2: Content pipeline and lesson viewer

**You get:** a real lesson compiled from your own slides, rendered with math, figures and glossary tooltips.

```
Read CLAUDE.md, docs/SPEC.md and docs/PEDAGOGY.md. We are doing Phase 2 of docs/BUILD_PLAN.md only.

Phase 2 scope:
- scripts/extract.py (SPEC 9).
- Pydantic models + loaders for notation.yaml, sources_index.yaml, graph.yaml, glossary.yaml, lessons, and shared/ (SPEC 3-4).
- validate.py extended with all checks in SPEC 9, with tests for the undefined-term lint and the cycle check.
- render.py: the markdown pipeline with ::: blocks + ids, [[glossary]] tooltips, dollarmath -> KaTeX, mermaid fences, figure paths, source links that open the PDF at a page, and the "general knowledge" badge.
- Lesson page (SPEC 7) and a per-course content status panel on the Courses page.
- The compiler commands in .claude/commands/ already exist. Review them against the SPEC and fix any inconsistencies you find; tell me what you changed.

Plan first, wait for OK, then build. When the app side is done and tested, STOP and tell me to run the compile commands myself.
```

**Then run the compiler yourself,** for one lecture only, as a quality test:

```
/ingest investments
/build-graph investments 1
/build-lessons investments 1
```

**Acceptance checks:**

- The lessons for Investments lecture 1 render, with formulas typeset properly.
- Hovering a term shows its definition.
- Source links open the PDF at the right page.
- Read one lesson critically. Was any step missing? Was any term undefined? Was anything wrong compared to the slides?

Fix the quality problems now, while there is only one lecture. Tell Claude Code what was wrong, and have it update `docs/PEDAGOGY.md` so the rule is fixed for all future content, not just this lesson.

---

## Phase 3: Items, reviews, FSRS and comments

**You get:** practice and review sessions with confidence ratings and rubrics; comments on lesson blocks.

```
Read CLAUDE.md and docs/SPEC.md. We are doing Phase 3 of docs/BUILD_PLAN.md only.

Phase 3 scope:
- Item models + loader (SPEC 4.5), with generators for calc items.
- FSRS integration per course (SPEC 6.1), including the maximum interval capped before the exam. Check the installed fsrs package API before writing code.
- Mastery computation (SPEC 6.2) and calc stage progression (SPEC 6.3), with tests.
- Item view: prompt -> confidence -> reveal -> rubric/rating -> event (SPEC 7).
- Lesson check blocks complete the lesson (lesson_done event).
- Comments: a button per lesson block, a comment event, a Comments page, and answered comments shown inline from answers/*.md.
- A temporary "Review all due" page, so this can be tested before the planner exists.
- A test that replaying the merged event logs of two simulated devices gives identical state.

Plan first, wait for OK, then build, test, commit, push, and tell me how to check it.
```

**Then run:** `/build-items investments 1`

**Acceptance checks:**

- You can answer items, and the confidence step appears before the reveal.
- After restarting the app, the due counts are unchanged.
- A comment saved on a block appears on the Comments page.
- Run `/answer-comments` in Claude Code. The answer then appears under the block.

---

## Phase 4: Planner, Next button, session runner and calendar

**You get:** the core product. Open the app, press Start, follow the session.

```
Read CLAUDE.md and docs/SPEC.md. We are doing Phase 4 of docs/BUILD_PLAN.md only.

Phase 4 scope:
- planner.py implementing SPEC 6.4 exactly: pressure (EDF, no content dropped), candidates, scoring, session builder, final mode, and a reason string per step. Heavy unit tests with fixture courses (include an infeasible-workload case that keeps all content, and a final-mode case).
- Home page = Next session card (SPEC 7) with a 25/50/90 override.
- Session runner chaining lesson / review / drill steps, with skip-with-reason and an end summary.
- Diagnostic quiz for shared prerequisites before a course's first lesson.
- Calendar page with the 14-day forecast and the .ics export.
- Settings page for availability, session length, lenience and final mode days.

Plan first, wait for OK, then build, test, commit, push, and tell me how to check it.
```

**Acceptance checks:**

- Home shows one session, with a reason for every step.
- Completing the session changes what the next one recommends.
- Setting a weekday's availability to 0 moves work to other days in the calendar.
- Each reason makes sense to you. If one doesn't, tell Claude Code which one and why.

---

## Phase 5: Close the loop

These are smaller tasks. Run each as its own session, in any order.

- **Concept map page** (SPEC 7): Mermaid graph coloured by mastery.
- **Exam simulation mode:** timed `exam_q` sets, with self-grading against model answers. Convert the Corporate Finance practice problems and practice exams via `/build-items corpfin exams`.
- **Stats page:** calibration (confidence vs. correctness), time per course, and review backlog.
- **Gap repair:** when `/answer-comments` finds a comment that reveals a missing prerequisite, it adds the concept and lesson and re-links the graph. Verify that this happens.
- **Optional:** start the app at login (Windows Task Scheduler or macOS launchd), and phone access via Tailscale.

---

## Ongoing routine (after the build)

- **New slides, readings or exams:** upload them on the Courses page (or drop them in `sources/<folder>/`). In Claude Code, run `/refresh <course>`. It ingests the new files, builds the graph and lessons for new lectures, revises lessons that were waiting for a reading, and updates exam weights. Run it again if it reports work left over. Then press Sync in the app.
- **Professor says something is exam-relevant:** add a line to `sources/notes/exam-hints.md`. The next `/build-graph` run picks it up as a signal and reweights concepts.
- **After lessons with comments:** run `/answer-comments`.
- **Switching machines:** press Sync before leaving and again after arriving. Compile content on one machine at a time.
