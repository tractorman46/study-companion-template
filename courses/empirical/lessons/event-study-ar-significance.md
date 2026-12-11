---
concept: emf:event-study-ar-significance
title: "Abnormal returns in practice: estimation and observation periods, cumulating and testing"
est_minutes: 12
revised: 2026-12-06
revision_note: "Rebuilt on the lecture 3 slides: AAR, CAR, CAAR, window choice with turnover, dollar value and cross-sectional t-test; worked example is past exam Q2.4."
---
:::: pretest {#ear-pre}
A stock has an abnormal return of 5% on the event day. Is that big?

::: answer
It depends on how noisy the stock normally is. A 5% gap is large for a calm stock and ordinary for a wild one. The lesson compares the gap with its usual noise.
:::
::::

::: intuition {#ear-int src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:12,13,14,15,16,17,18,19,20"}
Time is counted in trading days around the event: $t=0$ is the event day, $t=-1$ the trading day before (p12). The [[abnormal-return|abnormal return]] is the actual minus the expected return, $AR_{i,t}=R_{i,t}-E[R_{i,t}]$. The expected return comes from a model fitted in the [[estimation-period|estimation window]]; we then read ARs in the [[event-window|event window]] $[\tau_1,\tau_2]$ (the Effect chapter says "observation period", [[observation-period|observation period]]).

**Example 1 (real data, slides).** Averaging one day's AR over $N$ events gives the average abnormal return, $AAR_t=\frac1N\sum_i AR_{i,t}$. For four patent events with ARs of -0.2%, 14.0%, 1.5% and 1.7% on day 0 it is 4.25% (p13). Summing over days gives the [[car|CAR]]. Amazon's ARs on days -2 to +2 are 2.1, -0.9, 1.5, 29.9 and -4.6, so $CAR_{[-2,+2]}=28.0\%$ (p14-15). Averaging CARs over events gives the [[caar|CAAR]].

Plotting the CAAR from day -10 (p16) answers three questions: is it flat before day 0 (no pre-trend, no anticipation), when does it jump, and how big is the total (by eye, about 4.5% at day 0, 16% at +1, 28% at +2).

Which days belong in the window? Start from economic reasoning: begin earlier if news may leak, end later if the news is complex or arrives after the close, and keep it short, since each extra day adds noise (p17). Better, measure it. [[turnover|Turnover]] is daily volume divided by shares outstanding, and it rises on the days the news is priced (p18). KPSS regress turnover on dummies for each day around a patent grant; it rises mostly on the first two days after, so they use $[0,+2]$, Tuesday to Thursday (p19).

The window changes the answer: Genex has $CAR_{[0,+2]}=62.6\%$ but $CAR_{[-2,+2]}=50.9\%$, because day -1 has an AR of -13.5% (p19). Report a shorter and a longer window.

Finally, dollars: the market already expected 56% of grants, so the reaction is only the surprise and KPSS scale by $1/(1-0.56)=2.27$, keep the non-negative patent-related part, and multiply by market value the day before; the median patent is worth about USD 3.2 million in 1982 dollars (p20).
:::

::: visual {#ear-vis src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:14,15"}
Amazon, 2001 (AR in %):

| Day | -2 | -1 | 0 | +1 | +2 | CAR[-2,+2] |
|---|---|---|---|---|---|---|
| AR | 2.1 | -0.9 | 1.5 | 29.9 | -4.6 | **28.0** |
:::

:::: formal {#ear-formal src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:26,27,28,29; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:16"}
1. [definition] One event: compare the AR with the firm's own noise, the standard deviation of its ARs in the estimation window (slides p27; the reading uses $t=AR/SD$, p16: Google, .054/.021 = 2.571).
2. [definition] Many events, the cross-sectional t-test (p28): $t=\sqrt N\,CAAR/S_{CAAR}$ with $S^2_{CAAR}=\frac1{N-1}\sum_i (CAR_i-CAAR)^2$.
3. [economics] The test divides the average by the spread of the CARs across events, so it needs many events and a spread that is small relative to the average.
4. [economics] Refinements (p29), intuition only: Patell divides each AR by its firm's SD so volatile stocks weigh less; BMP also allows the event to raise volatility; Kolari-Pynnönen adjust for correlation between firms with the same event date; sign and rank tests ask whether the share of positive ARs differs from 50% and resist outliers.
5. [economics] The lecturer: "I do not expect you to calculate these test statistics by hand, but to understand their intuition and drawbacks" and "The choice of events (how close to random) matters much more than the choice of significance test" (p29).
::::

:::: worked {#ear-work src="exams/exam_final.pdf:3; slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:18,19"}
**Worked example (past exam Q2.4, 3 points, no official answer).** "Can you think of a measurable way to help you determine the length (start and end) of the event window apart from stock returns? (2-3 sentences max.)"

1. Argument: when news is priced, people trade. So trading activity, which is separate from returns, should be elevated exactly on the days the market digests the news.
2. Measure turnover (volume over shares outstanding) and regress it on a dummy for each day around the event; the window runs over the days with clearly higher turnover (KPSS, p18-19).
3. Why it matters: Genex $CAR_{[0,+2]}$ is 62.6% but $CAR_{[-2,+2]}$ is 50.9%; the extra days add a -13.5% AR.
4. **Conclusion (model answer):** Use trading volume or turnover. Regress turnover on day dummies around the event and set the window to the days where turnover is abnormally high, since this is when the news is priced. This avoids adding noise days or cutting off the reaction.

::: why Why is volume a useful check that does not use returns?
A window picked from returns would partly be picked by the result itself. Turnover is an independent signal of when the market was busy.
:::
::::

::: connections {#ear-conn src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:17,19; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:16,17"}
Assignment 1 applies this recipe: choose the date and window, report CARs with N and t-statistics. The next lessons cover pitfalls and regressions on CARs. Common mistakes: confusing sum (CAR) with average (AAR), mixing calendar and trading days, and choosing the window after seeing the returns.
:::

:::: check {#ear-chk}
1. Which two quantities does the cross-sectional t-test compare?

::: answer
The CAAR (average effect) against $S_{CAAR}$, the spread of CARs across events, scaled by $\sqrt N$.
:::

2. Fictional: $N=25$ events, CAAR = 2%, $S_{CAAR}$ = 5%. What is $t$?

::: answer
$t=\sqrt{25}\times 2/5=2.0$, just above 1.96, so significant at 95%.
:::

3. Amazon's ARs on day 0, +1, +2 are 1.5, 29.9 and -4.6. What is $CAR_{[0,+2]}$ and how does it compare with 28.0%? Why?

::: answer
1.5 + 29.9 - 4.6 = 26.8%, lower than 28.0% because the window drops days -2 and -1, which added 2.1 - 0.9 = 1.2 points. The window changes the number.
:::
::::

::: exam {#ear-exam}
Signal emf-s02: the exam is linked closely to the assignments (L1 p16), and Assignment 1 requires CARs with N and t-statistics (p45). Past exam Q2.4 (3 points) asks how to choose the event window. Closed book without calculators, so expect simple AR, CAR and t computations.
:::

::: summary {#ear-sum}
Abnormal return is actual minus expected, read in event time. Averaging over events gives AAR, summing over days CAR, both gives CAAR. Pick the window from economics and from turnover, since it changes the result. Test the CAAR with $t=\sqrt N\,CAAR/S_{CAAR}$, but good events matter more than the test.
:::
