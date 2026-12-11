---
description: After uploading new slides, readings or exams, work out what changed and update graph, lessons and items
argument-hint: <course>
---
Refresh the course content for: $ARGUMENTS

Course material arrives during the term (SPEC 10). This command brings the content up to date with whatever has been uploaded since the last run. Read `docs/PEDAGOGY.md` ("Depth" and "Writing with incomplete sources") and SPEC 10 first.

1. Run `git pull --rebase`.
2. Run the `/ingest <course> new` steps for every PDF that is not yet in `sources_index.yaml` (or whose sha256 changed). While indexing:
   - For a reading, find its entry in `course.yaml` `readings` and set `file:` to its path under `sources/`. If it is not on the reading list, report it and ask whether to add it.
   - For slides, make sure the lecture appears in `course.yaml` `lectures` (add `n`, `date`, `title` if missing).
3. Work out the consequences and show the user a short plan **before** writing content:
   1. **New lecture slides** with no concepts yet: run the `/build-graph` steps for that lecture.
   2. **Readings that lessons were waiting for**: every lesson whose `pending_sources` lists a reading that now has a `file` (the validator warns about these). Revise it (step 5).
   3. **Readings for lectures whose graph already exists**: check whether the reading adds concepts, prerequisites or exam-weight evidence; patch the graph.
   4. **New exams, practice problems, notes or admin documents**: propose new signals (ask before adding), re-check exam weights and `weight_reason`s, and plan `exam_q` items (`/build-items <course> exams`).
   5. **Forward links**: if new material changes how an earlier concept should be understood (a new prerequisite, a contradiction, a "this is used again in lecture N"), list the lessons whose `connections` or content should be updated.
4. Order the work so that prerequisites come first. Cap the run at about 8 lessons written or revised; list the rest for the next run.
5. **Revising a lesson** (do not rewrite from scratch):
   - Keep every block ID. Edit the content inside blocks, and add new blocks with new IDs where needed.
   - Read the newly available pages; replace or extend `source=general` content with the source's content and notation, and add `src` citations.
   - Remove the now-available refs from `pending_sources`.
   - Set `revised: <today>` and a one-line `revision_note` that tells the user what is new.
   - Bring the lesson up to the current PEDAGOGY depth rules while you are in it.
6. Run `uv run python scripts/validate.py` after each lesson and fix errors. Commit and push when it exits with 0.
7. Report:
   - files ingested;
   - readings linked to the reading list;
   - lessons revised, with their revision notes;
   - new concepts and lessons;
   - signals proposed;
   - what remains for the next run;
   - assigned readings and lectures that are still missing.
