---
description: Write practice items for a lecture, concepts, or practice exams
argument-hint: <course> <lecture number | concept ids... | exams>
---
Write practice items for: $ARGUMENTS

Read the "Items" section of `docs/PEDAGOGY.md` and SPEC section 4.5 first (item format, required fields per type, and the generator interface `generate(rng) -> {"prompt_vars": {...}, "answer": ...}`).

1. Run `git pull --rebase`, then `uv run python scripts/extract.py <course>` (extracted pages are not synced between computers).
2. For each target concept that already has a lesson, write `items/<slug>.yaml`:
   - Use the item types in the concept's `task_types`, guided by the course `task_mix`.
   - Respect the quantity limits, shifted by the course's difficulty level (`settings.yaml` `course_difficulty`, else `course.yaml` `difficulty_estimate`, else 3; PEDAGOGY "Items").
   - For calc concepts, provide items at every stage (worked, faded, solo). Write generators for solo items and test them by running them. Prompts and answers use `{{name}}` placeholders for generated values and `{{answer}}` for the generated answer.
   - Prompts and answers are Markdown with `$...$` math and may use `[[term]]` glossary links from the concept's prerequisite closure. Rubric points are one line each.
   - Write rubrics as atomic, checkable points.
   - For Banking, include `novel_paper` items (fictional studies, labelled as such in the prompt's first line and with `fictional: true`) for the paper-heavy concepts.
   - Skip recall items for formulas on a provided formula sheet.
3. If the argument is `exams`:
   1. Read the files in `sources/exams/`.
   2. Convert each question into an `exam_q` item, with its origin, an estimated time in minutes, and a model answer. Use the official solution when the user supplied one; otherwise write your own answer and mark it "unofficial".
   3. Link each question to the concepts it tests, and raise those concepts' `exam_weight` where appropriate, updating `weight_reason`.
4. Run `uv run python scripts/validate.py`, fix any errors, then commit and push.
5. Report the item counts per concept and type, and the total number of new reviewable items. The user should see how much review load is being added.
