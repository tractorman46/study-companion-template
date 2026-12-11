---
description: Write lessons for a lecture or specific concepts
argument-hint: <course> <lecture number | concept ids...>
---
Write lessons for: $ARGUMENTS

Token budget matters (four courses, little time). Run this in a **fresh session**. You orchestrate and review; Sonnet sub-agents draft. Read `docs/PEDAGOGY.md` "Depth" and "Grounding and honesty" (not the whole file), and `docs/lesson-template.md`. Do not read raw slide pages, slide images or exam PDFs: everything you need is in the lecture brief.

1. Run `git pull --rebase`.
2. **Brief.** Open `courses/<course>/briefs/L<n>.md`. If it is missing, create it first (`/ingest` step 6 describes it). That is the only step in which raw pages and images are read.
3. **Difficulty.** Look up the course's difficulty level (`settings.yaml` `course_difficulty`, else `course.yaml` `difficulty_estimate`, else 3) and apply PEDAGOGY "Depth by course difficulty" to every lesson's size. Pass the resulting size per concept to the agents in step 6.
4. **Targets.** For a lecture number: that lecture's concepts without a lesson, in prerequisite order. Skip `shared:` diagnostic concepts (PEDAGOGY "Depth"); list them in the report instead.
5. **Numbers first.** Write one scratch script (in the scratchpad, not the repo) that computes every number the worked examples and checks will use, from the brief's data or from labelled fictional inputs. Run it once and keep the output for step 6. Lessons must use these numbers exactly.
6. **Draft in parallel.** Spawn Sonnet sub-agents (`model: "sonnet"`), 2–3 concepts each, all in one message. Give each agent, inline in its prompt:
   - the lesson size for each concept (step 3);
   - the concept entries from `graph.yaml` (id, title, kind, weight, weight_reason, signals, sources);
   - the brief's sections for those concepts (slide text, formulas, exam questions with file and page);
   - the glossary terms allowed (the concept's prerequisite closure) and the course notation it needs;
   - the computed numbers from step 5;
   - the paths of `docs/lesson-template.md` and the "Depth" and "Grounding" sections of PEDAGOGY;
   - one line on what the neighbouring lessons cover, so lessons do not overlap;
   - the instructions: write only `courses/<course>/lessons/<slug>.md`; keep to the size limits; cite only pages that appear in the brief; do not create figures (describe a needed figure in one line at the end of the report instead); run `uv run python scripts/validate.py` and fix errors in your own files; do not commit; report any source passage that seemed contradictory or unclear.
7. **Figures.** For each weight-3 lesson whose idea is genuinely graphical and whose agent asked for one: write the script in `figures/src/` with the course's helpers, run it, look at the image **once**, and insert the visual block. Prefer a table or Mermaid where it does the job.
8. **Review**, per lesson, quickly:
   - every number matches step 5;
   - every `src` page exists in the brief for that claim;
   - no fabricated citations; fictional examples labelled;
   - within the size limits (`wc -w`);
   - the content is correct, which is your main job. Fix problems directly; do not re-draft whole lessons.
9. Never change existing block IDs. When revising a lesson, keep its IDs and set `revised` and `revision_note`.
10. Run `uv run python scripts/validate.py` (exit code 0) and `uv run pytest -q`, then commit and push.
11. Report: the lessons written (with weights and word counts), blocks marked `source=general` and why, the `pending_sources` recorded (readings to upload), skipped shared prerequisites, and anything in the sources that seemed contradictory or unclear (candidates for a question to the professor).
