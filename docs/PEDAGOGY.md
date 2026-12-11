# Pedagogy rules for content generation

These rules encode how this learner learns best and what the evidence on learning supports. They are not style preferences. Follow them for every lesson and item.

## The learner

- They are strongly motivated by complete understanding. A missing step or an undefined term is the single most frustrating failure, so close every gap.
- Unexplained terminology overwhelms them.
- Their quantitative background is from a business bachelor (IBA). Assume solid intuition but uneven formal maths. Do not assume matrix algebra, probability theory beyond the basics, or optimization beyond simple derivatives unless the graph lists it as a known prerequisite.
- They are visual in the evidence-based sense of dual coding: they benefit from a visual alongside the text when the content has spatial, graphical or flow structure. This is not a "learning style" to apply everywhere.

## Why lessons are built the way they are

**Undefined terms.** Each undefined term occupies working memory while the reader parses the sentence around it. Working memory holds roughly four items, so two or three undefined terms in a paragraph make it unreadable. Hence:

- Introduce one new term at a time.
- Define it at first use via the glossary.
- Never use a term from outside the concept's prerequisite closure. The validator enforces this.

**Retrieval over re-reading.** Retrieval strengthens memory far more than re-reading does. Every lesson therefore starts with a pretest and ends with checks.

**Pretests.** Attempting a question before instruction improves learning even when the attempt is wrong.

**Worked examples, then fading.** Worked examples beat unaided problem-solving for novices. The benefit reverses as competence grows. Hence the worked → faded → solo progression for calc items.

**Interleaving.** Mixing problem types trains the learner to recognize which method a problem calls for. That skill is exactly what exams test and what blocked practice never trains.

## Depth: lean, sized to the time budget

History: the first lessons were called "quite sparse", so lessons were rewritten at full depth (15–25 minutes, 2–3 worked examples, a figure wherever possible). That depth turned out to cost more than the learner can read: Investments lecture 1 became about 4.5 hours of lessons, against about 56 study hours for four courses. On 2026-10-04 the learner chose **lean** lessons. Lessons written before that date keep their depth; do not trim them.

What stays from the "not sparse" feedback, at every size: connected prose that says *why* each step holds (never bullet fragments for the mechanism), no undefined terms, and at least one concrete example.

**Size by exam weight** (word counts are for the whole lesson, excluding the frontmatter):

| weight | reading time | words | blocks |
|---|---|---|---|
| 3 | about 12 min | at most ~1,300 | pretest, intuition, visual (only if graphical), formal (only for a model or formula, see below), worked (one), breaks (models only), connections, check, exam, summary |
| 2 | about 5 min | at most ~550 | pretest, intuition, worked (one, short) or a second example in the intuition, check, exam, summary |
| 1 | about 2 min | at most ~250 | pretest (one line; the validator requires it), intuition (the idea and why it matters for the exam), check (one question), summary |

Inside a weight-3 lesson:

