# Study Companion: specification

## 1. Purpose and the one design principle

The app removes the decision cost from studying. The user opens it, presses **Start**, and is walked through a session designed for them. Every other feature exists to make that one recommendation good.

Design consequences:

- **The home screen is a single instruction, not a dashboard.** It shows the next session: its length, its steps, and a one-line reason for each step. Statistics live on secondary pages.
- **The planner is deterministic and explainable.** Every recommended step carries a short reason, such as "Due review window closes tomorrow", "Weight 3, unlocks 4 concepts" or "Exam in 9 days, pressure 1.3". The user doesn't have to think, but can verify.
- **The plan is recomputed on every load and never stored as an obligation.** If the user skips a day, nothing piles up as plan debt. The next plan simply reflects reality.

## 2. Architecture

The system is built in three layers.

- **Content layer** (git-synced, written only by Claude Code): concept graphs, lessons, items, glossary, notation, figures, and comment answers.
- **State layer** (git-synced, written only by the app): append-only JSONL events, one file per device.
- **App layer** (code): reads content, replays state, computes mastery and the plan, and renders the UI.

At runtime the app never calls an AI. Comments the user writes in the app become events. Claude Code answers them on its next `/answer-comments` run by writing answer files into the content layer.

### Why per-device event logs

Two devices never write the same state file, so git can never produce a merge conflict on state. The current state is a pure function of the merged event history: sort all events by `(ts, id)` and replay them. FSRS scheduling is deterministic given the review history, so replay always reproduces the same card states.

## 3. Repository layout

```
study-companion/
  CLAUDE.md
  pyproject.toml
  settings.yaml                 # synced: availability, session length, lenience, retention, course difficulty
  settings.local.yaml           # GITIGNORED: device_id
  study.bat / study.command     # double-click launchers (Windows / macOS)
  app/
    main.py                     # FastAPI app and the `study` console entry point
    config.py                   # settings loading
    content/                    # loaders and pydantic models for course content
    state/                      # event log: append and replay
    mastery.py                  # concept mastery from FSRS state
    planner.py                  # candidate generation, scoring, session builder
    render.py                   # markdown pipeline for lessons (blocks, glossary, math)
    gitsync.py                  # pull/commit/push wrapper used by the Sync button
    templates/  static/  static/vendor/
  scripts/
    extract.py                  # PDF -> page PNGs + text + manifest
    validate.py                 # content validator (exit code 0 = OK)
    doctor.py                   # environment and sync health check
  shared/                       # cross-course prerequisite concepts (prefix "shared:")
    graph.yaml  glossary.yaml  lessons/  items/
  courses/<course-id>/
    course.yaml                 # metadata, exam info, signals, readings
    notation.yaml               # symbol -> meaning, as the course uses it
    sources/{slides,readings,exams,notes,admin}/   # user-provided PDFs and notes
    extracted/                  # GITIGNORED: regenerable page images and text
    sources_index.yaml          # per-file: type, lecture, page->topic map
    briefs/L<n>.md              # compact per-lecture digest of slides, formulas and exam questions (written by /ingest; the only input /build-lessons reads)
    graph.yaml                  # concepts and prerequisites
    glossary.yaml
    lessons/<concept-slug>.md
    items/<concept-slug>.yaml
    figures/<name>.png  figures/src/<name>.py    # every figure has its generating script
    answers/<comment-id>.md     # Claude Code's answers to user comments
  state/
    events-<device_id>.jsonl
  tests/
```

Course folder names are short slugs (`corpfin`, `investments`, `banking`, `crypto`). Concept IDs are namespaced as `<prefix>:<slug>`. The prefix is set in `course.yaml`; `shared:` is reserved for cross-course prerequisites.

## 4. Content schemas

Each schema below is defined as a pydantic model, and `validate.py` uses the same models.

### 4.1 course.yaml

The seeded files in `courses/*/course.yaml` show the full shape. The fields are:

- **Identity:** `id`, `prefix`, `code`, `title`, `lecturer`.
- **`status`:** `active`, `archived` or `done`.
- **`exam`:**
  - `date` (ISO date or null),
  - `format`,
  - `closed_book`,
  - `formula_sheet`: if true, don't create recall items for formulas on the sheet,
  - `resit_date`.
