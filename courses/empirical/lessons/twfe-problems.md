---
concept: emf:twfe-problems
title: "Two-way fixed effects and its problem with already-treated controls"
est_minutes: 12
---
:::: pretest {#twfe-pre}
In a staggered design, a regression with a unit effect and a year effect compares every unit with every other unit in each year. What could go wrong if some of those "other units" are already treated?

::: answer
Their outcome change already contains their own treatment effect, so using them as a control subtracts part of the effect we want. The lesson shows when this matters.
:::
::::

::: intuition {#twfe-int src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:26,27; readings/W5 Cunningham - The Remix, Ch9 Difference-in-Differences Fundamentals.pdf:14,15,16,17,18,19,20,21,22,23,24,25,26,27"}
[[twfe|Two-way fixed effects]] (TWFE) means a regression with a unit [[fixed-effects|fixed effect]] and a year fixed effect. The unit effect $\alpha_s$ absorbs everything constant about a state, such as its permanent level. The year effect $\lambda_t$ absorbs everything that hits all states in a year. What is left is variation of a state relative to its own average and to the year's average. For a staggered design the slides write the [[event-time-dummies|event-time]] version (p26): $TakeoverRate_{st} = \alpha_s + \lambda_t + \sum_{k \neq -1} \beta_k 1\{EventTime_{st} = k\} + \varepsilon_{st}$. Never-treated states have all dummies equal to 0. Most published staggered DiDs use it (p26).

The catch is in the year effect: it compares all states in the same year, including states treated earlier. Goodman-Bacon (2021) shows that TWFE is a weighted average of many 2x2 comparisons, and some of these use already-treated units as controls for later-treated ones (p27). Cunningham's chapter has a section on avoiding already-treated controls (Remix, section level). An already-treated unit's change over time contains its own treatment effect. If that effect is constant, it adds the same amount before and after and nothing breaks; the slides say TWFE then works and gives nearly the same result as stacking (p27). If the effect differs across cohorts or changes over time, for example it builds up after adoption, the control's change is not trend alone, and the comparison is biased.

**Example 1 (numeric, fictional).** Common trend zero, baseline outcome 10 for everyone. Unit E adopts in period 2 and its effect grows by 1 each period: +1 in period 2, +2 in period 3, +3 in period 4. Unit L adopts in period 4 and its true effect at adoption is +1. Look at L's change from period 3 to 4. L goes from 10 to 11, a change of +1. Using E as control: E goes from 12 to 13, also +1. The DiD is 1 - 1 = 0, but the true effect is 1: a downward bias of 1. With a never-treated unit N, which stays at 10, the change is 0 and the DiD is 1 - 0 = 1, the correct answer. This is the "forbidden comparison": E's own growing effect is mistaken for a time trend.

**Example 2 (real world, slides' made-up setting).** 15 states adopt an anti poison pill law in 2000-2014 (p13). A state that adopted in 2001 is a bad control for one adopting in 2010 if the law's effect keeps growing for years (p27).

The remedies are estimators built from clean comparisons (p27): **stacked DiD** (Cengiz et al. 2019) compares each cohort only with clean controls; **Sun and Abraham (2021)** interact relative time with cohort; **Callaway and Sant'Anna (2021)** estimate each cohort's effect separately and average them.
:::

:::: worked {#twfe-work src="exams/exam_final.pdf:7"}
**Worked example (past exam, Q5.1 and Q5.3; model answers, the exam has no official answers).** Units A, B, C over periods 1-6; A adopts in 2, B in 3, C in 5, with a delayed, growing effect.

**Q5.1 (4 points): standard TWFE regression.**

1. $Y_{it} = \alpha_i + \lambda_t + \sum_{k \neq -1} \beta_k\, 1\{t - E_i = k\} + \varepsilon_{it}$, where $E_i$ is the adoption period of unit $i$ (A: 2, B: 3, C: 5).
2. $\alpha_i$ is the unit fixed effect, $\lambda_t$ the period fixed effect, $\beta_k$ the effect $k$ periods after adoption relative to $k = -1$, and $\varepsilon_{it}$ the error term (p26). A one-coefficient version uses $\delta\, D_{it}$ with $D_{it} = 1$ from adoption on.

**Q5.3 (3 points): unbiased comparison groups for C in period 5.**

3. In period 5, C has just adopted. A has been treated since period 2 and B since period 3. With a delayed, growing effect, both already carry treatment effects that differ from C's, so neither is a clean control. The result is the same bias as in example 1.
4. Only before period 2 is everyone untreated. So **no unit is an unbiased comparison group for C in period 5** without extra assumptions such as constant effects.
5. **Note on the exam text:** the question mentions "period-3 outcomes" but then asks about period 5. In period 3, B has just adopted and C is not yet treated, so C would be a clean control for B. This answer addresses the period-5 question.

::: why Why do constant effects rescue TWFE?
An already-treated control adds the same constant to its before and after outcomes, which differences away, so only the new effect remains.
:::
::::

::: breaks {#twfe-breaks src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:26,27"}
- **Dynamic or cohort-varying effects.** Already-treated controls bias the TWFE estimate; in example 1 it is pulled towards zero.
- **Parallel trends.** TWFE still needs it, and the cleaner estimators need it too, only per cohort.
- **No clean controls at all.** Even stacked DiD cannot help for the last adopter when nobody is untreated (Q5.3).
:::

::: connections {#twfe-conn src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:26,27; readings/W5 Cunningham - The Remix, Ch9 Difference-in-Differences Fundamentals.pdf:14,27"}
The previous lesson (staggered-did-event-time) builds the clean-control alternative; Assignment 3 asks you to justify the control group and the fixed effects in your equation. Common mistakes: saying TWFE "is always biased" (it is fine with constant effects), forgetting the reference period $k=-1$, and treating already-treated units as if they were never-treated controls.
:::

:::: check {#twfe-chk}
1. What does the year fixed effect $\lambda_t$ absorb?

::: answer
Anything that moves all units in the same way in year $t$, such as common shocks.
:::

2. Perturbation: in example 1, what is the DiD for L if E's effect had been constant at +1 in every treated period?

::: answer
E would go from 11 to 11, a change of 0. L's change is +1, so DiD = 1 - 0 = 1, the true effect: constant effects do not hurt.
:::
::::

::: exam {#twfe-exam}
Last year's Q5.1 (4 points) asks for a TWFE regression with Greek letters defined, Q5.3 (3 points) for unbiased comparison groups. Assignment 3 is a DiD and the exam is linked to the assignments (emf-s02).
:::

::: summary {#twfe-sum}
TWFE has unit and year fixed effects and uses all units in the same year as controls, including already-treated ones. With dynamic or cohort-varying effects, those controls contain their own treatment effect, which biases the estimate; with constant effects it does not. Clean-control estimators (stacked, Sun and Abraham, Callaway and Sant'Anna) avoid the problem.
:::
