# Lean lesson template (weight 3, about 12 minutes)

Copy the structure; replace everything in <angle brackets>. Size rules: PEDAGOGY "Depth". Format rules: SPEC 4.4.
Weight 2 keeps only pretest, intuition, one short worked (or a second example in the intuition), check, exam, summary.
Weight 1 keeps only a one-line pretest (the validator requires a pretest in every lesson), intuition, check (one question), summary.

Format reminders:
- A block that contains `::: answer`, `::: why` or `::: note` opens and closes with four colons `::::`.
- `intuition`, `visual`, `formal`, `worked` and `breaks` need `src="<file relative to sources/>:<pages>"` or `source=general` (both if mixed).
- `[[term-id|shown text]]` only for glossary terms in the concept's prerequisite closure (the brief lists them). Always give the shown text, lowercase mid-sentence.
- Money as `EUR 5`; `$` is math only. Course notation from the brief.
- Formal steps start with [definition], [identity], [assumption] or [economics].
- Fictional numbers are labelled fictional. Never invent citations or numbers attributed to real sources.

```markdown
---
concept: <prefix>:<slug>
title: "<title>"
est_minutes: 12
pending_sources:            # only readings assigned to this lecture that have no file yet
  - "<exact ref from course.yaml>"
---
:::: pretest {#b-pre}
<One question answerable by intuition alone; creates a "hm, not sure" moment.>

::: answer
<Answer and the one-line reason; points to what the lesson will show.>
:::
::::

::: intuition {#b-int src="<slides file>:<pages>"}
<300–450 words of connected prose: the idea, why it holds, step by step.
Example 1 (numeric) and example 2 (real-world), each walked through: what changes, what follows, why.>
:::

::: visual {#b-vis src="<slides file>:<pages>"}
<Only if the idea is graphical: a table, a Mermaid fence, or ONE figure (figures/<name>.png) with a 2-sentence caption.>
:::

:::: formal {#b-formal src="<slides file>:<pages>"}
<Only for a model or formula. At most ~8 numbered steps.>
1. [assumption] <...>
2. [identity] <...>
::::

:::: worked {#b-work src="exams/<exam file>:<page>"}
**Worked example (past exam <id>, <points> points).** "<question as in the source>"

1. <Argument first: the mechanism.>
2. <Calculation, if any.>
3. **Conclusion:** <one line, matching the official answer where one exists.>

::: why <A self-explanation prompt?>
<Short answer.>
:::
::::

::: breaks {#b-breaks src="<slides file>:<pages>"}
- **<Assumption> fails.** <What happens to the result, and why.>
:::

::: connections {#b-conn src="<slides file>:<pages>"}
<Where it is used later (name the lecture, plain words), the reading if relevant, and 1–3 common mistakes or "silliest errors".>
:::

:::: check {#b-chk}
1. <Retrieval question.>

::: answer
<Answer.>
:::

2. <Perturbation question: what happens if ..., and why?>

::: answer
<Answer.>
:::
::::

::: exam {#b-exam}
<Signal ids and past-exam questions, 1–2 sentences.>
:::

::: summary {#b-sum}
<At most 4 sentences, nothing new.>
:::
```
