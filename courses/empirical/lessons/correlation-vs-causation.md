---
concept: emf:correlation-vs-causation
title: "Why a correlation is not a causal effect: omitted variables and reverse causality"
est_minutes: 12
---
:::: pretest {#cvc-pre}
People with higher financial literacy scores are much more likely to own stocks. Does that show that teaching financial literacy would raise stock ownership?

::: answer
No. The pattern is real, but it can arise even if literacy does nothing. The lesson shows two ways this happens.
:::
::::

::: intuition {#cvc-int src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:19,20,21,22,23,24"}
Finance asks causal questions: does ESG investing make firms greener, does private equity create or extract value, does financial education change how people invest (p.19)? A [[causal-effect|causal effect]] is what would change in Y if we changed X and nothing else. The data we usually have only show whether two things move together, which is a [[correlation|correlation]]: a number that is positive when high values of X tend to come with high values of Y. The deck (p.20-21) shows a strong positive correlation between financial literacy and stock market participation, and ask whether it is causal.

There are two reasons to doubt it (p.22). The first is [[omitted-variable-bias|omitted variable bias]]: something we do not observe, such as wealth, education or family background, raises both X and Y. If it is missing from the analysis, we credit X with an effect that really belongs to the hidden factor. The second is [[reverse-causality|reverse causality]]: Y affects X. People who already own stocks may learn about finance because they own them, so the arrow points from ownership to literacy.

**Example 1 (numeric, fictional numbers).** Take 1,000 people: 500 rich, 500 poor. Suppose 80% of the rich and 20% of the poor are financially literate. Suppose stock ownership is 60% for the rich and 20% for the poor, whether literate or not, so literacy has zero causal effect. The literate group holds 400 rich and 100 poor people: 500 people, of whom 400 x 0.6 + 100 x 0.2 = 260 own stocks, or 52%. The non-literate group holds 100 rich and 400 poor: 100 x 0.6 + 400 x 0.2 = 140 own stocks out of 500, or 28%. The gap is 24 percentage points, and all of it comes from wealth, because literate people are mostly rich and rich people own more stocks. Seeing the 24 points, a naive reader would conclude that literacy matters a great deal.

**Example 2 (real-world, the reverse case).** A stock owner reads the financial press, follows earnings and learns what a dividend is, because money is at stake. In the data, literacy and ownership move together, but here ownership produces literacy. Teaching literacy to non-owners would not obviously make them buy shares.

**Example 3 (analogy, and where it breaks).** The opposite error also exists (p.23-24). You sail straight across a lake while the wind keeps changing, and you keep adjusting the rudder to hold your heading. Rudder angle and travel direction are uncorrelated, yet the rudder clearly causes your direction: "no correlation can mean causation". The point is that a hidden force (the wind) is offset by your adjustments. The analogy breaks in two places: the offsetting here is deliberate and almost perfect, whereas in finance data it is rarely so exact, and it only warns that zero correlation proves nothing; it gives no way to find the true effect.
:::

:::: worked {#cvc-work source=general}
**Worked example (fictional scenario, not from a past exam).** A fictional study of 2,000 investors finds that those who attended a brokerage's webinars earn higher annual returns than those who did not. The brokerage concludes that webinars raise returns. Give two reasons to doubt this.

1. Omitted variable: investors who sign up for webinars may be more motivated, wealthier or better informed. These traits could raise returns by themselves, so the gap would appear even if webinars taught nothing.
2. Reverse causality: investors who are already doing well may be more eager to keep learning, or be invited by the brokerage because their accounts are large.
3. **Conclusion:** the correlation is compatible with webinars having a zero effect; to separate the two stories we need variation in attendance that is not driven by such traits.

::: why Why does it not help to say "we will control for wealth"?
We can only account for what we observe. Motivation or family background may be unmeasured, so a hidden driver can remain (p.22).
:::
::::

::: connections {#cvc-conn src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:22,23,24"}
The rest of the course is a toolbox for getting around these two problems when we cannot run an experiment: event studies (lecture 3), instrumental variables (lecture 4), difference-in-differences (lecture 5) and regression discontinuity (lecture 6). Lecture 2 covers the statistics for estimating associations. Common mistakes: saying "correlation does not imply causation" without naming a specific hidden variable or reverse path; and concluding that a zero correlation means no causal effect.
:::

:::: check {#cvc-chk}
1. Name the two reasons a correlation between X and Y may not be causal, and give a one-line example of each in finance.

::: answer
Omitted variable bias (wealth raises both literacy and stock ownership) and reverse causality (owning stocks makes people learn about finance).
:::

2. What happens in the fictional 1,000-person example if literacy rates were equal (50%) among rich and poor? Why?

::: answer
Both groups would then have the same mix of rich and poor, so ownership would be 40% in each and the 24-point gap would vanish. The gap came from literacy being unevenly spread across wealth, not from literacy itself.
:::
::::

::: exam {#cvc-exam}
Expect a "is this relationship causal?" question: name the omitted variable or the reverse path in the given setting. The exam is closed book with multiple choice and free-form questions, and focuses on intuition and research design (syllabus p1-2).
:::

::: summary {#cvc-sum}
A correlation shows co-movement, not a causal effect. It can come from an unobserved factor that drives both variables (omitted variable bias) or from Y causing X (reverse causality). Zero correlation also does not rule out causation, as the sailing example shows.
:::
