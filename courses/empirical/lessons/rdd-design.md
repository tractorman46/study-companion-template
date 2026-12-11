---
concept: emf:rdd-design
title: "Regression discontinuity: a cutoff in a running variable as a source of as-good-as-random variation"
est_minutes: 12
---
:::: pretest {#rdd-pre}
Students who fail a first university exam drop out more often than students who pass. Does that show that failing causes dropping out? Which students would you compare instead?

::: answer
No: weaker students both fail more and drop out more. Compare students just below and just above the passing mark, who are alike in everything except that one point. The lesson builds this comparison.
:::
::::

::: intuition {#rdd-int src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:2,4,5,6,7,8,9,10,11,12,13,35"}
Policy makers draw lines: a tax discount only for firms younger than 5 years, a quota of at least 40% women directors, a higher parental benefit only for children born from 1 January 2007 on (a child born on 31 December 2006 gets nothing) (slides p4-7). Each line is a sharp cutoff: units on one side are treated and units on the other side are not. That is the core of a [[regression-discontinuity|regression discontinuity design]] (RDD).

The naive comparison of treated and untreated units fails because treatment status is usually tied to the hidden characteristics that also drive the outcome, an [[omitted-variable-bias|omitted variable]] problem (p9). The RDD sidesteps it. Very close to the cutoff, which side a unit lands on is nearly arbitrary, so units just below and just above are on average the same in everything else, and the gap between them can be read as a [[causal-effect|causal effect]]. Step by step: (1) find the [[running-variable|running variable]], the score that determines [[treatment]] (p11); (2) find the cutoff; (3) compare the outcome just on either side; (4) argue that nothing else changes at the cutoff.

**Example 1 (the lecture's running example).** The research question is the effect of failing the very first university exam, financial mathematics after 7 weeks, on dropping out, for male students (p8). Failing is correlated with ability (p9). In 2011 a student needed 20 of 45 points to pass, so compare 20 points (just passed) with 19 (just failed): the assumption is that they are the same on average, differing by one point (p10). The running variable is recentred so that 0 means exactly enough to pass and -1 means one point short (p11). Treatment is a sharp function of it: everyone below the line fails, everyone at or above passes (p12). The data cover 4,885 male students, exams 2010-2017, with dropout observed until November 2022 (p13).

**Example 2 (numeric, fictional).** Suppose a fictional firm subsidy goes to firms with fewer than 100 employees. Firms with 99 employees average 4% growth and firms with 101 average 3%. If 99 and 101 are comparable in everything else, the subsidy raised growth by about 1 percentage point, but only for firms of about 100 employees.

That last clause matters. The RDD gives the average effect at the cutoff, not for everyone. In the exam example the cutoff sits around the 12th percentile of points, so the result describes students near that mark and says nothing about how the top 5% would react to failing (p35).
:::

::: visual {#rdd-vis src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:11,12,35"}
| Element | Exam example | Policy example (fictional numbers above) |
|---|---|---|
| Running variable | points, recentred (0 = just enough) | number of employees |
| Cutoff | 0 | 100 |
| Treated side | below (fail) | below (subsidy) |
| Comparison | just below vs just above 0 | 99 vs 101 employees |
| Effect applies to | students near the 12th percentile | firms near 100 employees |
:::

:::: worked {#rdd-work src="exams/exam_final.pdf:4"}
**Worked example (past exam Q3.1-3.2, 6 points of 21; model answer, the exam has no official answers).** A government subsidy is assigned by a rule. A binned scatterplot shows next-year growth (%) against total assets (USD m), with separate local linear fits on each side of 3. (1) What is the running variable and how is treatment likely allocated? (2) What is the causal effect, in economic terms?

1. The running variable is total assets in USD m. Firms below the USD 3m cutoff are likely the ones that get the subsidy: the subsidy is meant to raise growth, and growth is higher on the left of 3. The fits jump at 3, consistent with a sharp size rule. Firms just below and just above 3 should be alike in other ways, so the jump is attributable to the subsidy.
2. Read the jump at 3: growth is about 5% just left of the cutoff and about 3% just right (inferred from the figure).
3. **Conclusion:** the subsidy raises next-year growth by about 2 percentage points for firms with total assets close to USD 3m. It says nothing about much smaller or larger firms.

::: why Why is the left minus right difference the effect and not the slope of the line?
The slope shows how growth changes with size; the effect is the vertical gap between the two fits at the cutoff itself.
:::
::::

::: breaks {#rdd-breaks src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:15,16,17,35,42"}
- **Units can steer their score.** If units sort to the favourable side, those just on either side differ and the jump is not causal (next lesson).
- **Other things also change at the cutoff.** Then the jump mixes several effects, and "as good as random" fails (p16).
- **Effect far from the cutoff.** The estimate applies at the cutoff only; it may not be the effect that matters (p35, p42).
- **Few observations near the cutoff.** The design needs many units close to the line (p42).
:::

::: connections {#rdd-conn src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:3,41,42,44,45"}
The next lesson tests whether the design is valid; later lessons cover how to estimate the jump and the fuzzy RDD, where the cutoff only changes the probability of treatment. Benefits: few main choices, plot the raw data, transparent and intuitive; drawbacks: the cutoff effect, the need for many observations (p41-42). Thesis idea: close elections, with vote margin as the running variable, where narrow wins are close to random (p44-45). Common mistake: generalising the effect to units far from the cutoff.
:::

:::: check {#rdd-chk}
1. Why compare students with 19 and 20 points rather than all passers with all failers?

::: answer
Failing is correlated with ability, so all-passers vs all-failers is confounded; students one point apart are similar on average (p9-10).
:::

2. Perturbation: the result is a 2 percentage point jump at USD 3m. Can you conclude the subsidy would raise growth by 2 points for a firm with USD 10m of assets? Why?

::: answer
No. The RDD gives the effect at the cutoff only; far from it, firms differ and no comparison group exists (p35).
:::
::::

::: exam {#rdd-exam}
Signal emf-s02: the exam is linked to the assignments; there is no RDD assignment, yet last year's exam gave RDD 21 of 103 points. Last year's Q3.1-3.2 asks for the running variable, the treatment rule and the effect read from the figure (exam p4); Q4.6 also uses a cutoff (board quota, exam p6).
:::

::: summary {#rdd-sum}
An RDD uses a cutoff in a running variable: units just on either side are nearly alike, so the jump in the outcome at the cutoff is a causal effect. It holds only for units near the cutoff. Identify the running variable, the treated side and the size of the jump.
:::
