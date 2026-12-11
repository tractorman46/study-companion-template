---
concept: emf:event-study-regression
title: "Event studies as regressions: segmented trends and event-time dummies"
est_minutes: 5
revised: 2026-12-06
revision_note: "Exam note: the lecture 3 slides and last year's exam do not use segmented regressions; this is background for lecture 5."
---
:::: pretest {#esr-pre}
An event might change a series' slope but not its level. What would a simple before-and-after comparison of averages miss?

::: answer
It mixes the trend with the effect: after-event values differ from before-event values simply because the series was already moving. The lesson separates the jump, the slope change and the underlying trend.
:::
::::

::: intuition {#esr-int src="readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:17,18,19,20,21,23,24,25,26"}
The finance-style [[event-study|event study]] is built for a spike that fades. For an effect that lasts, the chapter fits one line before the event and one after, using a [[segmented-regression|segmented regression]]: $Outcome = \beta_0 + \beta_1 t + \beta_2 After + \beta_3\, t \times After + \varepsilon$, where $After$ is 1 in every period after the event. Each coefficient has a plain job. Before the event the line is $\beta_0+\beta_1 t$. After it, the line is $(\beta_0+\beta_2)+(\beta_1+\beta_3)t$. If time is centred so that $t=0$ at the event, the two lines differ at the event by $\beta_2$, which is therefore the jump, and they differ in slope by $\beta_3$, the interaction coefficient. The book's p.20 text calls the jump $\beta_1$, a typo; in its equation 17.2 it is $\beta_2$. Without centring, $\beta_2$ is the gap at $t=0$, not at the event.

A fictional example: the trend is 2 per period before the event, then the level jumps by 5 and the slope becomes 3. So $\beta_1=2$, $\beta_2=5$, $\beta_3=1$ (3 minus 2). 

One warning follows from using many periods. If each period's value depends on the previous one (autocorrelation), a regression is "extremely likely" to find a significant effect even when there is none; a fake event date came out significant about half the time instead of 5%. The fix is heteroskedasticity- and autocorrelation-robust (HAC) standard errors, which widen intervals because neighbouring periods carry overlapping information.

The alternative uses [[event-time-dummies|event-time dummies]]: one dummy per period, leaving out the last unaffected period as the reference. Each coefficient is that period's average outcome relative to the reference. If the first post-event period is 4 and the reference is period 3, $\hat\beta_4=.3$ means the event raised the outcome by .3, and $\hat\beta_5=.2$ means the outcome in period 5 is .2 above period 3. Cumulative effects add the coefficients. The reference period supplies the whole counterfactual, so there is no trend allowance; pre-event coefficients should therefore be zero, and clearly nonzero ones signal a problem.
:::

::: connections {#esr-conn src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:14,18,26"}
Lecture 5 reuses event-time dummies in difference-in-differences: time is measured relative to each unit's own treatment date, and one dummy per event year (k = −1 as reference) traces the effect over time (slides p.14, 18, 26).
:::

:::: check {#esr-chk}
1. In a segmented regression with time centred at the event, which coefficient is the jump and which is the change in slope?

::: answer
The coefficient on $After$ ($\beta_2$) is the jump; the coefficient on $t \times After$ ($\beta_3$) is the slope change.
:::

2. A dummy-variable event study shows a clearly nonzero coefficient two periods before the event. What does that suggest, and why?

::: answer
A problem: the design assumes pre-event effects are zero, so a nonzero value means anticipation, a time trend, or chance, and the reference period is not a good counterfactual.
:::
::::

::: exam {#esr-exam}
The lecture 3 slides do not cover segmented regressions (they work with abnormal returns and CARs), and last year's exam asked none of this, so treat this lesson as background for the event-time dummies of lecture 5. If asked, read given coefficients, state the lines before and after, the jump and the slope change, and explain why robust (HAC) standard errors are used. Closed book, no calculators (syllabus, admin/syllabus_2026.pdf p.2).
:::

::: summary {#esr-sum}
A segmented regression fits separate lines before and after the event: the coefficient on $After$ is the jump and on $t \times After$ the slope change, with HAC standard errors for autocorrelation. Event-time dummies give each period's effect relative to a reference period but allow no trend. Pre-event coefficients should be zero, which is the check.
:::
