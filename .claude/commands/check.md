---
description: Validate all content and report coverage
---
1. Run `uv run python scripts/validate.py` and `uv run python scripts/doctor.py`.
2. Report, per course:
   - sources ingested vs. present,
   - concepts per lecture,
   - lessons and items written vs. missing,
   - open comments,
   - validator errors,
   - lectures in the schedule without slides, assigned readings not uploaded yet, and lessons waiting for readings (`pending_sources`), marking those that can be revised now.
3. Propose the next three compile commands to run, ordered by exam weight and proximity to the exam.
