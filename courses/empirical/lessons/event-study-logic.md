---
concept: emf:event-study-logic
title: "The event-study idea: predict the counterfactual from before the event"
est_minutes: 12
revised: 2026-12-06
revision_note: "Now based on the lecture slides: the Challenger case, how to choose events and the event day, and the patent-date example."
---
:::: pretest {#esl-pre}
A TV show's ratings fall after a new character joins. Is the character to blame?

::: answer
Not necessarily. If ratings were already falling before the character arrived, they might have kept falling anyway. The lesson shows how to separate the two (p.3).
:::
::::

::: intuition {#esl-int src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:3,4,5,9; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:1,2,3,4,5,6,7"}
An [[event-study|event study]] isolates the stock price effect of one discrete event (slides p5). It starts from a simple claim: "whatever changed from before the event to after is the effect of that treatment" (Effect p.1). The problem is that things change over time anyway: Time drives both "after the event" and the outcome, a back door, so it is a case of [[omitted-variable-bias|omitted variable bias]]. We cannot just control for Time, because it is almost the same variable as "after" (Effect pp.2-3).

The way out is the [[counterfactual|counterfactual]]: predict, from the pre-event data, what would have happened without the event. Effect = actual minus predicted (Effect p.4). The prediction can ignore the problem (fine only if the series is flat or the window is extremely short), extrapolate the pre-event trend, or predict from another variable such as the market (Effect pp.5-7).

**Example 1 (numeric, fictional).** A firm's weekly outcome was flat at 10 for many weeks and is 14 after the event. The prediction is 10, so the effect is 14 - 10 = 4. If it had been rising by 1 each week, the trend predicts 14, and the effect is 0. The same actual number gives a different answer because the counterfactual differs.

**Example 2 (real world, Challenger, slides p3-5).** On 28 January 1986 the shuttle exploded and nobody knew the cause; a presidential commission needed months to find it. Within minutes four contractors fell. Over the day, Morton Thiokol lost about 12% while Rockwell and Lockheed showed small or no reactions (Maloney and Mulherin 2003). The intraday figure (p4) shows Thiokol falling to about 0.91 of its opening price within an hour, while the others recovered. The market had identified the responsible firm long before the official investigation.

Two things follow. Event studies rely on market efficiency: prices absorb public information quickly, so the reaction appears at once and a short window is credible. And they quantify the economic value of an event in money terms (p5).

**Choice of events (p9).** The event day is the day the event becomes public information. Market-wide events (an interest rate hike) are harder than firm-specific ones: returns are correlated across firms, all firms are affected, and there is often no control group. Ideal events have no information leakage, are unanticipated, and are randomly allocated. We need hundreds, better thousands, of events for statistical power.

(The slides say "estimation window" and "event window"; the reading says "estimation period" and "observation period". The lesson glossary uses the reading's terms.)
:::

:::: worked {#esl-work src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:7,10"}
**Worked example (from the slides, p7-10; not a past exam).** Kogan, Papanikolaou, Seru and Stoffman (KPSS) estimate the economic value of a patent from the stock reaction to it. A patent has three dates: the filing date, the publication date and the grant date. Which is the event day, and why?

1. Argument: the event day is the day the event becomes public information (p9). Test each date against that.
2. Filing date: the firm applies, but the patent office does not make it public, so there is no news for the market and no significant reaction (p10).
3. Publication date: applications are published 18 months after filing, but only since 2000, so it cannot cover older patents (p10).
4. Grant date: the patent office announces that the application succeeded, and the market learns it that day. Grants are issued on Tuesdays (p10).
5. **Conclusion:** the grant date is $t = 0$. It is the day the market learns the application succeeded, and it is available for the whole sample.

::: why Why does a date that is not public carry no reaction?
Prices move on information. If nobody outside the firm knows about the filing, there is no news to react to, so no abnormal move can be traced to it. This is why the event day must be the public date.
:::
::::

::: connections {#esl-conn src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:3,9,10; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:3,4,7"}
The next lessons turn the stock-market version into formulas: normal-return models, then abnormal returns and tests. Regression-based versions come in the lesson on event-study regression, and threats such as confounding events, leakage and long horizons in the lesson on event-study pitfalls. Later, difference-in-differences (lecture 5) adds a control group to the same logic. Common mistakes: comparing after with before while ignoring a trend, using the date a firm acted rather than the date the market learned it, and trusting long horizons.
:::

:::: check {#esl-chk}
1. In the causal diagram, what is the back door, and why can we not just control for it?

::: answer
Time, which affects the outcome and also determines "after the event". Time and the after-event indicator are almost the same variable, so controlling for Time removes the very variation we use (Effect pp.2-3).
:::

2. Why are market-wide events (such as an interest rate hike) harder to study than firm-specific ones?

::: answer
Returns are correlated across firms, all firms are affected, and there is often no good control group (slides p9).
:::

3. Suppose KPSS had used the filing date as the event day instead of the grant date. What would they find, and why?

::: answer
No significant reaction: the filing is not public, so the market has nothing to react to (p10). The estimated patent value would be near zero for the wrong reason.
:::
::::

::: exam {#esl-exam}
Signal emf-s02: the exam is linked more closely to the assignments (lecture 1 p16). Assignment 1 is an event study on 674 Form 8-K filings in which the auditor resigned, and you must select the event date and justify it (lecture 3 p43-45). Expect to argue which date is public and unanticipated. The exam is closed book without calculators (syllabus `admin/syllabus_2026.pdf` p2).
:::

::: summary {#esl-sum}
An event study estimates an effect as actual minus a prediction of what would have happened, because Time is a back door that a before-after comparison ignores. The event day is the day the event becomes public; ideal events are unanticipated, free of leakage and numerous. It relies on market efficiency and works best over a short horizon, as in Challenger, where Morton Thiokol fell about 12% on the day.
:::