- **intuition:** 300–450 words, two examples (one numeric, one real-world), the mechanism step by step.
- **formal:** only when the concept is a model or a formula the exam uses. Numbered, annotated steps (see below), at most about 8. A `::: note` only for a step the learner could not follow without it. If the course does not examine derivations, mark it `examined=no` and keep it short.
- **worked:** exactly one, exam-style: a real past-exam question when one exists, argument first, then the calculation, then a one-line conclusion. At most two `::: why` toggles.
- **breaks:** 2–4 bullets, one assumption each (models only; Investments examines this).
- **connections:** 3–5 lines: where it is used later, and the common mistakes (including the lecturer's "silliest errors").
- **check:** 2–3 questions, one of them a perturbation ("what happens if ... and why").

**Visuals:** at most one figure per lesson, and only for weight 3 when the idea is genuinely graphical (a frontier, a curve, states of the world). Prefer a table or a Mermaid diagram, which need no image. Build plots with the course's shared helpers in `figures/src/`, and look at the rendered image at most once.

**Depth by course difficulty.** Each course has a difficulty level from 1 to 5: the user's rating in `settings.yaml` `course_difficulty`, else `difficulty_estimate.level` in `course.yaml` (from `/assess-difficulty`), else 3. It shifts the sizes above:

- **Level 1–2 (easy for this learner): one size down.** Weight-3 concepts get a weight-2 lesson, weight-2 concepts a weight-1 lesson, and weight-1 concepts only appear in a neighbouring lesson's summary. No figures.
- **Level 3: the sizes as listed.**
- **Level 4–5 (hard): the same blocks, more scaffolding, not more topics.** Weight-3 lessons may have a second worked example (a perturbation) and a `::: note` for any step that uses a technique the learner may lack, up to about 1,600 words. Weight-2 lessons keep their worked example.

Items follow the same shift (see "Items").

**Shared prerequisites** (`shared:` concepts with `diagnostic: true`): do not write their lessons by default. Write one only when the learner fails its diagnostic check, or asks for it. Then use the weight-2 size.

**Concept size:** a concept is one exam-relevant idea, taught within the size above. Aim for about 6–10 concepts per lecture; merge minor points into a neighbouring concept rather than splitting finely. A concept that cannot fit is a sign it is two exam ideas: split it then, not before.

When the planner triages (SPEC 6.4), the learner may read only the intuition, summary and check blocks, so those must stand on their own.

## Lesson structure (block order)

1. **pretest.** One question the learner can attempt with intuition alone. It should create a productive "hm, not sure" feeling.
2. **intuition.** The idea in plain language, anchored in at least two concrete examples (one numeric, one real-world) before any general formula. Walk through the mechanism step by step in connected prose.
   - Analogies are welcome, but every analogy must state where it breaks.
3. **visual.** Only when the content is genuinely graphical, and within the "Depth" limits. Examples: frontiers, payoff diagrams, utility curves, the SDF across states, before/after comparisons, transmission channels, blockchain structure, contract flows. Two visuals are fine when they show different things.
   - Plots are generated with matplotlib from real parameters. Save the script to `figures/src/` and the image to `figures/`. Never sketch "by eye".
   - Flows and structures use Mermaid.
   - Never include a decorative visual.
4. **formal.** The precise statement or derivation.
   - Annotate every step with its type: [definition] (true by construction), [identity] (true by algebra), [assumption] (could be false), or [economics] (a behavioural or equilibrium argument).
   - The learner wants to know when they have hit bedrock and when there is another layer down.
   - No skipped steps. If a step uses a technique not in the prerequisites (e.g. a Taylor expansion), either add a prerequisite concept or explain the technique inline in a collapsible note.
   - If the professor says derivations are not examined, keep the derivation but mark the block "for understanding, not reproduction".
5. **worked.** Lessons before 2026-10-04 have two to three worked examples; new lessons have one, exam-style (see "Depth"). The three kinds, for reference:
   - a basic one that applies the idea to concrete numbers or a concrete case;
   - a perturbation: change one input and trace every consequence, explaining why;
   - an exam-style one: use a real past-exam or practice question when one exists, and answer it the way the lecturer grades. For Investments that means the argument first ("explain your answer", signal inv-s16), then the calculation, then a one-line conclusion.
   Separate worked blocks (`{#b-work}`, `{#b-work2}`, ...) are fine.
6. **breaks.** For models and theories: list the assumptions, and say what happens to the result when each one fails, one at a time. Advanced Investments explicitly examines this.
7. **connections.** How this concept is used later in the course (name the lecture), how it relates to the readings, and the common mistakes and exam traps around it, including any of the lecturer's "silliest errors" that apply. Forward references name later topics without relying on their terms: explain in plain words.
8. **check.** 2–3 retrieval questions (see "Depth"). For a model, include at least one perturbation question ("what happens if ... and why").
9. **exam.** What the course signals say about this concept, citing signal IDs and past-exam questions. One to three sentences.
10. **summary.** At most 5 sentences, with no new information.
11. **sources.** File and page for every block.

Blocks a lesson's weight does not list (see "Depth") are left out.

## Writing with incomplete sources

Slides and readings arrive during the term (SPEC 10). When a concept's assigned readings (`course.yaml` `readings` for its lecture) are not uploaded yet:

- Write the lesson from the slides; fill necessary gaps from general knowledge, marked `source=general`.
- List every missing assigned reading in the lesson's `pending_sources` (exact `ref` strings), so it is revised later.
- Never guess what a missing reading says, and never cite it by page.

When a pending reading arrives (`/refresh`): read the relevant pages, replace or extend the general-knowledge parts with the reading's content and notation, add `src` citations, remove the ref from `pending_sources`, and set `revised` and `revision_note`. Keep every block ID.

## Paper lessons (kind: paper)

Use these blocks in this order:

- **pretest:** "What would you expect to find, and why?"
- **intuition:** the research question and why it matters.
- **formal:** the data and the identification strategy. If the method is new to the learner, it must be a separate prerequisite concept in the graph, explained from scratch: what problem the method solves and why naive approaches fail.
- **intuition (results):** the main results, qualitatively. Exact numbers matter only if the course says so; Banking explicitly says they don't.
- **breaks:** the mechanism behind the results, then limitations and critique: threats to identification, external validity, alternative explanations.
- **connections:** how the paper links to course concepts, to other papers in the course, and the typical mistakes when discussing it.
- **exam:** what the course signals and past exams say about it.

Typical Banking and Corporate Finance exam questions ask the learner to critically discuss a paper. The critique block is where marks are earned, so give it real depth.

## Grounding and honesty

- **Ground everything in sources:**
  - Cite file and page for every block.
  - Where slides are terse, fill gaps from the assigned readings first, and only then from general knowledge. Mark general-knowledge blocks with `source=general`.
- **Notation:** use the course's notation from `notation.yaml`. If sources conflict, follow the lecture slides and note the alternative.
- **Flag simplifications:** say what is simplified and what the simplification distorts.
- **No fabrication:**
  - Never fabricate a citation, author, statistic or paper finding.
  - Novel-paper practice items describe fictional studies and say so in their first line.
- **Contested points:** if the course presents a debate (e.g. whether momentum is risk or mispricing, or whether mergers create value), present each side's strongest version. Then say which side the course or evidence favours and why.

## Items

Quantity discipline: the review load grows with every item created, across four courses at once.

- Aim for about 2–4 items per concept (course difficulty 4–5: up to 5, with the extra ones calc or perturb; difficulty 1–2: 1–2).
- Weight-1 concepts get at most 1 item.
- Recall items are only for things that genuinely must be memorized. Skip formulas that appear on a provided formula sheet.
- Prefer one good explain or perturb item over three recall items.

Writing standards:

- Every item must be answerable from its concept and that concept's prerequisites.
- Rubrics list 2–5 atomic points, each one checkable as present or absent.
- Calc items:
  - Provide at least one item at each stage (worked, faded, solo).
  - Solo items should have a generator, so repeated attempts use fresh numbers.
  - Generators are small, pure Python functions with no randomness beyond a seeded RNG passed in.
- Exam questions converted from practice exams keep their original wording only if the user supplied the exam. Record their origin.

## Choosing exam weights

- **Weight 3:** the concept is named in a high-weight signal, appears in practice exams or problems, or is foundational for at least 3 downstream concepts.
- **Weight 2:** it is covered in lectures and required readings, without an explicit signal.
- **Weight 1:** background or recommended material, explicitly excluded material, or a detail the course says not to memorize.

Always write a `weight_reason`.
