# Study Companion

A local study app that turns your course PDFs (slides, readings, past exams) into a study plan with lessons, practice questions and spaced-repetition reviews. Claude Code writes the content; the app plans your sessions and tracks what you know.

This repository is an **empty shell**: the app is fully built, but it has no courses. You add your own.

**Included courses (ESE MSc Financial Economics):** `behavioural` (Advanced Behavioural Finance, FEM11076) and `empirical` (Empirical Methods in Finance) come with their concept graph, lessons, practice questions and glossary. Their source PDFs (slides, readings, exams) are **not** included, for copyright reasons. Get them from Canvas and put them in `courses/<id>/sources/` using the exact file names listed in `courses/<id>/sources_index.yaml` (subfolders `slides/`, `readings/`, `exams/`, `admin/`). The app works without them; only the "open source page" links stay empty, and the validator shows a warning until they are there.

> **Keep your copy private.** Your copy will hold your course PDFs and study history. Create it with **"Use this template" → Private** (step 5 below), not with "Fork": a fork of a public repository is public.

---

## For Claude Code: how to find your way around

Read this section first, then `CLAUDE.md` (standing rules), `docs/SPEC.md` (before touching code) and `docs/PEDAGOGY.md` (before writing content).

| Path | What it is |
|---|---|
| `CLAUDE.md` | Standing instructions: the user, the fixed stack, the engineering and content rules. |
| `docs/SPEC.md` | Architecture, every file format (course.yaml, graph, glossary, lessons, items, events), and the planner algorithm. |
| `docs/PEDAGOGY.md` | How lessons, items, exam weights and lesson depth must be written. |
| `docs/lesson-template.md` | The block structure of a lesson file. |
| `docs/BUILD_PLAN.md` | History of how the app was built. The app is complete; you do not need to run these phases. |
| `.claude/commands/` | The content compiler commands (`/ingest`, `/build-graph`, `/build-lessons`, `/build-items`, `/refresh`, `/build-mock`, `/check`, `/answer-comments`, `/assess-difficulty`). |
| `app/` | FastAPI + Jinja2 + htmx app. Routes: `main.py` (courses, uploads, sync, setup), `plan_routes.py` (home, sessions, calendar, progress, map, settings), `study_routes.py` (course pages, lessons, papers, glossary, practice, review), `exam_routes.py` (mock exams). Planner: `planner.py`. Scheduler (FSRS): `scheduler.py`. Content loading and validation: `app/content/`. Event log: `app/state/events.py`. |
| `scripts/validate.py` | Content validator. Must exit 0 after every content change. |
| `scripts/extract.py` | PDF → per-page text and PNG, into `courses/<id>/extracted/` (not committed). |
| `scripts/doctor.py` | Environment check. |
| `tests/` | `uv run pytest -q`. Tests use their own fixture courses, so they pass with no courses present. |
| `courses/<id>/` | One folder per course (empty in this shell). Created from the app's **Courses → New course** page. |
| `shared/` | Prerequisites shared between courses (`shared/graph.yaml`, `shared/glossary.yaml`), created on demand. |
| `state/events-<device>.jsonl` | Append-only study history, one file per computer. Never edit or delete events. |
| `settings.yaml` / `settings.local.yaml` | Synced settings / this computer's device name (gitignored). |

A course folder fills up like this as the commands run:

```
courses/<id>/
  course.yaml          # exam date, format, lectures, readings, signals (made in the app)
  sources/             # PDFs: slides/, readings/, exams/, notes/, admin/
  sources_index.yaml   # /ingest
  notation.yaml        # /ingest
  briefs/L<n>.md       # /ingest: compact per-lecture input for lesson writing
  graph.yaml           # /build-graph: concepts, prerequisites, exam weights
  glossary.yaml        # /build-graph: terms (shown on the Glossary page)
  lessons/*.md         # /build-lessons
  items/*.yaml         # /build-items: practice questions
  papers.md            # optional: literature digest (shown on the Papers page)
```

---

## One-time setup

### Windows (PowerShell)

1. Install Git and the GitHub CLI, then **open a new PowerShell window**:
   ```powershell
   winget install --id Git.Git -e
   winget install --id GitHub.cli -e
   ```
2. Set your git identity and log in to GitHub (choose GitHub.com, HTTPS, browser login):
   ```powershell
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   gh auth login
   ```
3. Install uv (it manages Python for you):
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
4. Install Claude Code and log in:
   ```powershell
   irm https://claude.ai/install.ps1 | iex
   claude
   ```

### Mac (Terminal)

```bash
xcode-select --install                                  # git
curl -LsSf https://astral.sh/uv/install.sh | sh         # uv
curl -fsSL https://claude.ai/install.sh | bash          # Claude Code
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"   # Homebrew
brew install gh && gh auth login                        # GitHub CLI + login
```

### 5. Make your own private copy and start it

Same commands on Windows and Mac :

```bash
cd ~/Documents
gh repo create my-study --private --clone --template tractorman46/study-companion-template
cd my-study
uv run study
```

The browser opens at `http://127.0.0.1:8765`. The first time, it asks for a **device name** (for example `laptop`); each computer you use gets its own.

From then on, start the app by double-clicking `study.bat` (Windows) or `study.command` (Mac), or with `uv run study`.

---

## Adding a course

1. In the app: **Courses → New course**. Fill in the id (a short slug like `macro`), title, exam date and exam format.
2. Upload PDFs on the course's page, or copy them into `courses/<id>/sources/`:
   - `slides/` lecture slides, named so their order is clear (`L01.pdf`, `L02.pdf`, ...)
   - `readings/` articles and chapters
   - `exams/` past exams, practice problems, solutions (the strongest signal of what matters)
   - `notes/` your own notes; put anything the professor flags as exam-relevant in `exam-hints.md`
   - `admin/` the course manual or syllabus
3. In the project folder, run `claude` and give the commands below, **one lecture per run**, preferably each in a fresh session:

```
/ingest <id>                 index all PDFs, write lecture briefs
/assess-difficulty <id>      optional: estimate how hard the course is (sets lesson depth)
/build-graph <id> 1          concepts and exam weights for lecture 1
/build-lessons <id> 1        lessons for lecture 1
/build-items <id> 1          practice questions for lecture 1
/build-items <id> exams      turn past exams into exam questions
/build-mock <id>             optional: a timed mock exam
/refresh <id>                after uploading new slides/readings/exams mid-term
/check                       what is missing, and what to run next
/answer-comments             answer questions you left on lessons
```

Each command validates, commits and pushes when it is done. Then repeat for lecture 2, 3, ...

## Daily use

1. Start the app and press **Start** on Home. Pick a length (25/50/90 min) or let it choose.
2. Work through the session: reviews of what is due, new lessons, practice.
3. Leave questions as comments on any lesson block; `/answer-comments` in Claude Code answers them.
4. Press **Sync** when you finish (it commits and pushes your progress, so a second computer stays in step).

Useful pages: **Courses** (per course: lessons by lecture, Papers, Glossary), **Focus** (the 80/20 core per course), **Progress**, **Map**, **Exams**, **Settings** (study hours per weekday, session length).

## If something breaks

Describe what you clicked and what you saw to Claude Code in plain words ("I pressed Start and got a blank page"). It fixes, runs `uv run pytest -q` and `uv run python scripts/validate.py`, commits and pushes. To check the setup yourself: `uv run python scripts/doctor.py`.
