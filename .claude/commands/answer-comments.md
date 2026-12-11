---
description: Answer the user's open lesson comments and repair gaps they reveal
argument-hint: [course]
---
Answer open comments for: $ARGUMENTS (all courses if empty)

1. Run `git pull --rebase`. Comments are created on both machines.
2. Find open comments: `comment` events in `state/events-*.jsonl` that have no matching `answers/<comment-id>.md`. Only read the event files; never edit them.
3. For each comment, read the lesson block it is attached to, the concept's sources, and its prerequisites. Then diagnose the comment:
   - **A local confusion** (wording, a skipped step): write the answer, and also improve the lesson block itself, keeping its block ID.
   - **A missing prerequisite** (the user lacks a concept the lesson assumed): add the concept to the graph (or to `shared/`), write its lesson, add it as a prerequisite, and point to it in the answer.
   - **A deeper or extension question:** answer it. If it is beyond course scope, say so.
4. Write `courses/<course>/answers/<comment-id>.md` (or `shared/answers/` for a shared lesson) in the format of SPEC 4.8: frontmatter `comment_id` (equal to the file name), `lesson`, `block`, `answered_at`, `action: answered | lesson_improved | prerequisite_added`.
   - Answer in the same style as the lessons: mechanism first, with each step justified.
   - Ground the answer in sources where possible.
5. Run `uv run python scripts/validate.py`, then commit and push.
6. Report a one-line summary per comment, highlighting any lesson changes or new prerequisites.
