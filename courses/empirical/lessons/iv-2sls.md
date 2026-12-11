---
concept: emf:iv-2sls
title: "Estimating IV: the Wald ratio and two-stage least squares"
est_minutes: 12
revised: 2026-12-06
revision_note: "Now based on the lecture 4 slides: slide notation (D, Z, π, ρ, β), the draft-lottery numbers, the simulation picture, and exam Q4.6 (interpreting the second stage) as the worked example."
---
:::: pretest {#ivs-pre}
A lottery Z raises years of schooling D by 0.5 years on average and raises wages Y by 2 on average. If the lottery affects wages only through schooling, what is the effect of one extra year of schooling?

::: answer
4: the lottery's effect on wages (2) divided by its effect on schooling (0.5). The lesson explains why this ratio is the IV estimate.
:::
::::

::: intuition {#ivs-int src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:11,13,14,25; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:15,16,19,20,21; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:10,11,15,21"}
Notation follows the slides: Y is the outcome, D the treatment, Z the instrument, X the covariates. (The Effect writes the treatment as X and the controls as W, so translate when you read it.) The IV estimate is built from two effects of the instrument. The [[first-stage|first stage]] slope π is the effect of Z on D. The [[reduced-form|reduced form]] slope ρ is the effect of Z on Y; when Z is random it is also the intent-to-treat effect, the effect of being offered or drawn, whether or not the person took the treatment. Under the exclusion assumption, Z changes Y only by changing D, so ρ equals the true effect β times π. Solving gives the [[wald-estimator|Wald estimator]]: β = ρ / π, or in covariances $\hat\beta = \mathrm{Cov}(Y_i,Z_i)/\mathrm{Cov}(D_i,Z_i)$ (slides p13, p25). You scale up the effect of Z on Y by how little Z moves D.

The slides' simulation (p14) shows this as a picture. Split the sample into Z = 0 and Z = 1, and plot each group's mean of D against its mean of Y. The slope of the line joining the two points is the IV estimate: the gap in Y divided by the gap in D. With a strong instrument the two points are far apart, and the line is well pinned down.

**Example 1 (numeric; the slides' made-up numbers).** In the draft-lottery setting, suppose π = 0.16: being drawn raises the chance of serving by 16 percentage points. Suppose ρ = −480: drawn men earn USD 480 less per year on average. Then β = −480 / 0.16 = −USD 3,000 per veteran. Check: 16% of drawn men serve, and 0.16 × (−3,000) = −480, which is the reduced form.

The [[two-stage-least-squares|two-stage least squares]] (2SLS) route gives the same number in a different order. Stage 1: regress D on Z and keep the fitted values $\hat D$, the part of D that Z explains. Stage 2: regress Y on $\hat D$. Because $\hat D$ contains only Z-driven variation, the slope uses only the as-good-as-random part of D (slide p11). With one instrument and no covariates the two routes are numerically identical: "Wald is 2SLS" (Remix p.15, 21).

**Example 2 (real world).** Cai et al. (Effect p.19-21, Table 19.1) use the default "buy" session as the instrument for friends' insurance purchases. The first stage is 0.118: the default raised friends' buying by 11.8 percentage points. The second stage is 0.791: a one-unit rise in friends' buying raises your own chance of buying by 0.791.
:::

:::: formal {#ivs-formal src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:11,13,25" examined=no}
1. [definition] Stage 1: $D_i = \pi_0 + \pi Z_i + X_i'\gamma + v_i$, with $\pi \neq 0$ (relevance). The fitted values are $\hat D_i$.
2. [definition] Stage 2, with the same covariates and fixed effects $X_i$: $Y_i = \beta_0 + \beta \hat D_i + X_i'\delta + u_i$. The slope β is the IV estimate.
3. [definition] Reduced form: $Y_i = \rho_0 + \rho Z_i + e_i$. The slope ρ is the effect of Z on Y.
4. [assumption] Z is random and affects Y only through D. Then $\rho = \beta\pi$.
5. [identity] Divide: $\beta = \rho/\pi$. Without covariates, $\hat\beta = \mathrm{Cov}(Y_i,Z_i)/\mathrm{Cov}(D_i,Z_i)$, which is undefined if the covariance in the denominator is 0.
6. [economics] Covariates and fixed effects go in both stages. Run both stages in one command (Stata ivreghdfe, Python linearmodels, R fixest): a second stage run by hand gives wrong standard errors (slide p11).
::::

:::: worked {#ivs-work src="exams/exam_final.pdf:5,6; slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:11"}
**Worked example (past exam Q4.6, 4 points).** Setup: a board quota requires at least 40% women on boards. D is the female share on the board, instrumented by Treated × Post. The outcome is acquisitions per firm-year, with firm and year fixed effects. Table 1 gives a second-stage coefficient of −0.20 (SE 0.01). "Interpret the causal effect of the second stage in economic terms."

1. Argument: the second stage regresses acquisitions on the part of the female share that the quota moved, so β is the causal effect of the female share on acquisitions, for firms the quota moved.
2. Units: the share runs from 0 to 1, not 0 to 100. So moving from no women to all women lowers acquisitions by 0.20 per firm-year. Scaled to a 10 percentage point rise: −0.20 × 0.10 = −0.02 acquisitions per firm-year. At the first-stage shift of 0.32: −0.20 × 0.32 = −0.064 (computed, not in the exam).
3. Scope: only firms whose female share changed because of the quota identify this, a local average treatment effect for complier firms (next lessons), not for every firm.
4. **Conclusion:** a 10 percentage point higher female board share causes about 0.02 fewer acquisitions per firm-year, for complier firms.

::: why Why does reading the coefficient as "per percent" go wrong?
The share is measured from 0 to 1, so one unit is 100 percentage points; reading −0.20 as the effect of one percentage point overstates it 100-fold.
:::
::::

::: breaks {#ivs-breaks src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:13,17; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:7,16; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:11,13"}
- **Relevance fails.** If Z does not move D, the first stage is 0 and the ratio divides by zero; if it is merely small, the estimate swings widely (slide p13, p15).
- **Exclusion fails.** The reduced form then holds Z's direct effect too, and the ratio credits all of it to D. This is untestable (slide p17).
:::

::: connections {#ivs-conn src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:11,25,39; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:16,18"}
Weak first stages and the F statistic come in iv-weak-instruments; iv-late-compliers explains whose effect β measures; iv-designs covers judge leniency and shift-share. Assignment 2 asks you to report both the first and second stage. Common mistakes: confusing first stage with reduced form, swapping numerator and denominator, leaving covariates out of one stage, and misreading units.
:::

:::: check {#ivs-chk}
1. Z raises D by 0.25 and Y by 1. What is the IV estimate?

::: answer
1 / 0.25 = 4: reduced form divided by first stage.
:::

2. In the same setting, what happens if Z raised D by 0 instead? Why?

::: answer
The ratio divides by zero and is undefined: with no first stage there is no D variation from Z to scale (slide p13).
:::
::::

::: exam {#ivs-exam}
Past exam Q4.6 (4 points): interpret the second-stage coefficient in economic terms, with correct units and scope. Assignment 2 (slides p39) asks you to report the first and second stage and interpret them; the exam is linked closely to the assignments (signal emf-s02).
:::

::: summary {#ivs-sum}
The IV estimate is the reduced form ρ divided by the first stage π, which is the Wald ratio. Two-stage least squares regresses D on Z, then Y on the fitted values, with the same covariates in both stages, and with one instrument and no covariates gives the same number. Interpret β in the units of D and for the firms or people the instrument moves. The ratio is meaningful only if Z moves D and reaches Y only through D.
:::
