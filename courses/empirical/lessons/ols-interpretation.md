---
concept: emf:ols-interpretation
title: "Reading an OLS regression: conditional means, slopes holding others constant, dummies, reference groups, and statistical vs economic significance"
est_minutes: 12
---
:::: pretest {#ols-pre}
In the exam data, students who are one year older score 0.75 points less on average. Does that mean that getting older makes a student worse at financial mathematics?

::: answer
Not necessarily. The coefficient only describes how average points differ across ages. This lesson reads what a coefficient does and does not say; the causal question comes in later lectures.
:::
::::

::: intuition {#ols-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:32,33,34,35,36,37,38,40,41,42,43,44,45" source=general}
A relationship between two variables means that the [[distribution|distribution]] of one differs across values of the other (p32-33). The simplest summary is the [[conditional-mean|conditional mean]] $E[\text{Points}\mid\text{Age}]$: the average points among students of a given age. In the data these averages fall from about 32 at age 17 to about 14 at age 33, roughly along a line (p34). [[ols-regression|OLS]] fits that straight line by minimising the squared [[residual|residuals]], the gaps between observed and fitted points (p35-37). Squaring stops positive and negative gaps from cancelling.

**Example 1 (numeric, slides).** Regress points on age: the slope is $-0.75$ (t = -13.63), the constant 42.44, and $R^2=0.02$ (p38). A one-year-older student is associated with 0.75 fewer points. The prediction at age 20 is $42.44-0.75\times20=27.44$, at age 30 it is $19.94$. The [[r-squared|R-squared]] of 0.02 says age explains little of the variation across students, yet the slope is very precisely estimated; a low $R^2$ does not invalidate a coefficient.

**Multiple regression.** Now $\text{Points}_i=\beta_0+\beta_1\,\text{German}_i+\beta_2\,\text{GPA}_i+\epsilon_i$ (p40), with a [[dummy-variable|dummy]] German (1 if German) and GPA running from 1 to 4, where higher is worse. Table (p42): German 3.12 (8.94), GPA $-8.10$ ($-65.04$), constant 39.83, $N=10{,}404$, $R^2=0.29$. A slope is the average change in the outcome for a one-unit change in that variable, holding the other included variables constant (p41). So a one-point worse GPA goes with 8.10 fewer points among students with the same German status (p44). A dummy coefficient is a difference against the [[reference-group|reference group]]: German students score 3.12 more than non-German students with the same GPA.

The constant is the expected outcome when all predictors are zero, here a non-German student with GPA 0 (p45). GPA 0 is impossible, so the constant is an extrapolation and not a meaningful prediction. Check (fictional student): a German with GPA 2 gets $39.83+3.12-2\times8.10=26.75$.

**Testing a coefficient** is the same z-test as for heights (p43). $H_0:\beta_1=0$, $\hat\beta_1=3.12$, robust SE 0.35, so $z=3.12/0.35\approx8.9$ (the table says 8.94 because the SE is rounded). It exceeds 1.96, so reject: the number in parentheses is this test statistic. Stata calls it a t statistic, but with $N=10{,}404$ it equals the z statistic.

**Statistical vs economic significance** (p41). Statistical: is the estimate distinguishable from zero given sampling noise? Economic: is the size large enough to matter? German students' 3 extra points on a 45-point exam is about 7% of the scale; with $N$ this large, even tiny effects are significant, so always judge the magnitude too.

Real-world analogy (general knowledge, fictional numbers): a regression of fund returns on fund size with a size coefficient of -0.0001 percentage points per USD 1 billion might be highly significant in a huge sample and still irrelevant to an investor.
:::

:::: worked {#ols-work src="exams/exam_final.pdf:1,2; slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:41"}
**Worked example (past exam Q1d, 2 points, answer unofficial).** "In an OLS regression, the coefficient on a continuous independent variable represents:" 1 the change in the dependent variable from a one-unit change in the independent variable, holding other variables constant; 2 the percentage change in the dependent variable from a 1% change in the independent variable; 3 the difference in means between treated and control groups; 4 the effect after removing all within- and between-unit variation; 5 the slope only if both variables are standardized.

1. Argument: a slope is "average change in the outcome for a one-unit change in the predictor, holding the other included variables constant" (p41). GPA: $-8.10$ points per one-point change, German held fixed.
2. **Conclusion:** option 1.
3. Why the others fail: 2 describes a log-log elasticity, which holds only if both variables are in logs. 3 describes a dummy variable (treated vs control), not a continuous one. 4 describes nothing a plain OLS does; it would remove all the variation we use. 5 is false, the unstandardized slope is still a slope, only its units differ (-8.10 per grade point, not per SD).

::: why Why does "holding other variables constant" matter?
Without it the slope would mix in differences correlated with the variable, such as German status; with it we compare students who share the other included variables.
:::
::::

::: connections {#ols-conn src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:38,39,46,47,48,51"}
The next lesson changes the units (logs, standardizing); fixed effects and standard errors come later in the lecture. Common mistakes: reading a coefficient as causal, interpreting the constant when GPA 0 is impossible, treating a low $R^2$ as a reason to ignore a significant coefficient, and forgetting that a dummy compares with the reference group.
:::

:::: check {#ols-chk}
1. What is the predicted points for a student aged 30 using the age regression?

::: answer
$42.44-0.75\times30=19.94$.
:::

2. Fictional: a non-German student with GPA 3. Use the table (p42) to predict points.

::: answer
$39.83-3\times8.10=15.53$.
:::

3. What happens to the German coefficient's interpretation if we drop GPA from the regression, and why?

::: answer
It then compares German with non-German students without holding GPA fixed, so it also picks up any GPA difference between the groups. The slide's 3.12 is "holding GPA constant".
:::
::::

::: exam {#ols-exam}
Past exam Q1d (2 points) asks what a continuous coefficient means: one-unit change, others held constant. Expect to read a coefficient, a dummy or a constant from a table and to compare a z-statistic with 1.96. Formulas are provided; a calculator was allowed last year.
:::

::: summary {#ols-sum}
OLS fits a line through conditional means by minimising squared residuals. A slope is the change in the outcome per unit of the variable, holding the other included variables constant; a dummy is a difference from the reference group, and the constant belongs to that group at zeros. Test a coefficient with $z=\hat\beta/SE$ against 1.96, and judge size as well as significance.
:::
