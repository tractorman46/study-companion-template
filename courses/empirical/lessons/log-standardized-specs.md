---
concept: emf:log-standardized-specs
title: "Logs and standardized variables: level-log, log-level and log-log coefficients, and effects per standard deviation"
est_minutes: 12
---
:::: pretest {#lss-pre}
A regression of points on log age gives a coefficient of -17.36. Is that "17 points fewer per year"?

::: answer
No. With a logged variable the unit is a percentage change, not a year. The lesson shows how each of the four log set-ups is read.
:::
::::

::: intuition {#lss-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:38,39,46,47; exams/exam_final.pdf:2" source=general}
Taking natural logs changes what "one unit" means: a one-unit change of $\ln X$ is a proportional change of $X$, and a change in $\ln Y$ is a proportional change in $Y$. The coefficient always keeps the form "change in the outcome for a one-unit change in the predictor", only the units change.

| Case | Model | Reading of $\beta$ | Example |
|---|---|---|---|
| level-level | $Y$ on $X$ | 1 unit of $X$: $\beta$ units of $Y$ | Age: $-0.75$ points per year |
| level-log | $Y$ on $\ln X$ | 1% rise in $X$: $0.01\beta$ units of $Y$ | Log Age $-17.36$: $-0.17$ points |
| log-level | $\ln Y$ on $X$ | 1 unit of $X$: $100(e^{\beta}-1)\%$ change in $Y$ | German 0.17: $+18.5\%$ |
| log-log | $\ln Y$ on $\ln X$ | 1% rise in $X$: $\beta\%$ change in $Y$ | $\beta$ is an elasticity |

**Level-log (p38-39).** Log Age $-17.36$ means a 1% older age goes with $0.01\times17.36=0.17$ fewer points (rounded), and a 10% increase with $0.1\times17.36=1.74$ fewer points. At age 20, 1% is about 2.4 months, so 2.4 months of age costs 0.17 points.

**Log-level (p47).** With $\ln(\text{Points})$ as outcome, German is 0.17: German students score $100(e^{0.17}-1)=18.5\%$ more points. GPA is $-0.37$: a one-point worse GPA means $100(1-e^{-0.37})=30.9\%$ fewer points. For small $\beta$ the shortcut $100\beta\%$ is close (0.17 gives 17%), but the exact formula matters as $\beta$ grows (here 17% vs 18.5%).

**Log-log (general knowledge plus exam).** In $\ln Y=\alpha+\beta\ln X+\epsilon$ both variables are in logs, and a small change in a log is approximately a percentage change, so a 1% rise in $X$ goes with a $\beta$% change in $Y$; $\beta$ is an [[elasticity|elasticity]]. The slides do not show this case, but the exam asks it (exam p2). Real-world example (general knowledge): if a firm's sales are regressed on advertising in logs and $\beta=0.3$, 10% more advertising goes with about 3% more sales.

**Standardizing (p46).** A [[standardized-variable|standardized variable]] subtracts the mean and divides by the SD, so it has mean 0 and SD 1. The GPA coefficient then reads as points per one-SD change: $-5.06$ instead of $-8.10$ per grade point. Nothing else changes: German stays 3.12, $R^2$ stays 0.29 and the t-statistics are the same; only the constant moves, to 24.60, since the reference is now average GPA instead of GPA 0. Standardizing makes coefficients on different variables comparable in size.
:::

:::: worked {#lss-work src="exams/exam_final.pdf:2; slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:39,47" source=general}
**Worked example (past exam Q1f, 2 points, answer unofficial).** "Consider the log-log regression $\ln(Y_i)=\alpha+\beta\ln(X_i)+\epsilon_i$, where $X$ is randomly allocated. A 1% increase in $X_i$ leads to a 0.5% increase in $Y_i$. Which value of $\beta$ is consistent?" Options: 0.5, 0.05, 0.005, 5, 50.

1. Argument: in a log-log model, $\beta$ is the percent change in $Y$ for a 1% change in $X$ (the elasticity). A 1% rise in $X$ with a 0.5% rise in $Y$ means $\beta=0.5$.
2. **Conclusion:** $\beta=0.5$.
3. Why the others fail: 0.05 and 0.005 are the level-log reading ($0.01\beta$) applied by mistake, or a decimal slip; 5 and 50 scale the response up by 10 or 100. Only 0.5 matches "0.5% per 1%".

Fictional follow-up: with the same $\beta=0.5$, a 10% rise in $X$ goes with about a 5% rise in $Y$ (approximation; the exact value is $1.10^{0.5}-1\approx4.9\%$).

::: why Why is "randomly allocated" mentioned?
It makes the coefficient a causal effect, rather than just an association; the question is only about reading the units.
:::
::::

::: connections {#lss-conn src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:38,39,46,47"}
Later lectures use log outcomes, for example returns and prices, so these readings come up again. Common mistakes: reading a log-level coefficient as percentage points, using $\beta$ for a "1 unit" change in a logged $X$ (it is per 1%, divide by 100 first), forgetting that the exact log-level formula is $100(e^\beta-1)$, and thinking standardizing changes significance or $R^2$.
:::

:::: check {#lss-chk}
1. Level-log, coefficient -17.36. What is the effect of a 10% increase in $X$?

::: answer
$0.1\times(-17.36)=-1.74$ points.
:::

2. Log-level, coefficient 0.17. What is the exact percent effect of a one-unit rise in $X$?

::: answer
$100(e^{0.17}-1)=18.5\%$ more.
:::

3. If we standardize GPA, what happens to the GPA coefficient, the German coefficient and $R^2$, and why?

::: answer
The GPA coefficient changes (-8.10 becomes -5.06) because the unit is now one SD. German (3.12) and $R^2$ (0.29) do not change because standardizing only rescales GPA, so the fit is identical.
:::
::::

::: exam {#lss-exam}
Past exam Q1f (2 points) asks which log-log coefficient gives a 0.5% response to a 1% rise: 0.5. Expect to pick the correct reading of level-log, log-level and log-log, and to convert a coefficient with the formulas given in the exam document.
:::

::: summary {#lss-sum}
Logs turn units into percent: level-log gives $0.01\beta$ units per 1%, log-level gives $100(e^\beta-1)\%$ per unit, log-log gives an elasticity ($\beta$% per 1%). Standardizing rescales a variable to one SD, changing only its coefficient (and the constant), not the fit or the test statistic.
:::
