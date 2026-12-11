---
concept: emf:random-assignment
title: "Random assignment and exogenous variation: why a coin flip identifies a causal effect"
est_minutes: 12
---
:::: pretest {#ra-pre}
Would you rather compare people who chose to take a finance course with people who did not, or compare people assigned to the course by a coin flip with people the coin kept out? Why?

::: answer
The coin flip. Choosing is tied to wealth, motivation and other traits, but a coin is not. The lesson shows why that makes the comparison fair.
:::
::::

::: intuition {#ra-int src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:26,27,28,29"}
The solution on p.26 of the deck is to allocate financial education at random: flip a coin for each person, heads gets the education. The coin does not depend on wealth, education or family background, so the two groups are the same on average in everything except the treatment. That is why it works. Because the groups are alike, the [[control-group|control group]] shows what would have happened to the treated group without education, which is the [[counterfactual|counterfactual]] from the last lesson. "On average" matters: any single person in the control group differs from any single person in the treated group, but with enough people the differences cancel out, as the [[expected-value|expected value]] of a group's characteristics is the same under each coin result.

The coin also removes reverse causality: the coin decides who is treated, so stock ownership cannot cause education. And with no hidden factor linked to the coin, there is no [[omitted-variable-bias|omitted variable bias]]. The effect is then simply the share owning stocks among the treated minus the share among the control group (p.26).

**Example 1 (numeric, fictional).** Take 1,000 people, and flip a coin for each: 500 treated, 500 control. Among the treated, 210 own stocks (42%); among the control, 160 do (32%). The causal effect is 42% - 32% = 10 percentage points. Why trust this? Suppose 500 of the 1,000 are rich. On average the coin puts about 250 rich people in each group, so wealth is equally present in both and cannot explain the 10-point gap. Compare this with the earlier fictional 24-point gap from wealth: when people chose, the gap was driven by who chose; when the coin chose, it cannot be.

**Example 2 (what the idea is).** The ingredient is [[exogenous-variation|exogenous variation]]: variation in treatment that comes from outside the people's own choices and traits, such as a coin. The deck (p.27-29) says we always need it to answer causal questions. A coin is the cleanest source; later lectures look for it in natural events when we cannot flip coins.

The limits are part of the idea (p.27-29). We can answer only on average or for some groups: we can never quantify the causal effect of financial education for you personally, because you can only be in one group. And for many questions no such variation exists, so we will never have a causal answer.
:::

:::: worked {#ra-work source=general}
**Worked example (fictional scenario, not from a past exam).** A fictional bank flips a coin for each of 2,000 customers: heads get a free budgeting app. After a year, 600 of 1,000 app customers hold a savings account of at least EUR 1,000, against 500 of 1,000 others. Estimate the effect and say why it is causal.

1. The coin does not depend on income or past saving habits, so the two groups are alike on average, and the non-app group stands in for what app customers would have done without the app. Nothing can make saving cause app access either.
2. Share with a EUR 1,000 account: treated 600 / 1,000 = 60%; control 500 / 1,000 = 50%.
3. **Conclusion:** the effect is 60% - 50% = 10 percentage points on average, not for any single customer.

::: why Why would the answer be unreliable if customers could swap groups?
Swapping would bring in their own traits, such as keenness to save, so the coin no longer alone determines treatment.
:::
::::

::: connections {#ra-conn src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:26,27,28,29"}
A properly designed randomised experiment (placebo, blinding, the vaccine trial) is covered in the next lesson, and the same logic powers company A/B tests. When we cannot randomise, lectures 3-6 (event studies, instrumental variables, difference-in-differences, regression discontinuity) are ways to find exogenous variation in existing data. Lecture 2 covers the statistics for judging whether a gap could be luck. Common mistakes: believing randomisation makes every person alike (it works on average only), and reading the average effect as the effect for an individual.
:::

:::: check {#ra-chk}
1. Why does a coin flip rule out reverse causality?

::: answer
The coin, not the outcome, decides who is treated, so stock ownership cannot influence who gets the education (p.26).
:::

2. What happens to the 10-point estimate in the fictional example if only 20 people were randomised instead of 1,000? Why?

::: answer
The coin may by chance put noticeably more rich people into one group, so the groups would not be alike and the estimate would be unreliable. The balance holds on average and improves with more people.
:::
::::

::: exam {#ra-exam}
Typical question: say why randomisation identifies a causal effect, compute treated share minus control share, and state what the result does not tell us (individual effects). The exam is closed book with no calculators, so numbers are simple (syllabus p2; lecture 1 p.11).
:::

::: summary {#ra-sum}
A coin flip makes the treated and control groups alike on average and removes reverse causality, so the control group stands in for the missing counterfactual. The causal effect is the treated share minus the control share. It is an average effect, and it needs exogenous variation, which for many questions simply does not exist.
:::
