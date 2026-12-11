---
description: Extract and index course sources (PDFs) for a course
argument-hint: <course> [file path | new]
---
Ingest sources for: $ARGUMENTS

1. Run `git pull --rebase`.
2. Read `courses/<course>/course.yaml`, and `CLAUDE.md` if you have not already.
3. Run `uv run python scripts/extract.py <course> [file]`. With `new`, or with no file given, process only the files that are new or changed.
4. For each processed file (and each PDF that has no entry in `sources_index.yaml` yet):
   1. Read the extracted text in `courses/<course>/extracted/<file stem>/page-NNN.txt`.
   2. For pages flagged in `manifest.json`, view the page PNG instead of trusting the text. Reasons: `math` or `garbled` (formulas lost in the text), `low_text` (mostly a figure), `scanned` (OCR text: prose is usable, formulas and tables are not).
   3. Add or update its entry in `courses/<course>/sources_index.yaml`, in the format of SPEC 4.7:
      - type (slides, reading, exam, notes or admin) and a short title,
      - lecture number (if slides or tied to a lecture; slides are often named by date, so take the number from the slide title or the course schedule),
      - `sha256` and `page_count`, copied from `manifest.json`,
      - a page-to-topic map using short topic labels,
      - for exams: question boundaries, and whether solutions are included.
   4. **Link it to the course plan** (SPEC 10). For a reading, set `file:` on its entry in `course.yaml` `readings`; if it is not on the reading list, report it. For slides, make sure the lecture is in `course.yaml` `lectures`.
   5. If `course.yaml` has no `lectures` schedule yet and the manual, primer or slides give one, fill it in (`n`, `date`, `title`), including lectures whose slides are not uploaded yet.
5. Update `courses/<course>/notation.yaml` (format: SPEC 4.6) with every symbol the slides use, its meaning, and the first page where it appears. If readings use different symbols for the same thing, record them as aliases.
6. **Lecture briefs.** For each lecture whose slides were processed, write `courses/<course>/briefs/L<n>.md`: the one compact input that `/build-lessons` reads instead of raw pages. Target 4,000–6,000 words at most. Sections:
   - **Slides:** per page, `p<N>:` the slide's text cleaned up. For flagged pages, what you saw: formulas transcribed in LaTeX (`$...$`), figures described in one or two lines (axes, labelled points, numbers that can be read off). Leave out title-only and roadmap pages.
   - **Formula sheet:** the entries this lecture uses, in LaTeX, with file and page.
   - **Exam questions:** every past-exam or example question on this lecture's topics: `<exam file>:<page>`, question number, points, the question text, and the official answer (shortened, but keep its key phrases verbatim). Verify each page number against the extracted text.
   - **Signals and readings:** the course signals that apply, and this lecture's readings, with `file` or "not uploaded".
   - **Primer/notes:** the lines of the primer or notes about this lecture, verbatim, with page.
   - **Unclear:** anything contradictory, missing (for example a picture the slide refers to) or unreadable.

   A brief is written once per lecture, re-written only when its slides change, and committed (unlike `extracted/`, it is synced).
7. If `sources/notes/` or `sources/admin/` contain exam-relevance information that is not yet in `course.yaml` signals, propose the new signals to the user before adding them.
8. Run `uv run python scripts/validate.py`, then commit and push.
9. Report: which files were indexed, pages that were hard to read, and gaps you noticed. Examples of gaps: a lecture that cites a reading that isn't in `sources/`, or slides that reference material that is missing.
   If any lesson has a `pending_sources` entry that is now available, or new slides belong to a lecture without concepts, tell the user to run `/refresh <course>` (it does the follow-up work).
