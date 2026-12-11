---
concept: bf:ben-david-graham-harvey-2013
title: "Ben-David, Graham & Harvey (2013): CFO miscalibration, investment and leverage"
est_minutes: 12
revised: 2026-12-11
revision_note: "New: mock exam Q3 (this paper) with a model answer; exam block now cites the mock pattern."
---
:::: pretest {#bgh-pre}
Imagine you ask a thousand CFOs for an 80% confidence interval for next year's S&P 500 return. What share of realized returns would you expect to fall inside the intervals, and what do you expect to find if CFOs are not well calibrated?

::: answer
If CFOs were well calibrated, about 80%. The paper finds only about 36%: their intervals are far too narrow. That is [[miscalibration|miscalibration]] (overprecision), and the paper asks whether it also shows up in corporate decisions.
:::
::::

::: intuition {#bgh-int src="slides/ABF 3 - CEO Overconfidence.pdf:17,18; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:1,3"}
**Research questions** (slide 17). (1) Are CFOs miscalibrated, meaning is the distribution of their predicted market returns too narrow? (2) Does miscalibration affect corporate planning and forecasting? (3) Does it affect investment and leverage?

**Why it matters.** Miscalibration is overestimating the precision of your own forecasts, that is, underestimating variance (paper p3). The paper uses "miscalibration" and "overprecision" interchangeably. It is distinct from the [[better-than-average-effect|better-than-average effect]], the [[illusion-of-control|illusion of control]] and optimism (overestimating the mean). The survey asks for a central forecast and an interval, so the data separate the first moment (optimism) from the second (miscalibration), one branch of [[overconfidence|overconfidence]].
:::

:::: formal {#bgh-formal src="slides/ABF 3 - CEO Overconfidence.pdf:18; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:7,8,9"}
**Data** (slide 18). 13,300 quarterly predictions of S&P 500 returns, a 10-year panel 2001-2011. Each CFO gives a point estimate and an 80% interval: a return level with a 1-in-10 chance of the actual return being below it, x(0.10), and one with a 1-in-10 chance of being above it, x(0.90).

1. [definition] Imputed volatility: $\hat\sigma_i = \dfrac{x(0.90) - x(0.10)}{Z}$ with $Z = 2.65$, the width of an 80% interval of a normal distribution in [[standard-deviation|standard deviations]] (paper p7).
2. [definition] Miscalibration = imputed volatility times $-1$, standardized to mean 0 and sd 1 within each survey date (p8). Short-term (ST) uses the one-year question, long-term (LT) the 10-year question, with LT volatility scaled by $\sqrt{10}$.
3. [definition] Optimism = the CFO's expected return, standardized across CFOs at each date (p9).
4. [assumption] The CFO's belief is normal, needed to turn an interval into a volatility.
5. [economics] Standardizing within date captures who is more overprecise than peers at that date. It looks like a stable trait: a CFO with imputed volatility below the VIX has a 98.3% chance of being below it next period (p9).
::::

::: intuition {#bgh-res src="slides/ABF 3 - CEO Overconfidence.pdf:19,20,21,22,23; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:1,4"}
**CFOs are overprecise.** Only 36% of realizations fall inside the 80% intervals (slide 19; paper 36.3% on p4, 36.6% on p30). Average interval width is 14.5%, against a historical 10th-90th percentile spread of 42.2% for one-year returns, and only 3.4% of CFOs give an interval wider than 42.2% (p4). Realized volatility is centred around 12% while imputed volatility is centred around 4% (slides 21-22); the lowest realized volatility is 5.1%.

**Worse when uncertainty is high** (slide 20: why?). In quarters with above-median VIX the intervals include the outcome only 23.0% of the time; in the least volatile quarters it is still only 59% (p4). CFOs lower the lower bound when uncertainty rises, but nowhere near enough for the rise in true uncertainty (pp.1, 4). So the shortfall is largest when the [[vix|VIX]] is high.

**Less severe at long horizons** (slide 23: why?). The slide hints at representativeness. The paper (p4) notes that long-term intervals are wider when CFO opinions disperse, consistent with parameter uncertainty: people recognise they do not know the long-run mean. Education and age raise long-term miscalibration, reminiscent of the geologists' [[metaknowledge|metaknowledge]] problem.

**Link to firm decisions** (slides 24-26). Greater market miscalibration goes with greater miscalibration about the CFO's own projects (own-firm IRR forecasts). On slide 25 the coefficient on ST miscalibration is 0.418 (N 331): a one-sd shift goes with 41.8% of an sd of own-firm IRR miscalibration. The paper's text rounds the same result to 41.7% (p26); either figure is fine in an exam. Optimism is insignificant. In the firm-level regressions (slide 26): LT miscalibration is associated with higher investment intensity (0.600**), and ST miscalibration with higher leverage (1.324***).

**Why ST miscalibration goes with leverage** (slide 26: why?). A CFO who underestimates short-run volatility underestimates the distress risk of debt, so debt looks safer than it is.
:::

:::: worked {#bgh-work src="slides/ABF 3 - CEO Overconfidence.pdf:18,20,21,22; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:4,7"}
**Worked example: imputed volatility.** Use $Z = 2.65$.

1. Average CFO interval: width 14.5 points, so $\hat\sigma = 14.5/2.65 = 5.47\%$.
2. Historical benchmark: the 10th-90th spread of one-year returns is 42.2 points, so $\hat\sigma = 42.2/2.65 = 15.92\%$.
3. Fictional CFO with x(0.10) = -2% and x(0.90) = 12%: width 14, $\hat\sigma = 14/2.65 = 5.28\%$.
4. Reverse direction: an imputed volatility of 4% (the centre of slide 22) corresponds to an interval 10.6 points wide ($4 \times 2.65$); a realized volatility of 12% (the centre of slide 21) to 31.8 points.
::::

:::: worked {#bgh-mock src="exams/mock_exam.pdf:1; slides/ABF 3 - CEO Overconfidence.pdf:17,18,19,26,27; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:1,3,4,5,7"}
**Mock exam Q3 (exams/mock_exam.pdf p1, 9 points; no official solution, model answer written for this app).** "CFO overconfidence. a) What are the main findings of Ben-David et al. (2013) about CFO overconfidence? (3 points) b) Describe and critically evaluate their empirical setup. Why focus on CFOs? Why use surveys? (4 points) c) How does CFO overconfidence relate to leverage? Why? (2 points)"

**a)** CFOs are severely miscalibrated: their 80% intervals for the S&P 500 contain the realized return only about 36% of the time, because the intervals are far too narrow (average width 14.5 points against a historical 42.2). It is worst when uncertainty (the VIX) is high. Market miscalibration goes with miscalibration about the CFO's own projects, and with more investment and higher leverage.

**b)** Setup: 13,300 quarterly forecasts, 2001-2011, each with a point estimate and an 80% interval. Imputed volatility is (x(0.90) - x(0.10)) / 2.65, multiplied by -1 and standardized within survey date. Why CFOs: investment, own-project IRR forecasts and debt policy are all "activities in which CFOs play a prominent role" (BGH p3), so their beliefs can be linked to these corporate actions. Why surveys: they elicit the belief itself, including an interval, so the second moment (miscalibration) is separated from the mean (optimism); behaviour alone could not do that. Critique: normality is assumed to turn an interval into a volatility; the score is relative (the 36% hit rate shows that all are miscalibrated); respondents may self-select; firms may pick overprecise CFOs, which the new-CFO test addresses (investment rises after a miscalibrated CFO arrives) but the paper itself says it cannot conclude the relation is causal.

**c)** Higher short-term miscalibration goes with higher leverage (coefficient 1.324***). Why: a CFO who underestimates short-run volatility underestimates the risk of distress, so debt looks safer than it is and she borrows more.

::: why Why is the survey better than inferring beliefs from corporate choices?
Corporate choices mix beliefs with preferences and constraints, so a high-debt firm could simply be risk tolerant. An interval forecast measures the belief directly, and the later link to investment and leverage is then a result, not an assumption.
:::
::::


::: breaks {#bgh-breaks src="slides/ABF 3 - CEO Overconfidence.pdf:24,25,26,27,28; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:3,4,5,26,30"}
**Mechanism.** Executives overprecise about the market are overprecise about their own projects (the IRR result), so risk looks lower, and they invest and borrow more.

**Critique 1: selection of CFOs by firms** (slide 27). Firms with high investment and leverage may simply choose overprecise CFOs, so the link would not be causal.

**New-CFO test** (slide 27, paper pp.5, 30). The paper looks at the change in policy when a new CFO takes office. Investment intensity rises after a miscalibrated CFO arrives (Table VIII: LT miscalibration 0.724*). Why this is inconsistent with firms driving the effect: if firms hired overprecise CFOs to match policies they already had, policy would not change after the hire.

**A contradiction to know.** Slide 27 says this result suggests a causal relation. The paper (p5) is more cautious: "given our data, we are not able to conclude that the relation is causal." For an exam, state the test, say it is suggestive, and flag the paper's own caveat.

**Critique 2: survey self-selection.** CFOs who choose to answer may differ from those who do not (a general concern; the slides do not discuss it).

**Critique 3: the measure is relative.** Standardizing within date only ranks CFOs against each other; that all are miscalibrated comes from the 36% hit rate. The normality assumption is a convention, and the new-CFO coefficient (0.724*) is only marginally significant.
:::

::: connections {#bgh-conn src="slides/ABF 3 - CEO Overconfidence.pdf:24,26,28; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:3"}
This is "dark side" evidence: more investment and leverage. Malmendier and Tate (2005) use a different measure, and Hirshleifer, Low and Teoh show a bright side. Slide 28 stresses implications for investors, regulators and governance. Common mistakes: confusing optimism (mean) with miscalibration (variance), and claiming the new-CFO test proves causality.
:::

:::: check {#bgh-chk}
1. How does the paper measure miscalibration, and what does a higher score mean?

::: answer
Imputed volatility from the 80% interval, $(x(0.90)-x(0.10))/2.65$, times $-1$, standardized within survey date. A higher score means a narrower interval, so more overprecision.
:::

2. A CFO widens her interval from 14 to 21 points (fictional). What happens to her miscalibration score?

::: answer
Imputed volatility rises from $5.28\%$ to $21/2.65 = 7.92\%$. The score is minus this, so she is less miscalibrated.
:::

3. Why does the new-CFO test address selection?

::: answer
If firms only hired overprecise CFOs to fit existing policies, policy would not change after the hire.
:::
::::

::: exam {#bgh-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; for lecture 3 it chose Q3 on this paper (9 points), so this is the most likely paper to be asked. Be ready for (a) the main findings (the 36% hit rate, narrow intervals, worse when the VIX is high, link to investment and leverage), (b) the setup with critique, including why CFOs and why surveys, and (c) the leverage link and its reason. Slide prompts: why worse in high-VIX quarters (p20), why smaller long-term (p23), why short-term miscalibration goes with leverage (p26), why the new-CFO test is inconsistent with firms driving the effect (p27). Closed book (lecture 1 p5).
:::

::: summary {#bgh-sum}
CFOs give 80% intervals for the S&P 500 that contain the outcome only about 36% of the time, because the intervals are much too narrow, especially when the VIX is high. Imputed volatility (width divided by 2.65) turns this into a miscalibration score. Miscalibrated CFOs invest more (long-term) and borrow more (short-term), and the new-CFO test is suggestive but, per the paper, not proof of causality.
:::
