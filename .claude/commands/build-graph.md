---
description: Build or extend the concept graph and glossary for one lecture
argument-hint: <course> <lecture number>
---
Build the concept graph for: $ARGUMENTS

Read `docs/PEDAGOGY.md` first, especially "Choosing exam weights". The file formats are in `docs/SPEC.md` 4.2 (graph) and 4.3 (glossary).

1. Run `git pull --rebase`, then `uv run python scripts/extract.py <course>`. `extracted/` is not synced between computers; this only extracts what is missing on this one.
2. Use `sources_index.yaml` to find the slides for this lecture and the readings assigned to it in `course.yaml`. If the lecture's slides are not indexed yet, stop and ask the user to run `/ingest <course>` first.
3. Identify the concepts this lecture teaches. A concept is **one** exam-relevant idea that fits the lean lesson size of PEDAGOGY "Depth". Aim for about 6–10 concepts per lecture; merge minor points into a neighbouring concept rather than splitting finely. Kinds: definition, mechanism, model, method, paper, calculation.
   - The lecture's assigned readings may not be uploaded yet (`course.yaml` `readings` without `file`). Build the graph from the slides anyway; note which concepts the missing readings will probably extend, so `/refresh` can revisit them.
4. For each concept, determine its prerequisites. Recurse downward:
   - If a prerequisite belongs to another course or is general background (expectation, covariance, utility, present value, adverse selection, OLS, hash functions...), add it to `shared/graph.yaml` with the `shared:` prefix, unless it already exists. Shared concepts may only depend on other shared concepts. Their sources cite `<course>/<folder>/<file>`; a shared `kind: definition` may have no sources.
   - Link to concepts of earlier lectures of this course whenever a concept builds on them (the lecture says "recall", reuses a model, extends a result). The planner derives the lecture order and the Map page from these links, so a missing link means lectures are taught as if independent.
   - Stop recursing at the level the course explicitly assumes. Mark those concepts `diagnostic: true` (candidates for the "already known?" quiz), because the learner may already know them.
   - Every concept needs at least one source with page numbers, and the cited pages must exist in the PDF.
5. Assign each concept an `exam_weight` with a `weight_reason`. Use `course.yaml` signals and anything in `sources/notes/`. Practice problems and practice exams count as high-weight evidence.
6. Add glossary entries for every new term, each with `introduced_in`. Term ids are lowercase with dashes (`gross-return`) and unique across the course glossary and `shared/glossary.yaml`. A term belongs to the concept that first teaches it: lessons may only use terms from their own concept or its (transitive) prerequisites, and the validator enforces this.
7. Set `est_minutes` by exam weight (PEDAGOGY "Depth": weight 3 about 12, weight 2 about 5, weight 1 about 2) and `task_types`, guided by the course's `task_mix`.
8. Run `uv run python scripts/validate.py`, fix any errors, then commit and push.
9. Report the new concepts as a compact list: id, weight, prerequisites. Also report any prerequisites you added to `shared/`, so the user can say which ones they already know.
