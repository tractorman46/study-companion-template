---
concept: emf:staggered-did-event-time
title: "Staggered DiD: event time, never-treated controls and stacked DiD"
est_minutes: 12
---
:::: pretest {#sdid-pre}
Ten states pass the same law in ten different years, and some states never pass it. What would you compare to measure the law's effect in each state, and in which calendar year?

::: answer
Compare each treated state with states not yet affected, measured in the same calendar years, and line the treated states up by years since their own law. The lesson shows how event time and stacking do this.
:::
::::

::: intuition {#sdid-int src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:12,13,14,15,17; readings/W5 Huntington-Klein - The Effect, Ch18 Difference-in-Differences.pdf:23,24,25,26,31,32,33,34"}
In a classic 2x2 design one group is treated at one date. In a [[staggered-did|staggered DiD]] many units are treated at different dates, which is the most common setting, and it is also more convincing because a single simultaneous shock is less likely to drive the results (slides p12). The question is how to line the units up. The answer is [[event-time|event time]]: $k = \text{year} - \text{year of the law}$, so $k = 0$ is the adoption year, $k = -1$ the last year before it, and $k = 1$ the year after. 

**Example 1 (numeric, from the slides, made-up states).** State A passes its law in 2003, state B in 2008. In 2009, A has $k = 6$ and B has $k = 1$: the same calendar year is a different event time for each state (p14). Never-treated state C has no event time of its own. It borrows the event time of whichever treated state it is compared to: in 2005, C is $k = 2$ as a control for A and $k = -3$ as a control for B (p15). At each $k$, the [[control-group|control group]] is the never-treated states in the same calendar years, so the effect is the gap between the treated state and its [[counterfactual|counterfactual]], which is its level at $k = -1$ plus the change of the controls ([[parallel-trends|parallel trends]], p16).

**Example 2 (real world).** The EU Market Abuse Directive (2003) was implemented by member states at different dates, so different countries are "treated" in different years (p13). Event time lines the countries up by years since their own implementation.

The practical device is [[stacked-did|stacked DiD]] (p17, Cengiz et al. 2019). Take the slides' setting: 15 states adopt in 2000-2014 and 35 never do. For each adoption year (a cohort) build a separate dataset with that cohort's treated states and all never-treated states, for 5 years either side of adoption. Then stack the 15 datasets. A never-treated state appears once per cohort, so it is reused as a control 15 times. Every treated state is then compared only with untreated units; a state treated earlier is not a clean control (next lesson).
:::

::: visual {#sdid-vis src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:14,15"}
Event time $k$ by calendar year (A: law in 2003, B: law in 2008, C never treated; C takes the event time of the treated state it is compared with).

| Year | A | B | C as control for A | C as control for B |
|---|---|---|---|---|
| 2002 | -1 | -6 | -1 | -6 |
| 2003 | 0 | -5 | 0 | -5 |
| 2005 | 2 | -3 | 2 | -3 |
| 2008 | 5 | 0 | 5 | 0 |
| 2009 | 6 | 1 | 6 | 1 |
:::

:::: formal {#sdid-formal src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:17,18"}
1. [definition] A cohort $c$ is the set of states adopting in year $E_c$. Its dataset has those states and all never-treated states, for $E_c - 5$ to $E_c + 5$ (p17).
2. [identity] The stacked regression is $TakeoverRate_{sct} = \alpha_{sc} + \lambda_{tc} + \sum_{k \neq -1} \beta_k\, Treat_{sc} \times 1\{t - E_c = k\} + \varepsilon_{sct}$ (p18).
4. [economics] $\alpha_{sc}$ (state-by-cohort) and $\lambda_{tc}$ (year-by-cohort) are fixed effects: each cohort is compared only with its own controls in the same years.
5. [economics] $\beta_k$ is the treated-minus-control gap at event time $k$, relative to $k = -1$, which is the omitted reference. The $\beta_k$ for $k < 0$ check pre-trends, those for $k \geq 0$ trace the dynamic effect.
6. [assumption] Standard errors are clustered at the treatment level (state) (p18).
::::

:::: worked {#sdid-work src="exams/exam_final.pdf:7; slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:17,18,27"}
**Worked example (past exam, Q5.2, 3 points; model answer, the exam has no official answers).** Units A, B, C over periods 1-6; A adopts in period 2, B in 3, C in 5. The effect is thought to be delayed and growing. "How to estimate the dynamic effect at t = 1 (relative time); who is treatment and who is control?"

1. Relative time 1 is period 3 for A, period 4 for B, period 6 for C. The reference is relative time -1: period 1 for A, 2 for B, 4 for C.
2. Cohort A: treated A, change from period 1 to 3. B adopts in period 3, so B is already treated in period 3 and is not a clean control. C is untreated until period 5, so **C is the clean control**.
3. Cohort B: change from period 2 to 4. A has been treated since 2, so A is contaminated. **C is again the clean control** (untreated through period 4).
4. Cohort C: change from period 4 to 6. A and B are both treated, and nobody is untreated, so **there is no clean control**; C cannot contribute.
5. **Conclusion:** estimate $\beta_1$ in a stacked regression using cohorts A and B, treated = A (resp. B), control = C. The effect at $k = 1$ is the average of the two cohort gaps; cohort C is dropped (p17-18, p27).

::: why Why not use B as a control for A in period 3?
B adopts in period 3, so its outcome already contains its own treatment effect, and differencing against it would subtract part of the effect we want.
:::
::::

::: breaks {#sdid-breaks src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:11,16,22,27,30"}
- **Parallel trends fails (per cohort).** If treated and control states were already diverging, the $\beta_k$ for $k<0$ are non-zero and the later gaps mix trend and effect. Pre-trends can be checked, post-trends not (p11, p16).
- **Anticipation.** If units react before the law, the pre-period is contaminated and the effect at $k = 0$ is understated; use the announcement date as event date (p22).
- **No clean controls.** With no never-treated unit, late cohorts have no clean control (as cohort C above), so they must be dropped or the design changed (p30).
:::

::: connections {#sdid-conn src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:3,26,34,35; readings/W5 Huntington-Klein - The Effect, Ch18 Difference-in-Differences.pdf:31,32,33,34"}
The event-time dummies here are the DiD version of the event-study regression from lecture 3: there the reference was the last pre-event period and the comparison was before versus after; here a control group is added. Next, two-way fixed effects (twfe-problems) shows why the simpler regression can go wrong; the paper of Chang, Ljungqvist and Tseng applies stacking. Assignment 3 is your own DiD with real data, and the exam is linked to the assignments. Common mistakes: reading $k$ as a calendar year, forgetting the reference $k=-1$, and treating a state treated earlier as a control.
:::

:::: check {#sdid-chk}
1. State A passes its law in 2003. What is its event time in 2006, and which year is $k = -1$?

::: answer
$k = 2006 - 2003 = 3$; $k = -1$ is 2002, the last year before the law.
:::

2. Perturbation: why does a never-treated state appear several times in a stacked dataset, and what would go wrong if it appeared only once?

::: answer
Each cohort needs its own set of clean controls in the same calendar years, so the never-treated states are copied into every cohort's dataset (15 times for 15 cohorts). Used once, it would be in the wrong calendar years for most cohorts.
:::
::::

::: exam {#sdid-exam}
Signal emf-s02: the exam is linked to the assignments, and Assignment 3 is a DiD. Last year's Q5 (10 points) is a staggered design with units A, B, C; Q5.2 asks who is treatment and control at relative time 1. Expect to state clean-control logic explicitly.
:::

::: summary {#sdid-sum}
In staggered DiD, units are aligned by event time, $k = t - E$ with $E$ the adoption year, and effects are read as gaps relative to $k = -1$. Stacked DiD builds one dataset per adoption cohort, with that cohort's treated units and clean controls (never-treated or not-yet-treated), and compares each cohort only with its own controls. Late-adopting cohorts may have no clean control.
:::
