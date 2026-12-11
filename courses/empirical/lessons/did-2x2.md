---
concept: emf:did-2x2
title: "The classic 2x2 difference-in-differences: table, graph and regression"
est_minutes: 12
---
:::: pretest {#d22-pre}
Delaware passes a law and its takeover rate rises from 6% to 9%. Can we say the law raised takeovers by 3 percentage points?

::: answer
Not safely: takeover rates may have risen anyway, for reasons that hit every state. Looking at a similar state that did not pass the law shows how much of the rise is "anyway". That is the idea of this lesson.
:::
::::

::: intuition {#d22-int src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:4,5,6,7,8; readings/W5 Cunningham - The Remix, Ch9 Difference-in-Differences Fundamentals.pdf:5,6,7,8,9,10,11,12,13"}
[[difference-in-differences|Difference-in-differences]] (DiD) is currently the most frequently used design for evaluating policies and regulation (slides p4). Its logic is that a simple before-after comparison mixes the effect of the policy with everything else that changed over time, so we need the [[counterfactual|counterfactual]]: what the treated unit would have done without the policy. DiD builds this counterfactual from a [[control-group|control group]]: it takes the control group's change over time as the change the treated group would have had (Remix, four averages and three subtractions).

**Example 1 (numeric; the slides' running example is made up).** Delaware (DE) passes an anti poison pill law from 2015. A poison pill is a board plan that dilutes a hostile bidder's stake, which deters hostile takeovers. The outcome is the takeover rate, the percentage of a state's firms acquired in a year. We compare DE with New Jersey (NJ), which passes no law, in 2014 (pre) and 2015 (post) (slides p5-6). The four averages (p7): DE goes from 6% to 9%, NJ from 2% to 3%.

Three subtractions follow. First, the change in the treated group: 9 - 6 = +3 pp. Second, the change in the control group: 3 - 2 = +1 pp. This +1 pp is our counterfactual for DE: whatever pushed NJ up by 1 pp would also have pushed DE up by 1 pp. Third, the difference of the two changes: 3 - 1 = **+2 pp**. This is the estimated [[causal-effect|causal effect]] of the law. Starting levels differ (6% against 2%), but each state is compared with itself, so fixed level differences cancel (p8).

**Example 2 (real world).** The same arithmetic applies to any regulation that hits some firms but not others. Last year's exam (Q4.4) asks which design you could use to study a board quota that applies to firms below 40% women; comparing those firms with firms already above 40%, before versus after the quota, is a 2x2 DiD (see the exam block).

The key assumption: without the law DE would have risen 1 pp like NJ (parallel trends, next lesson).
:::

::: visual {#d22-vis src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:6,7,8"}
The table is the whole design:

| | 2014 (pre) | 2015 (post) | Change |
|---|---|---|---|
| Delaware (treated) | 6% | 9% | +3 pp |
| New Jersey (control) | 2% | 3% | +1 pp |
| **DiD** | | | **+2 pp** |

On the graph (p8), the dashed DE counterfactual starts at 6% and rises parallel to NJ to 7%; the actual DE line ends at 9%. The 2 pp gap is the causal effect.
:::

:::: formal {#d22-formal src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:9,10; readings/W5 Cunningham - The Remix, Ch9 Difference-in-Differences Fundamentals.pdf:9,10,11,12,13"}
The same number comes from a regression on the four cells of the table (slides p9). The notation is $TakeoverRate_{st}$ for state $s$ in year $t$.

1. [definition] $TakeoverRate_{st} = \beta_0 + \beta_1 Post_t + \beta_2 Treat_s + \delta\, Post_t \times Treat_s + \varepsilon_{st}$, with $Post_t = 1$ in 2015 and $Treat_s = 1$ for Delaware. This is an [[ols-regression|OLS regression]] and each [[regression-coefficient|coefficient]] reads as a difference of cell means.
2. [identity] Control, pre ($Post=0$, $Treat=0$): the mean is $\beta_0$, the baseline. In the example, 2%.
3. [identity] Control, post: $\beta_0 + \beta_1$. So $\beta_1$ is the time trend of the control group: 3 - 2 = 1 pp.
4. [identity] Treated, pre: $\beta_0 + \beta_2$. So $\beta_2$ is the baseline difference between the groups: 6 - 2 = 4 pp.
5. [identity] Treated, post: $\beta_0 + \beta_1 + \beta_2 + \delta$. The change for the treated group is $\beta_1 + \delta$, so $\delta$ is the extra change beyond the control trend: $\delta = 3 - 1 = 2$ pp. Check: 2 + 1 + 4 + 2 = 9%.
6. [assumption] $\delta$ is the causal effect only if parallel trends holds. It removes level differences and common changes (p9), not trend differences.
7. [definition] With several periods (2012-2017), the same gap is read after the treatment year; 2014 and 2015 are the 2x2 (p10).
::::

:::: worked {#d22-work source=general}
**Worked example (fictional numbers, not from a past exam).** A fictional country A introduces a lending-disclosure rule in 2020. Average bank lending growth (%) for banks in A (treated) goes from 10 to 16. In country B (control, no rule) it goes from 12 to 15. Estimate the rule's effect and compare with two naive estimates.

1. Argument: the rule is only one thing that changed between 2019 and 2020. A is also hit by whatever hit B, so the control's change (+3) is our counterfactual for A's change.
2. Naive before-after for A: 16 - 10 = +6. Naive treated-control in 2020: 16 - 15 = +1. DiD: (16 - 10) - (15 - 12) = 6 - 3 = **+3**.
3. **Conclusion:** the before-after number (+6) wrongly credits A's rule with the common +3 trend; the post-period comparison (+1) wrongly ignores that A started 2 points below B (10 against 12). DiD removes both problems, so it is preferred, provided A would have risen like B.

::: why Why do both naive numbers fail in different ways?
Before-after contains the common time trend; treated-control contains the pre-existing level gap (here A was 2 points lower). DiD subtracts both.
:::
::::

::: breaks {#d22-breaks src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:5,8,9,11"}
- **Parallel trends fails.** If DE would have risen by more than NJ anyway, the extra rise is wrongly credited to the law: the estimate is biased by the [[omitted-variable-bias|omitted trend]], and the design cannot test this after treatment (p11).
- **Control group is very different.** Delaware is very different from other states (p5). Level differences are harmless, but different trends are not.
- **Only one pre period.** With a single pre period you cannot look at pre-trends at all (p11).
:::

::: connections {#d22-conn src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:3,10,11"}
The next lesson (did-parallel-trends) tests the assumption with pre-trends and adds anticipation, spillovers and controls. Assignment 3 is your own DiD. Common mistakes: forgetting to say which group is the control, mixing up $\beta_2$ (group gap) with $\delta$ (effect), and reporting the post-period gap as the effect.
:::

:::: check {#d22-chk}
1. In the poison pill regression, which coefficient is the causal effect and what number does it take?

::: answer
$\delta$ on $Post \times Treat$: +2 pp, since (9 - 6) - (3 - 2).
:::

2. What if NJ's rate had fallen from 2% to 1% instead (DE still 6% to 9%)? What is the DiD, and why does it change?

::: answer
(9 - 6) - (1 - 2) = 3 - (-1) = +4 pp. The control's fall means DE's counterfactual would have been 5%, so more of DE's rise is credited to the law.
:::
::::

::: exam {#d22-exam}
Signal emf-s02: the exam is linked closely to the assignments, and Assignment 3 is a DiD (lecture 5 p34-35). Last year's exam Q4.4 (7 pts) asks for an alternative design to a board quota, and DiD is the canonical one. Expect to compute a DiD from a 2x2 table and name the regression coefficient.
:::

::: summary {#d22-sum}
DiD compares the change over time of a treated group with the change of a control group. In the poison pill example, (9 - 6) - (3 - 2) = +2 pp. The interaction coefficient $\delta$ in the regression equals this number. It is causal only if the groups would have changed in parallel.
:::
