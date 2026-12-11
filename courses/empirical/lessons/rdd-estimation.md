---
concept: emf:rdd-estimation
title: "Estimating an RDD: binned scatterplot, the regression, bandwidth, bins and functional form"
est_minutes: 12
---
:::: pretest {#rde-pre}
Students who score 19 points fail an exam and students who score 20 pass. You compare dropout rates of the two groups. Why would you rather not compare all failers with all passers?

::: answer
Students far below the threshold differ in ability from those far above, so a gap there mixes ability with the effect of failing. The lesson shows how to use only the comparison at the cutoff.
:::
::::

::: intuition {#rde-int src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:26,27,28,30,31,32"}
Estimating a [[regression-discontinuity|regression discontinuity]] starts with a picture. The [[binned-scatterplot|binned scatterplot]] (p.26) groups observations by the [[running-variable|running variable]] and plots the average outcome per bin, with no regression and no assumed functional form. You then ask: is there a jump at the cutoff, and does it have an economic interpretation? Only afterwards do you fit lines and read the jump as the [[causal-effect|causal effect]] at the cutoff.

**Example 1 (numeric, from the lecture's exam example).** The outcome is dropout among male students, the running variable is points relative to the pass mark, and failing is the [[treatment|treatment]]. In the figure (p.27-28) the fitted line on the left reaches about 22% dropout just below the cutoff, and the line on the right starts at about 12.5% just above it. The jump is about 22 - 12.5 = 9.5 percentage points, read off the figure. Students just either side of the cutoff are alike on average, so the jump is the effect of failing. The regression on the full sample gives 10.4 percentage points (p.31), close to the reading off the figure.

The lines slope downward on both sides, so you cannot simply compare group means: the regression measures the gap between the two lines at the cutoff.

**Example 2 (fictional).** A fictional bank guarantees loans only for firms with fewer than 50 employees. Large firms grow differently from small ones anyway, so you fit a trend on each side and take the gap between the two trends at exactly 50, not the raw difference between all small and all large firms.

Three choices shape the estimate. The bandwidth is how far from the cutoff you use data (p.32). The bin width controls how the scatterplot looks (p.33). The functional form is the shape of the line on each side (p.34). The lecture recommends data-driven defaults for each (p.41).
:::

::: visual {#rde-vis src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:31"}
The slide's results for the effect of failing on dropout, robust t-statistics in parentheses (p.31), show the bandwidth trade-off.

| Sample | Fail (jump at cutoff) | robust t | N |
|---|---|---|---|
| Full sample | 0.104 | 3.16 | 4,885 |
| Bandwidth +-15 points | 0.081 | 2.26 | 3,022 |
| Bandwidth +-10 points | 0.086 | 1.98 | 1,939 |
| Bandwidth +-5 points | 0.130 | 2.12 | 927 |

The estimate moves between 0.081 and 0.130, and the t-statistic falls from 3.16 to about 2 as N shrinks, because fewer observations are less precise.
:::

:::: formal {#rde-formal src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:11,30"}
The regression on slide 30 is $Dropout_i = \alpha + \beta_1 Fail_i + \beta_2 Points_i + \beta_3 Fail_i \times Points_i + \varepsilon_i$.
1. [definition] $Points_i$ is the running variable recentred at the cutoff: 0 means exactly enough to pass, -1 one point short (p.11). Recentring makes the intercept and the jump readable directly at the cutoff.
2. [definition] $Fail_i = 1$ if $Points_i < 0$ and 0 otherwise. Treatment is fully determined by the running variable (sharp design).
3. [identity] For students who pass ($Fail=0$): $E[Dropout] = \alpha + \beta_2 Points$. At $Points=0$ this is $\alpha$, the dropout rate at the threshold for students who just pass.
4. [identity] For students who fail ($Fail=1$): $E[Dropout] = (\alpha + \beta_1) + (\beta_2 + \beta_3) Points$. At $Points=0$ this is $\alpha + \beta_1$.
5. [definition] $\beta_1$ is the difference between the two lines at the cutoff: the jump in dropout just below the threshold. It is the [[regression-coefficient|coefficient]] of interest.
6. [definition] $\beta_2$ is the slope above the threshold; $\beta_3$ is the difference in slope below, so the slope below is $\beta_2 + \beta_3$ (p.30).
7. [assumption] Students just above and below are alike except for passing, and the lines have the right shape near the cutoff. Then $\beta_1$ is the causal effect at the cutoff.
8. [definition] Estimate by [[ols-regression|OLS]]; the [[t-statistic|t-statistic]] on $\beta_1$ uses robust standard errors (p.31).
::::

:::: worked {#rde-work src="exams/exam_final.pdf:4"}
**Worked example (past exam Q3.3, 5 points; model answer, since the exam has no official answers).** A government subsidy goes to firms with total assets below USD 3m. "Write the regression equation for the RDD with Greek letters."

1. Running variable: total assets, recentred at the cutoff so that 0 means exactly USD 3m. Treatment: $Treated_i = 1$ if assets are below USD 3m.
2. Equation: $Growth_i = \alpha + \beta_1 Treated_i + \beta_2 (Assets_i - 3) + \beta_3 Treated_i \times (Assets_i - 3) + \varepsilon_i$, where $Growth_i$ is next-year growth in percent.
3. $\alpha$: expected growth of firms exactly at USD 3m without the subsidy (the line on the untreated side at the cutoff). $\beta_1$: the jump in growth at the cutoff, the effect of the subsidy. $\beta_2$: slope of growth in assets above the cutoff. $\beta_3$: how much the slope differs below the cutoff. $\varepsilon_i$: all other determinants of growth.
4. **Conclusion:** $\beta_1$ is the effect of the subsidy for firms near USD 3m. The exam figure shows a gap of about 2 percentage points (growth about 5% on the left, about 3% on the right, Q3.2), so you would expect $\beta_1$ near +2.

::: why Why subtract 3 from Assets?
Without it, $\alpha$ would be growth at assets of zero, outside the data. Subtracting 3 puts the cutoff at 0.
:::
::::

::: breaks {#rde-breaks src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:32,33,34,42,43"}
- **Wrong functional form.** Straight lines fitted to a curved relation can create a jump (p.43): binned investment rises smoothly with firm size, yet the two fits end at about 12 and start at about 14. High-order polynomials are no fix: they weight far-away points heavily (p.34); check a quadratic.
- **Bandwidth too wide.** Far-away observations pull the estimate; too narrow loses power (p.32).
- **Bins too wide or too narrow.** Wide bins smooth and can hide a jump; narrow bins are noisy (p.33).
- **Too few observations near the cutoff.** The design needs many observations near the cutoff (p.42).
:::

::: connections {#rde-conn src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:19,35,41,42"}
The effect holds only at the cutoff (p.35). The validity lesson covers the density test and covariate continuity; the fuzzy-RDD lesson covers cutoffs that only change the probability of treatment. Common mistakes: reading the jump from raw group means instead of the fitted lines at the cutoff, and trusting a jump that appears only for one bin width or polynomial.
:::

:::: check {#rde-chk}
1. In the regression $Dropout = \alpha + \beta_1 Fail + \beta_2 Points + \beta_3 Fail \times Points + \varepsilon$, which coefficient is the causal effect and what does $\alpha$ mean?

::: answer
$\beta_1$, the jump at the cutoff. $\alpha$ is the dropout rate at the threshold for students who just pass.
:::

2. What happens to the estimate and its precision if you move from the full sample to a bandwidth of +-5 points (p.31)?

::: answer
The estimate changes from 0.104 to 0.130 and the t-statistic falls from 3.16 to 2.12, because N falls from 4,885 to 927. Comparability near the cutoff improves, but precision drops.
:::
::::

::: exam {#rde-exam}
Signal emf-s02: the exam is linked to the assignments, and last year's exam gave RDD 21 of 103 points. Q3 (exams/exam_final.pdf p4) asks for the running variable, the effect in economic terms, the regression equation (5 points) and validity checks, so be ready to write the equation and define every Greek letter.
:::

::: summary {#rde-sum}
An RDD starts with a binned scatterplot and then fits a line on each side of the cutoff; the jump between the lines at the cutoff is the effect, $\beta_1$ in the interacted regression with a recentred running variable. The bandwidth trades comparability against precision, bins trade noise against hiding a jump, and straight lines on a curved relation can create a false jump. Avoid high-order polynomials and check robustness.
:::