- **`recordings`:** `yes`, `no` or `unknown`.
- **`task_mix`:** relative emphasis of item types. This guides item generation and drill selection.
- **`spine`:** an optional one-line organizing idea for the course.
- **`signals`:** explicit exam-relevance evidence. Each signal has `id`, `source`, `text` and `weight` (high/medium/low).
- **`readings`:** a list of `{ref, scope, status: required|recommended|background, lecture, file}`. `file` is the path under `sources/` once the user has uploaded the reading; `/ingest` sets it. A reading without `file` is not available yet.
- **`lectures`:** the full schedule, including lectures whose slides are not uploaded yet: `{n, date, title}`. Taken from the course manual or primer. It lets the app show future lectures and lets the planner reserve time for material that has not arrived (see 10).
- **`difficulty_estimate`** (optional): `{level: 1-5, reason, assessed}`, Claude's assessment from `/assess-difficulty`, agreed with the user. The user's own `course_difficulty` in `settings.yaml` overrides it (6.4 Step 0).

### 4.2 graph.yaml

```yaml
concepts:
  - id: inv:sdf-basic-pricing
    title: Basic pricing equation p = E[m x]
    kind: model            # definition | mechanism | model | method | paper | calculation
    prereqs: [shared:expectation, shared:covariance, inv:marginal-utility]
    exam_weight: 3         # 1 low, 2 medium, 3 high
    weight_reason: "Primer wk2: grasp the SDF and its factors; revisited in nearly every lecture"
    signals: [inv-s02]
    lecture: 1
    sources: [{file: slides/L01.pdf, pages: [15, 16]}]
    est_minutes: 25        # lesson time incl. checks
    task_types: [explain, perturb, recall]
    diagnostic: false      # true = candidate for the "already known?" quiz (assumed background)
```

Whether the user actually knows a concept comes only from `diagnostic` events (SPEC 5), never from this file.

Source files are paths relative to the course's `sources/` folder. In `shared/` content, prefix the course id: `investments/slides/L01.pdf`. `pages` may be a list (`[15, 16]`) or a string (`"15-17, 20"`).

Constraints enforced by the validator:

- Prerequisites must exist.
- The graph must be acyclic.
- Every concept must have at least one source, unless `kind: definition` and it lives in `shared`.
- The exam weight must be justified by either `signals` or a non-empty `weight_reason`.

### 4.3 glossary.yaml

```yaml
- id: sdf
  term: Stochastic discount factor
  short: "The random variable m that converts future payoffs into today's price via p = E[m x]."
  introduced_in: inv:sdf-basic-pricing
```

### 4.4 Lessons (Markdown)

Each lesson has YAML frontmatter and is built from `:::` container blocks, each with a stable block ID. Comments anchor to block IDs, so IDs must never change once published. When content is rewritten, keep the same ID.

