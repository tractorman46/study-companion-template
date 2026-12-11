---
concept: emf:counterfactual
title: "The missing counterfactual: the fundamental problem of causal inference"
est_minutes: 12
---
:::: pretest {#cf-pre}
You want to know whether financial education made Person A buy stocks. Person A took the course and owns stocks. What single extra fact would settle the question?

::: answer
Whether A would own stocks without the course. We can never observe that, which is the central problem of this lesson.
:::
::::

::: intuition {#cf-int src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:25"}
The research question on p.25 of the deck is the effect of receiving financial education on owning stocks. For each person we observe one outcome: ownership under the choice that was actually made. The [[causal-effect|causal effect]] for a person is the difference between ownership with the education and ownership without it, for that same person. A person who received the education is in the [[treatment|treatment]] state; the alternative state is what the person would have experienced without it. That alternative is the [[counterfactual|counterfactual]]. It is missing by construction, because nobody can both take and not take the course at the same time. The deck (p.25) shows this as a table: Person A, education yes, owns stocks yes; Person A, education no, owns stocks "?".

This is why causal inference is hard and not just data-hungry. More data on people who did take the course never fills in the "?", because each person still shows only one row. The best we can do is to find another group that stands in for the missing row. That stand-in is the [[control-group|control group]]: people who did not receive the treatment. The whole problem is then whether the control group really resembles what the treated would have been without treatment. The last lesson showed that it often does not: if wealthy people are more likely to take the course, the control group is poorer and owns fewer stocks anyway, so the comparison mixes the effect of the course with the effect of wealth.

**Example 1 (numeric, fictional).** Say that Person A owns stocks after the course. If A would have owned stocks anyway, the effect for A is zero. If A would not have, the effect is one extra stock owner. Both stories fit exactly the same observed data, so the data alone cannot tell them apart. Now take a fictional group of 100 course-takers, 60 of whom own stocks, and 100 non-takers, 40 of whom own stocks. The gap is 20 points, but it is the true effect only if the takers would also have had 40% ownership without the course. If takers are richer, the true effect could be smaller.

**Example 2 (real-world).** A firm raises its dividend and its share price rises. To say the dividend caused it, we need the share price of that same firm at the same date had the dividend not been raised. We see only one world. Looking at other firms, or the same firm earlier, are attempts to build the missing counterfactual, and each works only if that stand-in is credible. (General reasoning, not from the slides.)
:::

:::: worked {#cf-work source=general}
**Worked example (fictional scenario, not from a past exam).** A fictional pension fund offers a savings app to all members. After a year, members who used the app save on average EUR 900 more than those who did not. A manager says: "The app raises savings by EUR 900." What is missing from this claim?

1. The claim needs the savings of the same users had they not had the app. This is the counterfactual and is not observed.
2. The non-users are a stand-in for it, but app users chose to use it. They may already be careful savers, so they would have saved more even without the app.
3. **Conclusion:** EUR 900 is a difference between two different groups, not the effect for the same people. It equals the true effect only if users and non-users would have saved equally without the app.

::: why Why can't we just ask users how much they would have saved without the app?
Such an answer is a guess, not an observation; it can be biased by hindsight and by how they feel about the app.
:::
::::

::: connections {#cf-conn src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:25,26"}
The counterfactual is the target that every method in the course tries to approximate: random assignment (next lesson) builds it with a coin flip, and event studies, instrumental variables, difference-in-differences and regression discontinuity (lectures 3-6) build it when we cannot randomise. Common mistake: treating any comparison group as if it were the counterfactual without asking why people ended up in each group.
:::

:::: check {#cf-chk}
1. In one sentence, what is the fundamental problem of causal inference?

::: answer
For each person we see the outcome only under the treatment status they actually had, never under the alternative, so the individual effect cannot be observed (p.25).
:::

2. What happens if we collect ten times as many course-takers and non-takers and compare them? Does the problem go away?

::: answer
No. A larger sample gives a more precise gap between the two groups, but the missing row for each person is still missing, and the gap is still biased if the groups differ for other reasons.
:::
::::

::: exam {#cf-exam}
Expect to be asked what the counterfactual is in a given setting, and why it is not observed. The exam is closed book and tests intuition and research design (syllabus p1-2).
:::

::: summary {#cf-sum}
The causal effect on a person compares their outcome with and without treatment, but we see only one of the two. The unseen one is the counterfactual. Every causal method is a way to build a believable stand-in for it, usually a control group.
:::
