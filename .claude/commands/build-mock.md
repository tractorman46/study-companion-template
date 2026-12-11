---
description: Write a timed mock exam for the Exam Centre
argument-hint: <course> [focus, e.g. "lectures 1-4" or "full length"]
---
Write a mock exam for: $ARGUMENTS

1. Run `git pull --rebase`. Read `courses/<course>/course.yaml` (exam format, signals), `sources_index.yaml` (exam entries), the past/sample exams in `sources/exams/` (via `extracted/`), and the lecture briefs `briefs/L<n>.md`. Do not read raw slides unless a brief lacks a detail you need.
2. Read the existing mocks in `courses/<course>/mocks/` so the new one does not repeat their questions.
3. Write `courses/<course>/mocks/mock-<n>.yaml` (schema: `MockExam` in `app/content/models.py`; example: `courses/banking/mocks/mock-1.yaml`):
   - **Same structure as the sample exam:** question types, points per type, about one point per minute, the same answering rules (e.g. true/false with explanation). Default length: the sample exam's length; "full length" means the real exam's length.
   - **New questions, not reworded ones.** Test different concepts or different angles than the sample exam and earlier mocks; never reuse a question with only the numbers changed.
   - Spread questions over the lectures in the course, weighted by the signals and `exam_weight`. Include at least one "interpret new evidence" question when the course signals novel-situation questions (fictional study, labelled as such).
   - Every part has `points`, a model answer graded the way the lecturer grades, atomic `rubric` points, and `sources` (file and pages). Mark general-knowledge steps in the answer as "general reasoning, not on the slides".
   - Compute every number with a script; never estimate. Give any inverse-normal or table values the student cannot compute by hand.
   - Fictional numbers or studies: set `fictional: true` and say so in `instructions`. Never attribute invented results to real papers.
   - If topics cannot be covered because sources are missing, say which in `coverage_note`.
   - Write money as `€` or `USD`, not `$` (a dollar sign is read as math).
   - Quote source file names that contain spaces, commas or brackets: `{file: "slides/3 Bitcoin (2026, final).pdf", pages: [5]}`.
   - If no past exam is uploaded, say in `instructions` that the format is assumed.
4. Run `uv run python scripts/validate.py` and `uv run pytest`, fix any errors, then commit and push.
5. Report the questions (one line each, with points and the lecture they test) and the coverage gaps.