````markdown
---
concept: inv:sdf-basic-pricing
title: Why prices are expected discounted payoffs
est_minutes: 25
---
:::: pretest {#b-pre}
Before reading: an asset pays off exactly when you are already rich. Should it be cheap or expensive? Commit to an answer.

::: answer
Cheap ...
:::
::::

::: intuition {#b-int src="slides/L01.pdf:15-16; readings/Cochrane2005.pdf:5"}
... uses [[sdf|stochastic discount factor]] ...
:::

:::: formal {#b-formal src="slides/L01.pdf:17" examined=no}
[definition] ... $p = E[m x]$ ...

::: why
Why this step is valid ...
:::
::::
````

**Frontmatter.** `concept`, `title`, `est_minutes`, plus:

- `pending_sources`: list of reading `ref`s (exactly as in `course.yaml`) that were assigned to this concept but not available when the lesson was written. The lesson page shows a notice; once a listed reading has a `file`, the validator warns and `/refresh` revises the lesson.
- `revised` (date) and `revision_note` (one line): set whenever a published lesson is substantively revised. The lesson page shows "Updated <date>: <note>" so the user knows to reread it.

**Block header.** `::: <type> {#<id> key=value ...} Optional title`. Attributes:

- `#id` (required, unique within the lesson, never changed once published).
- `src="file:pages; file:pages"`: the sources of this block. Files are relative to `sources/` (prefixed with the course id in `shared/`). Pages are `15`, `15-17` or `15-17, 20`.
- `source=general`: the block is written from general knowledge (shows the badge).
- `examined=no`: shows "for understanding, not reproduction" (e.g. derivations the course does not examine).

`intuition`, `visual`, `formal`, `worked` and `breaks` blocks must have `src` or `source=general`. `pretest`, `check`, `exam`, `summary` and `sources` may omit it.

**Inner blocks.** Only these may sit inside a lesson block:

- `::: answer`: the answer to a pretest or check question. Hidden until the user commits (pretest) or clicks Show answer (check).
- `::: why Optional title`: a "Why is this step valid?" toggle (worked, formal).
- `::: note Optional title`: a collapsible note, e.g. a technique explained inline.

A block that contains inner blocks must open and close with four colons (`::::`), because `:::` would close it early. Nothing may appear outside a block except blank lines.

**Money.** Write amounts as `EUR 5` or `€5`. `$` is reserved for math. (A lone `$5` stays text, but `$5 and $10` style pairs are easy to get wrong.)

Block types and their rendering:

- **pretest:** an attempt box; the answer is revealed only after the user commits.
- **intuition:** prose.
- **visual:** a figure or Mermaid diagram with a caption.
- **formal:** the derivation. Every step is annotated with its type: [definition], [identity], [assumption] or [economics].
- **worked:** a worked example, with "why is this step valid?" self-explanation toggles.
- **breaks:** where the model or analogy breaks, and what happens when each assumption fails.
- **connections:** how the concept is used later in the course and in the readings, and the common mistakes and exam traps around it (including the lecturer's "silliest errors").
- **check:** 2–4 retrieval questions answered inline. Completing them marks the lesson done.
- **exam:** the exam relevance of this concept, citing signal IDs.
- **summary:** a short recap.
- **sources:** optional extra notes on sources. The lesson page always lists, under each block and in a combined list at the end, every cited file and page, each linking to the PDF opened at that page (`/sources/<course>/<path>#page=N`).

Rendering rules:

- `[[term-id]]` and `[[term-id|display]]` render as hover/tap tooltips showing the glossary `short` definition, linking to the lesson where the term was introduced.
- Math is written as `$...$` and `$$...$$`, parsed by the dollarmath plugin and rendered by KaTeX.
- Mermaid diagrams go in ```mermaid fences.
- Images are referenced as `figures/<name>.png`.
- Any block tagged `{#id source=general}` shows a small "not from course sources" badge.

### 4.5 Items (YAML, one file per concept)

```yaml
- id: inv:sdf-basic-pricing/03
  type: perturb          # recall | explain | perturb | calc | paper | novel_paper | exam_q
  prompt: "Consumption becomes more volatile while E[x] is unchanged. What happens to the price of an asset whose payoff is high in bad times? Why?"
  answer: "..."
  rubric: ["m is high in bad times", "cov(m, x) > 0 raises price", "expected return falls: insurance-like asset"]
  sources: [{file: slides/L02.pdf, pages: [8]}]
  difficulty: 2          # 1-3
  # calc only:
  stage: worked          # worked | faded | solo
  generator: figures/src/gen_m2.py   # optional: produces fresh numbers + answer each time
  # exam_q only:
  minutes: 15
  origin: "practice exam 2024 Q3"
  # novel_paper only:
  fictional: true        # required: the study described is invented
```

Item ids are `<concept id>/<suffix>` and the file is `items/<concept slug>.yaml`. `explain`, `perturb`, `paper` and `novel_paper` items need a `rubric`; `calc` items need a `stage`; `exam_q` items need an `origin`.

**Generators** are Python files (path relative to the course folder) defining `generate(rng)`, where `rng` is a seeded `random.Random`. They return `{"prompt_vars": {...}, "answer": ...}`; the prompt and answer use `{{name}}` placeholders (double braces, so LaTeX braces are untouched) filled from `prompt_vars`, and `{{answer}}` is the generated answer. The seed of each attempt is stored in its review event. No other randomness, files or network. Generator scripts live in the course folder, e.g. `items/gen/<name>.py`.

**Scheduling details** (Phase 3): an item becomes an FSRS card at its first review. Worked and faded calc items are drills and never become cards; two consecutive attempts rated Good or better at the concept's current stage move it to the next stage (6.3). Review events also store `item_type` and, for calc items, `stage`, so later content edits do not rewrite history. FSRS runs without fuzzing and without learning steps (a lapse is retried after 10 minutes), so every device replays identical card states.

How each item type works:

- **recall:** facts that must be memorized: definitions, which factors belong to which model, key paper findings at the qualitative level. Skip formulas that appear on a provided formula sheet.
- **explain:** reproduce a mechanism from scratch. The user grades themselves against the rubric.
- **perturb:** "what happens to X when Y changes, and why". This is comparative statics.
- **calc:** numeric problems. Each concept progresses worked → faded → solo (see 6.3).
- **paper:** a full dissection: research question, data and method, main result, mechanism, critique, links to course concepts. Graded against a rubric.
- **novel_paper:** interpret a fictional, clearly labelled study description using course frameworks. This trains Banking's "unseen paper" exam questions.
- **exam_q:** a practice or past exam question, done timed in exam simulation.

### 4.6 notation.yaml

One entry per symbol, as the lecture slides use it:

```yaml
- symbol: "m"                  # LaTeX, without dollar signs
  meaning: stochastic discount factor
  first: {file: slides/L01.pdf, page: 15}
  aliases:                      # other symbols for the same thing in readings
    - {symbol: "M", source: "Cochrane (2005) ch.1"}
  note: "optional remark, e.g. a sign convention"
```

### 4.7 sources_index.yaml

One entry per source file (the file path relative to `sources/`):

```yaml
- file: slides/L01.pdf
  type: slides                 # slides | reading | exam | notes | admin
  title: "Lecture 1: Mean-variance analysis"
  lecture: 1
  sha256: "..."                # from extracted/<stem>/manifest.json at indexing time
  page_count: 35
  pages: {1: Title, 2-5: "Risk and return refresher", 6: "Utility functions"}
  # exams only:
  solutions_included: true
  questions:
    - {id: Q1, pages: [2], topic: "CAPM required return", solution_pages: [6]}
```

A file counts as "indexed" on the Courses page when it has an entry here.

### 4.8 Comment answers

`answers/<comment-id>.md`, written by `/answer-comments`:

```markdown
---
comment_id: 3f2a...           # equals the file name and an existing comment event id
lesson: inv:sdf-basic-pricing
block: b-int
answered_at: 2026-10-05
action: answered               # answered | lesson_improved | prerequisite_added
---
The answer, in lesson style.
```

### 4.9 focus.yaml (core 80/20 lessons)

Optional, one per course: the few lessons expected to earn about 80% of the exam points, judged from past papers and practice questions (and, for topics no paper covers, from the exam signals and the topic's difficulty).

```yaml
assessed: 2026-10-11
basis: "From three past exams: ... (how the selection was made)"
core:
  - id: inv:lpm
    reason: "Every exam has an LPM order-2 calculation: Jul 2016 Q14 (5 pts), ..."
```

The validator requires every `id` to be a concept of that course, listed once, and warns when a core concept has no lesson yet. The course page marks core lessons (with a filter, `?core=1`), and the **Focus** page lists them for all active courses.

### 4.10 papers.md (literature digest)

Optional, one per course: every reading-list paper grouped by lecture (`## Lecture n: title`), each as `### Authors (year): title` with a `[Lesson](/lessons/<course>/<slug>)` link, question, data and method, main findings with key numbers, mechanism, critique, links and sources, plus an "Also cited on the slides" list per lecture. Plain Markdown with `$...$` math, written from the lessons and briefs (never new claims). The course page links to it at `/c/<course>/papers`, which adds one jump link per lecture. The validator checks that the math parses and every lesson link points to an existing lesson. Update it when a paper lesson is revised.

## 5. State: events

Events are stored one JSON object per line in `state/events-<device>.jsonl`. They are only ever appended. Every event has the common fields `id` (uuid4), `ts` (ISO 8601 with timezone offset), `device` and `type`.

| type | additional fields |
|---|---|
| `review` | `course, item, rating (1-4), confidence (1-3), duration_s, rubric_hits (list[int]?)` |
| `lesson_done` | `course, concept, check_correct, check_total, duration_s` |
| `diagnostic` | `concept, known (bool)`: marks shared or prerequisite concepts as already known |
| `comment` | `course, lesson (concept id), block, text` |
| `comment_closed` | `comment_id`: the user dismisses a comment after reading the answer |
| `session_start` / `session_end` | `session_id, planned_steps, completed_steps, skipped (list with reasons)` |
| `skip` | `course, target, reason (too_hard / not_now / irrelevant)`. `irrelevant` lowers the planner score for that target. |

Replay rules:

- Sort all events from all files by `(ts, id)`.
- Apply reviews with `review_datetime = ts`.
- A comment is open if no `answers/<comment-id>.md` exists. It is answered-unread if the answer exists but there is no `comment_closed` event.

## 6. Learning engine

### 6.1 FSRS configuration

- Each course has its own scheduler.
- `desired_retention` defaults to 0.90 and rises to 0.95 during final mode (see 6.4).
- While a course is active, `maximum_interval = max(1, days_to_exam - 1)`, so no review is ever scheduled after the exam.
- Self-grading maps to ratings as follows:
  - **recall:** the user picks Again, Hard, Good or Easy directly.
  - **explain, perturb, paper:** ticked rubric fraction f. Below 0.5 is Again; 0.5 to under 1 is Hard; all points ticked is Good. All points ticked plus confidence 3 plus a duration under the median is Easy.
- Confidence (1–3) is collected before the answer is revealed. Calibration is the gap between confidence and correctness. A concept with repeated high-confidence misses gets a planner boost and is shown as "overconfident" in stats.

### 6.2 Mastery

For concept k, mastery m_k is in [0, 1]:

- If the lesson isn't done and there is no `diagnostic known=true` event, m_k = 0.
- Otherwise, m_k is the mean FSRS retrievability, as of now, over k's introduced items. A concept known via diagnostic starts at 0.8 and is maintained by light reviews of its items.
- For calc concepts, m_k is additionally multiplied by a stage factor: worked 0.4, faded 0.7, solo 1.0.

### 6.3 Calc progression (expertise reversal)

A calc concept moves to the next stage after two consecutive successful attempts (rating ≥ Good) at its current stage. Only solo-stage calc items enter FSRS. At the worked and faded stages, the planner schedules them as drills. Rationale: worked examples help novices, but the benefit reverses once the learner is competent.

### 6.4 Planner

**Inputs:**

- active courses,
- the graphs,
- mastery,
- FSRS due dates,
- `settings.yaml` (availability minutes per weekday, default session length, `lenience_days`, `final_mode_days`, `course_difficulty`),
- each course's `difficulty_estimate` in `course.yaml`,
- today's date.

**Step 0: course difficulty and pace.** Each course has a level 1–5: the user's `course_difficulty` in `settings.yaml`, else Claude's `difficulty_estimate.level` in `course.yaml` (written by `/assess-difficulty` after the user agreed), else 3. Its factor is x0.7, x0.85, x1, x1.25 or x1.5.

- Lesson minutes (and future-lecture placeholders) of a course are multiplied by the course's **multiplier**. Once the course has 2+ timed lessons, the multiplier is its own measured pace (actual / estimated minutes, clamped 0.4–2.25), which already reflects its difficulty. Before that, it is the difficulty factor times the user's general speed: actual / difficulty-adjusted estimated minutes over all timed lessons (clamped 0.4–1.5).
- Drill minutes are always multiplied by the difficulty factor (drill time is not measured).
- Through `W_c` this raises a harder course's pressure, so it gets more sessions and gets priority earlier relative to its exam. Home lists each rated course's level and multiplier.

**Step 1: pressure per course, earliest deadline first.**

1. Compute `W_c`, the remaining work in minutes for course c (`Planner.workload`): the sum of `est_minutes` over unlearned concepts, plus about 10 minutes of drill time for each concept with m_k < 0.8 that has (or, for weight 2-3 concepts whose questions are not written yet, will get) problems, plus reviews until the exam (each question about log(1 + days left / interval) / log 2.5 more times; questions not introduced or not written yet, 3 per concept at 1.5 min, start half-way to the exam), plus exam preparation (practice exams and problems: `exam_prep_hours`, else 3 h per practice paper on file, 2 to 3, plus 3 h; none when `exam_prep_days` is 0), **plus a placeholder for material that has not arrived yet**: for each lecture in `course.yaml` `lectures` that has no concepts, add the average built minutes per lecture of that course (or 180 minutes if none are built), and the drills and reviews of its expected concepts (the course's average per built lecture, else 6). Without this, pressure looks low early in the term and drops the course down the priority list. Placeholder work can only be scheduled from the lecture's date onward.
2. Compute `A(D)`, the available minutes from today up to date D, from the availability settings.
3. Compute pressure as the course's own work over the time left until its exam, and, separately, the cumulative load of all courses whose exam falls on or before this one:

   pressure_c = W_c / A(exam_c)
   load_c     = (Σ W_c' over all courses with exam_c' ≤ exam_c) / A(exam_c)

   Courses with the same exam date share one load. Only pressure sets priority; load is a feasibility check. (Changed 2026-10-10: priority used to use the cumulative load, which made the course with the latest exam always look the most urgent, since it inherits every earlier course's work.)

4. Pressure only sets priority and course balance. **Nothing is ever dropped or shortened**: the user covers all content (decided 2026-10-05; the workload is an estimate and the user's real pace can beat it). If load_c > 1, Home says the estimate exceeds the study time and suggests adding time on Settings.

**Step 2: candidates.**

- **review:** due items whose lenience window `[due, due + lenience_days]` has started. An item's urgency rises as the end of its window approaches.
- **learn(k):** frontier concepts, meaning all prerequisites are mastered (m ≥ 0.6) or known. A prerequisite without any questions only needs its lesson done (its mastery cannot rise through reviews).
- **drill(k):** learned concepts that have calc, perturb or paper items, with m_k < 0.8.
- **exam_sim(c):** offered when days_to_exam ≤ `final_mode_days` and the course has `exam_q` items.
- **diagnostic:** before a course's first lesson, a 10-minute quiz on unknown `shared:` prerequisites. Passing marks them known.

**Step 3: scoring.**

```
base(k)  = (exam_weight_k / 3) * (1 - m_k) * (1 + pressure_c)
learn    = base * (1 + 0.2 * ln(1 + downstream_count_k)) * signal_boost
drill    = base * 0.9 * overconfidence_boost
exam_sim = (1 + pressure_c) * 1.5   # final mode only
```

`skip(reason=irrelevant)` events multiply a target's score by 0.5.

**Step 4: session builder.** The session length L is the smaller of the default session length and today's remaining availability; the user can override it with 25, 50 or 90 minutes. Fill the session in this order:

1. **Warm-up reviews,** up to 25% of L (up to 40% if the backlog is above 2 days' worth). Interleave items across courses and types.
2. **Main block:** a block of learn tasks from one course (full lessons with pretest and checks), up to 60% of the time left. If no learn task fits, the highest-scoring drill instead.
   - **Course balance:** each course's fair share of study time is its remaining work `W_c` over the time until its own exam, normalised over all courses. A course's deficit is share x (minutes studied over the last 7 days + this session) minus the minutes it actually got. The block goes to the course with the largest deficit (ties: earliest exam, then id). If that course has no lesson ready because its next lessons wait on a weak prerequisite, it gets a drill instead (drilling is what unblocks them), and the rest of the session goes to lesson blocks of other courses.
   - **Lecture order:** inside the block, lessons follow the course's lecture graph: lecture a comes before lecture b when a concept of b builds (directly or through other concepts) on a concept of a; lecture number breaks ties and a cycle falls back to number order. Concepts without a lecture (shared foundations, background) come just before the earliest lecture that needs them. Among lessons of the same lecture: prerequisites first (the frontier rule), then score. After each chosen lesson the frontier is recomputed as if it were done, so a concept can follow its prerequisite in the same session.
3. **Drill block:** interleave items from 2–3 learned concepts of the same course, mixing calc and perturb.
4. **More blocks** while time remains (at most 3 blocks per session): the course with the largest deficit among those not in the session yet (interleaving), else the same course again, each in lecture order.
5. **Close:** 2–3 retrieval prompts on the first block's lessons. These come from their items and introduce them as new FSRS cards.

In **final mode** (days_to_exam ≤ `final_mode_days`, default 4):

- The main block is an exam_sim or the weakest weight-3 drills.
- New lessons of every weight are still introduced (everything is covered).
- Desired retention is raised to 0.95.

Each step's output carries: type, target, estimated minutes, and a reason string.

**Implementation decisions (Phase 4)** where the steps above leave room:

- `signal_boost` = 1.2 if the concept cites a high-weight signal, 1.1 if medium, else 1.0. `overconfidence_boost` = 1 + 0.2 per review in the last 30 days with confidence 3 and rating Again, at most 1.6.
- Backlog "above 2 days' worth" = due review minutes > 2 × 25% of the default session. Item minutes: recall 1, explain/perturb/calc 3, paper 6, exam_q its `minutes`.
- A course without an exam date is planned as if its exam were 60 days away. `A(D)` counts today's remaining minutes (availability minus minutes already recorded today) plus full weekdays up to, not including, D.
- No triage: every concept keeps its full lesson whatever the pressure. If pressure is above 1, Home says so.
- Pace: see Step 0 (per course, after 2+ timed lessons in that course; otherwise difficulty x general speed). Home shows it.
- The calendar reserves time, in a "Reserved" column: for material that cannot be planned yet (lectures without concepts, concepts without lessons, drills and reviews of questions not written yet) before each exam, in exam order; and for exam preparation, spread evenly over the last `exam_prep_days` before each exam (prep first on those days). What does not fit before an exam is reported as a shortfall.
- Shared concepts count toward the earliest-exam course that needs them. Future lectures (no concepts yet) add the course's average minutes per built lecture (180 if none); the schedule falls back to the lecture numbers on the reading list.
- A learn task needs a lesson file; concepts without one are reported ("N concepts still need lessons").
- The diagnostic step appears before a course's first lesson, and whenever unchecked background concepts (`diagnostic: true`, no diagnostic event yet) block one of the course's lessons. The rest of that session is planned as if they turn out known. "Recap please" records `known: false` and the concept is scheduled as a lesson.
- Recall/explain items of learned concepts that were never reviewed (e.g. a lesson finished outside a session) join the warm-up as "new from lessons you finished", within the warm-up budget.
- A started session is fixed: its steps are stored in `session_start.planned_steps`; progress is read from later review, lesson_done, diagnostic and skip events (skips carry `session_id` and `step`).

**Step 5: forecast.** For the calendar, simulate the days through the last exam (at least 14, at most 60), assuming every planned session is completed with Good ratings. Show the expected minutes per day and the main targets for each day. The forecast is recomputed on every view.

## 7. UI

Pages:

- **Home:** one card showing "Next session · 50 min" with its steps, reasons and a large Start button. Below it, a compact row per course: exam countdown, progress (learned / total concepts, weight-adjusted), and a notice if the estimated work exceeds the study time. Also a Sync button and a badge for answered comments.
- **Session runner:** shows one step at a time with a timer, and links each step's content (lesson, review or drill) into a single flow.
  - Every step has Skip with a reason.
  - A Start / Next step button (`/session/<id>/next`) opens the current step directly. Finishing a lesson ("Done · next step"), an item or the diagnostic goes straight on to the next step; the overview is shown only when nothing is left to open.
  - At the end, a summary: what was done, and what changed (concepts learned, items introduced).
- **Lesson view:** blocks rendered in order.
  - Each block has a comment button. The comment box saves a `comment` event.
  - Answered comments appear inline under their block, visually distinct.
  - Glossary terms show tooltips. Source links open the PDF at the cited page.
- **Item view:**
  1. The prompt is shown, with the attempt hidden for calc, explain and perturb items.
  2. The user sets confidence (1–3).
  3. The answer is revealed, along with rubric checkboxes.
  4. The rating is computed and submitted.
  - Calc items with a generator get fresh numbers on each attempt.
- **Courses:** list, create, edit, archive and delete.
  - **Create** writes `course.yaml` and the folder skeleton.
  - **Delete** requires typing the course name.
  - An **upload** form saves PDFs into `sources/<subfolder>/`.
  - Each course shows "Content status": which sources are ingested, how many concepts exist, how many have lessons and items, and any validator errors.
- **Focus:** per active course, earliest exam first, the core (80/20) lessons from `focus.yaml` in lecture order, each with its exam evidence, done / to do, and their share of the lesson time. Lessons opened from here (`?focus=1`) show "Focus lesson n of N", a **Done · next focus lesson →** button and a skip link that walk every core lesson in this order across courses, ending back on the Focus page.
- **Comments:** open, answered-unread and closed comments.
- **Progress:** one card per course, recomputed on every view (`app/dashboard.py`):
  - lesson material learned (time-weighted, unbuilt lectures included), with a marker where a steady pace from the first study day to the start of exam prep would be today;
  - remaining work in hours: lessons ready, lessons not written yet / lectures not built, drills (10 min x difficulty per concept below 80%), reviews until the exam (each question about log(1 + days/interval) / log 2.5 more times), and practice exams and problems;
  - exam prep: the last `exam_prep_days` (default 3) before each exam; hours from `exam_prep_hours` in settings, else 3 h per practice paper on file (2 to 3) plus 3 h of problems;
  - pace: minutes per study day needed until exam prep starts and during it, the user's pace over the last 7 days with the projected finish date, and how much the planner's forecast (run up to the exam) schedules;
  - an all-courses table, earliest exam first: cumulative work due by each exam against the time available until it.
- **Calendar:** the forecast from 6.4, step 5, through the last exam. A button exports `exports/plan.ics` (gitignored) for importing into a normal calendar.
- **Map:** per course, a Mermaid graph of its lectures (`app/lecture_map.py`): solid arrows for prerequisite links between lectures, dotted arrows for the next lecture in the planned order, rounded nodes for the shared foundations each lecture needs; nodes coloured done / started / ready / not built, with "learned / total" per lecture. Below it: the planned lecture order and the background shared with other courses.
- **Concept map** (Phase 5): a Mermaid graph per course, with nodes coloured by mastery and weight-3 nodes outlined.
- **Settings:** weekly availability in minutes per weekday, default session length, lenience days, final mode days.

Style:

- Optimize for long reading: a comfortable measure (~70ch), generous line height, and a clear block hierarchy.
- Light and dark mode via CSS variables.
- One stylesheet, no CSS framework.
- Visual block types get distinct but quiet styling, so the lesson structure is visible at a glance.

## 8. Sync

`gitsync.py` provides:

- **`pull()`:** runs `git pull --rebase`. It is called automatically at app start; if it fails, the app shows a warning banner and continues.
- **`sync()`:** commits all changes with the message `sync <device> <timestamp>`, then pulls with rebase, then pushes.
- The UI has a Sync button with status: last synced time, and whether there are unpushed commits.
- Rule for the user, shown in the doctor output: run content compiles on one machine at a time, and pull before compiling. Under that rule, state can never conflict and content conflicts can only arise from compiling on both machines without syncing.

## 9. Scripts

- **`extract.py <course> [file]`:**
  - Renders each PDF page to PNG (150 dpi) and extracts its text into `extracted/<file-stem>/`.
  - Writes a `manifest.json` that flags pages for image reading, with a reason per page: `low_text` (little text on a page with graphics), `math` (many math/Greek glyphs), `garbled` (replacement or private-use characters, typical of LaTeX fonts), `scanned` (the page is one big image; its text is OCR and formulas in it are unreliable).
  - Is idempotent: it skips files whose hash is unchanged. `--force` redoes everything.
  - `extracted/` is not synced, so each computer extracts for itself; the compile commands run it first.
- **`validate.py`:** pydantic schema checks for all content, plus:
  - prerequisite existence and acyclicity,
  - glossary references resolve,
  - the undefined-term lint (every `[[term]]` used in a lesson must be introduced in that concept or in its transitive prerequisites),
  - every block has sources, or is marked general,
  - block IDs are unique per lesson,
  - item answers are present, and rubric items have rubrics,
  - generators run and return `{prompt_vars, answer}`,
  - figures exist and each has a source script,
  - comment answer files reference existing comments,
  - also: concept ids carry their course's prefix, cited signal ids exist in `course.yaml`, cited files exist and cited pages are within the PDF, shared concepts never depend on course concepts, and lesson block structure (ids present, no unknown block types, nothing outside blocks).

  It prints a summary table and exits non-zero on any error. Warnings (e.g. a lesson without a pretest) do not fail it.
- **`doctor.py`:** checks the uv and Python versions, git remote, unpushed commits, commits behind the remote, the device ID, validator status, and the last event timestamp per device file.

## 10. Content that arrives over time

Slides and readings are uploaded during the term, so content is always built against an incomplete source set. The system plans for this:

- **Known in advance:** `course.yaml` `lectures` (the schedule) and `readings` (the reading list) describe everything that *will* exist. The Courses page shows, per lecture, whether slides, concepts and lessons exist yet; the course content page lists future lectures as "Slides not uploaded yet".
- **Writing with gaps:** when a lesson's assigned readings are missing, `/build-lessons` writes it from the slides (and marked general knowledge where needed) and lists the missing readings in `pending_sources`. The user sees a notice on the lesson.
- **When new material arrives,** the user uploads it and runs `/refresh <course>`. It ingests the new files, links readings to their `file`, and works out the consequences in order:
  1. New lecture slides: build the graph and lessons for that lecture.
  2. Readings that lessons were waiting for: revise those lessons (keep block IDs, add the reading's content and citations, remove the ref from `pending_sources`, set `revised` and `revision_note`).
  3. New exams, practice problems or notes: update signals and exam weights, and add `exam_q` items.
  4. Later lectures that change the picture of earlier ones (a concept turns out to need a new prerequisite, or an earlier lesson's "connections" should point forward): patch the graph and lessons the same way.

  It respects the batch size (about 8 lessons per run) and reports what is left.
- **Stable IDs:** concept IDs and block IDs never change when content is revised, so comments, reviews and progress stay attached. If a concept must be split after lessons and progress exist, keep the old ID for the part that keeps the original meaning and add new concepts for the rest.
- **Planner:** future lectures count toward remaining work (6.4), so a course does not look easy just because its later material has not been uploaded.
