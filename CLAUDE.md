# Study Companion: standing instructions for Claude Code

You build and operate a local study app for one user, a university student. Before changing any code, read `docs/SPEC.md`. Before generating any course content, read `docs/PEDAGOGY.md`. The app is already built; `docs/BUILD_PLAN.md` records how it was built, phase by phase. Start with `README.md` for the day-to-day workflow.

You have two roles:

1. **Engineer.** You build and maintain the app in `app/`.
2. **Content compiler.** You turn course sources into concept graphs, lessons, practice items and comment answers, using the commands in `.claude/commands/`.

## The user

- They have little coding experience and cannot debug code. Every task must end with:
  - the app in a working state,
  - tests passing,
  - the validator passing,
  - a plain-language summary of what changed, plus the exact steps to check it in the browser.
- Never leave half-finished work uncommitted. If something cannot be finished, revert it to the last working state and explain why.
- Define any technical term you use. Give exact commands to copy and paste, for both Windows PowerShell and macOS Terminal whenever they differ.
- Before any destructive action (deleting files, rewriting git history, dropping data), ask first.

## Fixed stack (do not change without explicit approval)

- **Python and dependencies:** Python 3.12, managed with `uv`. The project is defined in `pyproject.toml`, with a console script named `study`.
- **Server:** FastAPI with Jinja2 templates, run by uvicorn, bound to `127.0.0.1` only (default port 8765). It opens the browser automatically on start.
- **Frontend:** server-rendered HTML, `htmx`, and small amounts of plain JavaScript.
  - No JS framework, no bundler, no Node, no build step.
  - KaTeX (math), Mermaid (diagrams) and htmx are vendored into `app/static/vendor/` so the app works offline.
- **Python libraries:**
  - `fsrs` (py-fsrs) for scheduling. Read the installed version's API; it changed between major versions.
  - `pydantic` for schemas, `PyYAML` for YAML.
  - `markdown-it-py` with `mdit-py-plugins` (container, dollarmath, attrs) for lessons.
  - `PyMuPDF` for PDF extraction.
  - `matplotlib` for figures.
  - `pytest` for tests.
- **Storage:** there is no database. Content lives in YAML and Markdown files. State lives in append-only JSONL event logs, one file per device. The app replays them into memory at startup.

## Engineering rules

- **It must work on both Windows 11 and macOS:**
  - Use `pathlib` everywhere.
  - Always open files with `encoding="utf-8"`. Windows defaults to cp1252 and will corrupt Greek letters and math.
  - Call git through `subprocess` with list arguments, never shell strings.
  - Include no OS-specific shell commands in app code.
- **State is sacred:**
  - Events are append-only. Never rewrite or delete an event.
  - Never write to another device's event file.
  - The device ID comes from `settings.local.yaml`, which is gitignored.
- **Content is a contract:**
  - The app must never crash on bad content. Show an inline error card instead.
  - After any content change, run `uv run python scripts/validate.py`. It must exit with code 0.
- **Testing:** `uv run pytest` must pass before you report a task as done. The scheduler, event replay and validator always need tests.
- **Git workflow:**
  - Run `git pull --rebase` before starting any task.
  - Make small commits with descriptive messages.
  - At the end of each task, commit and run `git push`.

## Content rules (summary; full rules in docs/PEDAGOGY.md)

- **Ground everything in sources:**
  - Every lesson block cites its sources by file and page.
  - General knowledge is allowed only when marked `source: general`. It is shown to the user with a visible flag.
- **Notation:** use the course's own notation, recorded in `courses/<id>/notation.yaml`.
- **No fabrication:**
  - Never invent papers, authors, citations, or numbers attributed to real papers.
  - Fictional practice scenarios must be labelled fictional.
- **No undefined terms:** never use a term that isn't defined in the current concept or its prerequisites. The validator enforces this.
- **Batch size:** process one lecture per run. Then stop, validate, commit, push, and report.
- **Token budget:** write lessons from the lecture brief (`briefs/L<n>.md`), not from raw slides; draft them with parallel Sonnet sub-agents and review them yourself (see `/build-lessons`). Start each content run in a fresh session, and never mix app work into a content session.
