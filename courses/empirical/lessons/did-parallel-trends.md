---
concept: emf:did-parallel-trends
title: "DiD assumptions: parallel trends, no anticipation, no spillovers, and careful controls"
est_minutes: 12
---
:::: pretest {#dpt-pre}
Delaware's takeover rate rises 3 pp after a law and New Jersey's rises 1 pp, so DiD says +2 pp. Name one thing that could make +2 pp wrong even though the arithmetic is right.

::: answer
Several: Delaware might have risen faster than New Jersey anyway, firms might have reacted before the law, or bidders might have moved from New Jersey to Delaware. The lesson sorts these into named assumptions.
:::
::::

::: intuition {#dpt-int src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:11,22,23,24,25; readings/W5 Huntington-Klein - The Effect, Ch18 Difference-in-Differences.pdf:9,10,11,12,13,14,19,20,21,22"}
The 2x2 [[difference-in-differences|DiD]] answer is only as good as its counterfactual. The assumptions say when the [[control-group|control group]]'s change is a fair stand-in.

**Parallel trends** (p11). Absent [[treatment|treatment]], the change in the outcome would have been the same for both groups. This can never be tested in the post period, because we do not see Delaware without the law. What we can do is check [[pre-trends|pre-trends]]: if several pre periods exist, did the two groups move in parallel before? Multiple post periods show timing: immediate effect, delayed effect or reversal (Effect, untreated groups and parallel trends; supporting them with prior trends and placebo tests). Pre-trends that run parallel make the assumption more believable, but do not prove it.

*Numeric example (fictional).* Suppose DE's rate was 4%, 5%, 6% in 2012-2014 and NJ's was 2%, 2%, 2%. DE was rising 1 pp a year and NJ not at all, so the trends were not parallel before the law. Part of DE's later jump would have come anyway, and the DiD would credit it to the law.

**No anticipation** (p22). If units react before the law takes effect, the pre period is already contaminated. Timing problem: firms adjust before the effective date, which shows up as a pre-trend and understates the effect at the event date; the slides' solution is to use the announcement date as the event date. Sorting problem: units change characteristics to get into or out of treatment; the solution is to define treatment with characteristics measured before the announcement.

**No spillovers, consistent treatment** (p23). The [[sutva|SUTVA]] says first that a unit's outcome depends only on its own treatment, and second that the treatment is well defined, with no multiple versions (heterogeneous implementation, partial enforcement, informal exemptions). Real-world example from the slides: if the Delaware law makes Delaware targets easier to take over, bidders may move from NJ to DE targets. NJ takeovers fall, the control change shrinks, and the DiD (DE change minus NJ change) gets bigger. So the DiD overstates the effect.

**Controls** (p24). Controls that are constant within a unit or within a period are absorbed by the fixed effects. Parallel trends may hold only conditional on covariates. Beware post-treatment "control" variables: if the treatment affects the control, including it biases the estimate (the treatment's own effect runs through it).

**Continuous DiD** (p25). With a dose (such as distance to the Meuse flooding times Post) instead of a treated/control dummy, a stronger parallel trends assumption is needed.
:::

::: visual {#dpt-vis src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:11,22,23,24"}
| Assumption | What it rules out | Typical check or fix |
|---|---|---|
| Parallel trends | Treated group trending differently anyway | Pre-trends (untestable post) |
| No anticipation | Reaction before the effective date | Announcement date as event date; pre-announcement characteristics |
| SUTVA: no spillovers | Control group affected through the treated one | Think through who could move between groups |
| SUTVA: consistent treatment | Several versions of the law | Define treatment carefully |
| Controls | Bad post-treatment controls | Use only pre-treatment or fixed variables |
:::

:::: worked {#dpt-work src="exams/exam_final.pdf:5; slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:11,24"}
**Worked example (past exam Q4.4, 7 points).** "Can you think of an alternative canonical research design to exploit such a board quota? What main assumption does your chosen research design require? Argue why you think this assumption would be more/less demanding compared to an IV setting." (3-4 sentences max). No official answer exists; the answer below is a model answer based on the slides.

1. Design: a DiD. Treated firms are those below 40% women before the quota (they must change); control firms are those already above 40% (not forced to change). Compare acquisitions before and after 2019.
2. Main assumption: parallel trends in acquisitions. Without the quota, acquisitions of low-female-share firms would have changed like those of high-female-share firms (p11).
3. More or less demanding than IV? The exam's IV uses Treated x Post as the instrument, so it needs the exclusion restriction (the quota affects acquisitions only through the female share) on top of relevance. The DiD needs only parallel trends for the effect of the quota itself, and pre-trends give a partial check. The exclusion restriction cannot be checked at all. But the DiD estimates the effect of the quota, not of female share per se, and parallel trends is demanding because firms with few women may differ in size or trend. I would call DiD less demanding than IV for the quota's effect, but not for the effect of female representation.
4. **Conclusion:** DiD with parallel trends as the main assumption, which is partly checkable with pre-trends, unlike the IV's exclusion restriction.

::: why Why is "partly testable" an advantage?
You can look at pre-trends, a placebo check, and fail the design visibly; the IV exclusion restriction concerns a channel we never observe.
:::
::::

::: breaks {#dpt-breaks src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:11,22,23,24; readings/W5 Huntington-Klein - The Effect, Ch18 Difference-in-Differences.pdf:19,20,21,22"}
- **Parallel trends fails.** The DiD absorbs the trend gap into the estimate; the bias has the sign of the gap, and the post period cannot reveal it.
- **No anticipation fails.** Pre-period outcomes already respond, so the baseline is shifted and the effect at the event date is understated (p22).
- **No spillovers fails.** The control group is changed by the treatment. In the Delaware example NJ takeovers fall, and the DiD overstates the effect (p23).
- **Controls are post-treatment.** If the treatment moves a control, including it removes part of the true effect (p24).
:::

::: connections {#dpt-conn src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:11,12,25"}
Event-study plots in the next lesson show pre-trends at every period before the law, and Assignment 3 asks you to defend your choice of control group. Staggered adoption and two-way fixed effects bring new problems in later lessons. Common mistakes: saying parallel trends "can be tested" (only the pre-period can), saying that equal levels are needed (only equal changes), and forgetting the direction of the spillover bias.
:::

:::: check {#dpt-chk}
1. Why can parallel trends never be tested directly?

::: answer
It concerns the counterfactual change of the treated group in the post period, which is never observed. Only pre-trends can be compared (p11).
:::

2. In the Delaware example, what if bidders moved from DE to NJ targets instead? Which way is the DiD biased, and why?

::: answer
NJ takeovers would rise, the control change would grow and the DiD (DE change minus NJ change) would shrink: the effect is understated. This mirrors the slide's case.
:::
::::

::: exam {#dpt-exam}
Signal emf-s02: the exam follows the assignments, and Assignment 3 focuses on the choice of control group (p35). Last year's exam Q4.4 (7 pts) asks for the main assumption of the alternative design to IV; for DiD the answer is parallel trends.
:::

::: summary {#dpt-sum}
DiD needs parallel trends (checkable only before treatment), no anticipation, no spillovers to the control group, and no post-treatment controls. Anticipation is handled by using the announcement date; spillovers bias the DiD in a direction you must work out. For a board quota, DiD relies on parallel trends rather than the IV exclusion restriction.
:::
