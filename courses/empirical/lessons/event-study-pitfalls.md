---
concept: emf:event-study-pitfalls
title: "Event-study pitfalls and long horizons: anticipation, confounding events, BHAR and calendar-time portfolios"
est_minutes: 12
revised: 2026-12-06
revision_note: "Rebuilt around lecture 3 slides: added leakage and window numbers, long-run methods (BHAR, calendar-time), worked exam Q2.5, connections."
---
:::: pretest {#esp-pre}
A stock is 5% below its prediction two weeks after an announcement. Is the announcement to blame?

::: answer
Not necessarily: two weeks is long enough for other news to arrive, and the prediction itself could be wrong. The lesson covers these threats and the checks.
:::
::::

::: intuition {#esp-int src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:9,14,17,19,31,33; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:7,15,16,25,26,30,31"}
Every pitfall is a way the predicted counterfactual can differ from what would have happened without the event. The slides' ideal event (p9) is not leaked, unanticipated and randomly allocated; each pitfall is a failure of one of these.

**Leakage and [[anticipation|anticipation]].** If news leaks (rumours, insider trading) or the exact date is uncertain, the price moves before day 0 and the pre-event data already contains part of the effect. So start the window before day 0 in that case (p17). Numeric example (p14, p19, real data from the patent study): Genex had an abnormal return of -13.5% on day -1, before its patent grant. Its cumulative abnormal return is 62.6% over [0, +2] but 50.9% over [-2, +2]. Which number is right depends on what day -1 was: if it is leakage or anticipation, it belongs to the event and 50.9% is the better measure; if it is unrelated news, it does not, and 62.6% is. The data cannot tell you; economic reasoning must.

**Horizon and [[confounding-event|confounding events]].** Every extra day adds noise and the risk of unrelated news (p17), so keep the window as short as necessary and report a short and a long one. The chapter adds that predictions get worse the farther out you go, and a long [[observation-period|observation period]] can contain another event. Real-world example from the chapter: one day's dip in the Alphabet example was not blamed on the announcement because the whole market dipped.

**Long-run studies** (p31). Short-run effects of randomly allocated shocks are credible. In the long run firms respond to the shock and other news accumulates, so the effect is hard to interpret causally. Some questions still need long horizons, such as IPO underperformance; there is no trading before an IPO, hence no estimation window, so IPO firms are matched to stocks with similar size and book-to-market. **High-frequency** event studies go the other way (p33): the right frequency depends on how fast news is absorbed, and minute or microsecond returns need the exact event time in the right time zone.

**The joint-test problem.** A significant result tests two things at once: that the event had an effect and that the prediction model is right. If returns would have risen .1% anyway, the estimate is off by .1%, which can be a lot for daily returns. If an event hits many firms at once, other firms are no clean counterfactual; the [[means-adjusted-model|means-adjusted model]] does not use them. The remedy for the model problem is a [[placebo-test|placebo test]] (Brown and Warner 1985): run the study on random firms and random "event" dates. The true average effect must be zero; if it is not, the counterfactual model is the culprit.
:::

::: visual {#esp-vis src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:32"}
The two long-horizon methods side by side:

| | [[bhar|BHAR]] | [[calendar-time-portfolio|Calendar-time portfolio regression]] |
|---|---|---|
| Unit | each firm's own event | one portfolio per month |
| Measure | compounded return minus benchmark's compounded return | intercept of a regression of the portfolio's excess return on common factors |
| Benchmark | matched stocks or an index | the factors (the intercept is what they cannot explain) |
| Result | abnormal return over months or years | average monthly abnormal return |
:::

:::: worked {#esp-work src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:31,32; exams/exam_final.pdf:3"}
**Worked example (past exam Q2.5, 2 points, no official answer).** "Name two possible approaches when analyzing long-horizon event studies."

1. Argument first: over months or years the short-window logic breaks (p31). Firms respond to the shock, other news accumulates, and a normal-return model estimated before the event gets worse the farther out we predict. So we need methods built for long horizons.
2. Approach 1, [[bhar|BHAR]]: take the firm's realised buy-and-hold return over the horizon and subtract the buy-and-hold return of a benchmark, matched stocks or an index (p32).
3. Approach 2, [[calendar-time-portfolio|calendar-time portfolio regression]]: each month hold all firms that had the event in, say, the past 36 months; regress that portfolio's excess return on common factors (broad return drivers such as the market). The intercept is the average monthly abnormal return (p32).
4. **Conclusion (model answer):** "Buy-and-hold abnormal returns compare compounded returns with a matched or index benchmark. Calendar-time portfolio regressions form monthly portfolios of recent event firms and read the abnormal return from the regression intercept after controlling for common factors."

::: why Why does the second approach suit long horizons?
Each month is one observation of the portfolio, so many firms' news averages out and the factors absorb common movements; it avoids compounding one firm's noisy return over years.
:::
::::

::: connections {#esp-conn src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:17,18,36,37"}
How to pick the event window with trading turnover is in event-study-ar-significance. A wrong normal-return model adds error to abnormal returns, large when the horizon is long or the market moves a lot; the synthetic-control fix is in normal-return-models. Lecture 5 (difference-in-differences) meets the same problem under the name "no anticipation": if people react before the policy starts, use the announcement date, not the start date. Common mistakes: choosing a long window "to be safe" (it only adds noise and other news), reading long-run drift as the causal effect of the event, and ignoring leakage before day 0.
:::

:::: check {#esp-chk}
1. Why does an event that affects every stock make a market-model counterfactual unreliable?

::: answer
The market itself is affected by the event, so the market return no longer shows what the stock would have done without it.
:::

2. A placebo test on random dates gives an average "effect" of +0.2%. What does that imply?

::: answer
The counterfactual model is biased, since the true average effect is zero; real event estimates built on it would be off by a similar amount.
:::

3. Genex: what would you conclude if day -1 (-13.5%) were later shown to be unrelated news, and what if it were insider selling before the grant?

::: answer
Unrelated news: use [0, +2], 62.6%. Leakage: the effect also sits in day -1, so [-2, +2], 50.9%, is closer. The same data give different answers, so justify the window and report both.
:::
::::

::: exam {#esp-exam}
Last year's Q2.5 (2 points) asks for two long-horizon approaches: BHAR and calendar-time regressions. Signal emf-s02 (L1 p16): the exam is linked to the assignments, and Assignment 1 asks you to select and justify the event date and window. Also expect to name threats (long horizon or confounding events, anticipation, wrong counterfactual) with a fix for each, and to explain the joint-test problem in two sentences. Closed book, no calculators (syllabus, admin/syllabus_2026.pdf p.2).
:::

::: summary {#esp-sum}
Event studies fail when the window is long enough for other news, when the event leaks or is anticipated, or when the counterfactual model is wrong; a significance test cannot separate the effect from the model. Start before day 0 if leakage is possible, keep windows short and report a short and a long one. For long horizons use BHAR or calendar-time portfolio regressions. Placebo tests reveal a biased model.
:::
