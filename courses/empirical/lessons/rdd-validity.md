---
concept: emf:rdd-validity
title: "Is the RDD valid? No manipulation (density test) and continuity of covariates"
est_minutes: 12
---
:::: pretest {#rdv-pre}
A scholarship goes to students scoring 70 or more, and students know the rule and can ask for a re-mark. What would you expect the histogram of scores to look like near 70?

::: answer
Extra mass just above 70, because students near the line push themselves over. Then those above 70 differ from those below, and the lesson shows how to detect this.
:::
::::

::: intuition {#rdv-int src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:15,16,17,18,19,20,21,23,24,25"}
An RDD rests on two assumptions. A1: the running variable is not manipulated, so treatment is as good as random around the cutoff. A2: students just above and just below are the same on average in all characteristics affecting the outcome, so potential outcomes are continuous at the cutoff (p15-16). Each can be probed.

**A1: no manipulation.** The threat is sorting: if units end just above the threshold on purpose, ability differs across sides (p17). This is not fully testable, so start with institutional details: can units control their score precisely? In the exam example the threshold is set each year, after grading, so that about 15% fail; it was 15 points in some years and 20 in others, depending on exam difficulty and cohort, and neither students nor graders know it in advance (p18). Precise manipulation is unlikely. Then run a [[manipulation-test|manipulation (density) test]]: is there excess mass just above the threshold? The histogram of students by point distance rises smoothly through 0, about 70 just below and 80 just above, with no visible bunching, and the Cattaneo, Jansson and Ma (2020) test gives p = 0.39 (p19-20). The historical version is McCrary (2008). A large p-value means no evidence of manipulation, not proof.

**Example (real world).** Until 1990, French firms with more than 100 employees had to share profits with employees, and firms bunch just below 100 employees (p21). That is manipulation: firms that stay at 99 are a selected group.

**A2: continuity of covariates.** Unobservables cannot be tested, so test observables; similarity on observables is taken as support for similarity on unobservables (p23). Plot each [[covariate-continuity|covariate]], such as age or high school GPA, against the running variable and look for a jump at the cutoff (p24-25). A jump would mean treated and [[control-group|control]] units differ before treatment.

**Numeric (fictional).** A fictional histogram has 40 firms in the bin just above the cutoff and 41 in the bin just below: no bunching. If the bin just below held 90, that would signal manipulation.
:::

::: visual {#rdv-vis src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:19,20,21,23"}
| Check | Variable on the y-axis | Valid picture | Failing picture |
|---|---|---|---|
| Density | number of units per bin | smooth through the cutoff (exam example: p = 0.39) | spike on one side (French firms below 100) |
| Covariate | age, GPA, etc. | no jump at the cutoff | step at the cutoff |
:::

:::: worked {#rdv-work src="exams/exam_final.pdf:4"}
**Worked example (past exam Q3.4, 10 points; model answer, the exam has no official answers).** "Describe two checks of the validity of the design, with synthetic pictures of failure and the economic reasoning for the bias."

1. **Density check.** Axes: x = total assets (USD m), y = number of firms per bin. Failing picture: a spike in the bins just below 3 and a dip just above it. Economics: firms want the subsidy, so they shrink or hide assets to get under USD 3m. The treated firms just left of the cutoff are then selected, for example more strategic or only temporarily small. The bias direction depends: if such firms are more aggressive and would grow faster anyway, the effect is overstated; if they hold back assets because growth is constrained, it may be understated.
2. **Covariate check.** Axes: x = total assets, y = a pre-treatment variable such as firm age or past growth. Failing picture: a step at 3, for example younger firms on the left, with the fitted lines not meeting. Economics: if young firms grow faster anyway, the growth gap at 3 mixes the subsidy with the age effect, so the estimated jump (about 2 points) is biased upwards. In the passing picture the covariate line runs smoothly through 3.
3. **Conclusion:** if either picture fails, the units at the cutoff are not comparable and the jump cannot be read as the subsidy effect.

::: why Why check covariates measured before treatment?
Treatment cannot change them, so any jump at the cutoff is a difference between groups, not an effect.
:::
::::

::: breaks {#rdv-breaks src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:15,16,17,21,23"}
- **A1 fails (manipulation).** Units sort across the cutoff, the two sides differ and the jump is biased (p17).
- **A2 fails (covariate jump).** Treated and untreated differ before treatment, so potential outcomes jump at the cutoff (p16).
- **Passing tests.** A smooth density and smooth covariates support but do not prove validity, since unobservables are untestable (p23).
:::

::: connections {#rdv-conn src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:15,19,21,23,25"}
The estimation lesson takes the validated design and measures the jump. The same logic of testing observables to support unobservables appears for experiments (balance checks). Common mistakes: reading p = 0.39 as proof of validity, naming a test without a failing picture, and forgetting the economic story of who sorts and why. Note that the covariate figure for GPA (p25) is shown without a stated verdict, so judge from the plot.
:::

:::: check {#rdv-chk}
1. Name the two RDD assumptions and one check for each.

::: answer
A1 no manipulation: density test. A2 continuity of covariates: plot covariates against the running variable (p15-16, 19, 23).
:::

2. Perturbation: the exam threshold were published in advance and students could retake a mark. How would the density test change, and why?

::: answer
Students just below could push to the required points, giving bunching just above the cutoff; the density test would flag it, because sorting breaks as-good-as-random assignment (p17-18).
:::
::::

::: exam {#rdv-exam}
Signal emf-s02: last year's exam gave RDD 21 of 103 points. Q3.4 (10 of 21 points) asks for two validity checks with pictures of failure and the bias reasoning (exam p4).
:::

::: summary {#rdv-sum}
An RDD needs no manipulation of the running variable and continuous covariates at the cutoff. Check the first with institutional details and a density test, the second by plotting covariates. Bunching or a covariate jump means the groups differ and the estimate is biased.
:::
