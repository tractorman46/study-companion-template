---
description: Estimate how demanding each course is, agree it with the user, and store it
argument-hint: "[course ...]  (all courses if empty)"
---
Assess course difficulty for: $ARGUMENTS

Keep this cheap: it compares courses, it does not study them. Budget: no slide images, no full PDFs.

1. Run `git pull --rebase`, then `uv run python scripts/course_stats.py` (one table, all courses).
2. For each course, read only:
   - `course.yaml` (exam format, signals, lectures, readings);
   - `sources_index.yaml` topic labels, or the lecture briefs' headings if they exist;
   - the first 2 pages of extracted text of one past exam (if any) and of the primer or course manual (if any), to see what the exam asks: calculations, derivations, essays, or critical paper discussion.
3. Judge each course on these, relative to the other courses and to the learner (PEDAGOGY "The learner": a business bachelor, solid intuition, uneven formal maths):
   - **Volume:** lectures, slide pages, required reading pages.
   - **Maths:** share of formula pages in slides and exams; derivations versus applying formulas; whether a formula sheet is allowed.
   - **Exam demands:** calculation-heavy, "explain why" arguments, or critical paper discussion; closed or open book.
   - **Novelty:** how much is new relative to a business bachelor (for example stochastic discount factors versus present value).
4. Propose a level per course on this scale, with a reason of one or two sentences that cites the numbers:
   1 easy (time x0.7), 2 fairly easy (x0.85), 3 average (x1), 4 hard (x1.25), 5 very hard (x1.5).
   Spread the levels: if everything looks "hard", rank the courses against each other.
5. **Run it by the user** with AskUserQuestion, one question per course (at most 4 per call). Options: your proposed level marked "(Recommended)", one level lower and one higher. In each question, say what the level does: it scales the course's share of study time, and the depth of its new lessons and items. The user can type their own reasoning under "Other".
6. Store the outcome:
   - Your assessment always goes into `course.yaml` as `difficulty_estimate: {level, reason, assessed: <today>}`. If the user picked a different level, write their level there and mention in the reason that the user adjusted it.
   - Do **not** write `settings.yaml` `course_difficulty`: that is the user's own dial on the Settings page, and it overrides the estimate. Tell them it exists.
7. Run `uv run python scripts/validate.py` and `uv run pytest -q`, then commit and push.
8. Report: the table from step 1, the agreed levels, and what changes as a result. The planner's time shares change at once; lessons and items written from now on follow PEDAGOGY "Depth by course difficulty".
