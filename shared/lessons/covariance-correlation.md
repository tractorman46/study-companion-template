---
concept: shared:covariance-correlation
title: "Recap: covariance and correlation"
est_minutes: 18
revised: 2026-10-04
revision_note: Deeper explanation, a second example, two more worked examples and a connections block.
---
:::: pretest {#b-pre}
Two assets each have a [[variance]] of 100. In good times both go up, in bad times both go down. Without calculating anything: is the number that measures "how much they move together" positive or negative? And can it be larger than 100?

::: answer
Positive. Whenever one is above its mean the other tends to be above its mean too, so the products of their deviations are mostly positive. It cannot exceed 100 here: covariance is at most the product of the two [[standard-deviation|standard deviations]] (10 × 10 = 100). That upper bound is exactly why dividing by that product gives a number between −1 and +1, the correlation.
:::
::::

::: intuition {#b-int source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:14, 27"}
Variance describes **one** asset: how far its return typically strays from its own mean. Covariance describes **two** assets at once. It asks a simple question about every possible outcome: when asset A is above its mean, is asset B typically above its mean as well, below it, or neither?

**How the number is built.** Take one outcome (a month, a state of the world). Compute A's deviation from its mean and B's deviation from its mean, and multiply them.

- Both above their means: two positives, a positive product.
- Both below: two negatives, again a positive product.
- One above and one below: a negative product.

The covariance is the probability-weighted average of these products over all outcomes. If "same direction" outcomes dominate, it is positive; if "opposite direction" outcomes dominate, it is negative; if they balance, it is about zero.

**Example 1: ice cream and umbrellas.** Think of two shops in the same town. Ice-cream sales are above average in sunny months; umbrella sales are above average in rainy months. In a sunny month the ice-cream deviation is positive and the umbrella deviation negative; in a rainy month the reverse. Every product is negative, so the covariance is negative. An owner of both shops has a steadier income than an owner of two ice-cream shops. That is diversification in a nutshell, and it is why covariance sits at the heart of portfolio theory.

**Example 2: two bank stocks.** Two large banks are hit by the same interest-rate changes, the same recessions and the same regulation. Most months they deviate in the same direction, so their covariance is strongly positive. Holding both spreads company-specific risk (one bank's bad loan) but not the shared risk (a recession).

**Why we also need correlation.** The size of a covariance is hard to read. It grows if either asset is more volatile, and it changes with the units (returns in % give a covariance 10,000 times larger than returns in decimals). **Correlation** removes that by dividing by both standard deviations. What remains is a pure number between −1 and +1 that says only how *tightly* the two move together:

- +1: always in the same direction, in exact proportion (one is a scaled copy of the other plus a constant);
- 0: no linear tendency to move together;
- −1: always in opposite directions, in exact proportion.

The lecturer's first conclusion about risk (lecture 1, slide 14) is exactly this split: "the amount matters (mean and variance), and the relation with other factors (covariance) matters".
:::

::: visual {#b-vis source=general}
![Scatter plots of two assets' returns with correlation +0.9, 0 and −0.9](figures/correlation-scatter.png)

Each dot is one (simulated) month: A's return on the horizontal axis, B's on the vertical. With correlation +0.9 the cloud is a tilted, narrow band (most dots in the top-right and bottom-left quadrants, where both deviations have the same sign). With 0 it is a round blob (dots in all four quadrants equally). With −0.9 the band tilts the other way. The data are simulated with a fixed random seed, for illustration only.
:::

:::: formal {#b-formal source=general}
Let $x$ and $y$ be random returns with means $E[x]$ and $E[y]$.

1. [definition] Covariance: $\operatorname{cov}(x, y) = E\big[(x - E[x])(y - E[y])\big]$.
2. [identity] Short-cut form: $\operatorname{cov}(x, y) = E[xy] - E[x]E[y]$. (Derivation in the note below.)
3. [identity] $\operatorname{cov}(x, x) = \operatorname{var}(x)$: an asset's covariance with itself is its variance.
4. [identity] Symmetry: $\operatorname{cov}(x, y) = \operatorname{cov}(y, x)$.
5. [identity] Scaling and shifting: $\operatorname{cov}(a x + c,\; b y + d) = ab\,\operatorname{cov}(x, y)$ for constants $a, b, c, d$. Adding a constant does not change how something *moves*, so $c$ and $d$ drop out.
6. [identity] Anything constant has zero covariance with everything: $\operatorname{cov}(c, y) = 0$. A risk-free payoff cannot move with anything.
7. [definition] Correlation: $\rho_{x,y} = \dfrac{\operatorname{cov}(x, y)}{\sigma_x \sigma_y}$, with $\sigma$ the standard deviation.
8. [identity] $-1 \le \rho_{x,y} \le 1$ (the Cauchy–Schwarz inequality; you need the result, not the proof).
9. [identity] From 5 and 7: scaling $x$ by $a > 0$ multiplies both the covariance and $\sigma_x$ by $a$, so the correlation is unchanged.

::: note Why $E[xy] - E[x]E[y]$?
Multiply out: $(x - E[x])(y - E[y]) = xy - x\,E[y] - E[x]\,y + E[x]E[y]$. The means are constants, so taking expectations term by term gives $E[xy] - E[x]E[y] - E[x]E[y] + E[x]E[y] = E[xy] - E[x]E[y]$. This form reappears in the course's pricing equation (lecture 1, "the formula"), where it splits a price into a "no risk" part and a risk adjustment.
:::
::::

:::: worked {#b-work src="investments/exams/Example questions and answers on risk measurement.pdf:1"}
**Worked example 1: computing it.** Assets 2 and 3 from the course's risk-measurement example sheet. States 1, 2, 3 have probabilities 25%, 50%, 25%. Asset 2 returns −7, +5, +12 (%); asset 3 returns −3, +1, +4 (%).

1. Means: $E[x_2] = 0.25(-7) + 0.5(5) + 0.25(12) = 3.75$ and $E[x_3] = 0.25(-3) + 0.5(1) + 0.25(4) = 0.75$.
2. Deviations from the mean: asset 2: −10.75, +1.25, +8.25; asset 3: −3.75, +0.25, +3.25.
3. Products of deviations: $40.31$, $0.31$, $26.81$, all positive (the assets move together in every state).
4. Covariance (probability-weighted): $0.25(40.31) + 0.5(0.31) + 0.25(26.81) = 16.94$.
5. Standard deviations: $\operatorname{var}(x_2) = 46.69$, so $\sigma_2 = 6.83$; $\operatorname{var}(x_3) = 6.19$, so $\sigma_3 = 2.49$.
6. Correlation: $16.94 / (6.83 \times 2.49) = 0.997$.

::: why Why is the covariance weighted by the state probabilities, not just averaged?
Covariance is an expectation, and an expectation weights each outcome by its probability. State 2 is twice as likely as the others, so its product counts twice. (The example sheet makes the same point in its own calculation: "you need to count state 2 as 2 periods".)
:::

::: why Why is the correlation almost exactly +1?
Both assets are lowest in state 1, middle in state 2 and highest in state 3. In states 1 and 3, which carry the large deviations, asset 2's deviation is about 2.5 to 3 times asset 3's; in state 2 both deviations are tiny. Deviations that are exactly proportional in every state would give exactly +1.
:::
::::

:::: worked {#b-work2 source=general}
**Worked example 2: what changes when you scale.** Keep assets 2 and 3 from example 1, but now hold *twice* as much of asset 2 (a position whose return is $2x_2$), and add a fixed 1% management fee to asset 3 (return $x_3 - 1$).

1. New covariance: by rule 5, $\operatorname{cov}(2x_2,\; x_3 - 1) = 2 \times 1 \times \operatorname{cov}(x_2, x_3) = 2 \times 16.94 = 33.88$. The fee drops out.
2. New standard deviations: $\sigma(2x_2) = 2 \times 6.83 = 13.66$; $\sigma(x_3 - 1) = 2.49$ (a constant does not change spread).
3. New correlation: $33.88 / (13.66 \times 2.49) = 0.997$. Unchanged.

::: why Why does the fee have no effect on covariance at all?
Covariance measures co-*movement*. A fixed fee lowers asset 3's return by the same 1% in every state, so its deviations from its (now lower) mean are exactly the same as before.
:::
::::

:::: worked {#b-work3 src="investments/exams/Jul 16 exam adv inv  answ.pdf:2-3"}
**Worked example 3 (exam-style, from past exam Jul 16 Q3).** "Suppose the correlation between US and Chinese stocks was positive at first, and then becomes negative. Expected returns remain the same. What would this mean for a German investor's portfolio, which contained both with positive weights?"

The argument, the way the lecturer grades it:

1. **What changed.** Only the co-movement: the two markets now tend to move in opposite directions. Each market's own mean and variance are unchanged.
2. **Mechanism.** With a negative correlation, a bad month in one market tends to coincide with a good month in the other, so holding both cancels more risk than before. The diversification benefit increases.
3. **Consequence.** The investor can now reach the same expected return with less risk. The optimal weights will change; we cannot say exactly how without numbers, but with near certainty the investor still holds both, because each now hedges the other. (Lecture 1, slide 31 adds: *all* weights in the portfolio may change, not only those of the US and China.)

::: why Why can't we predict the new weights exactly?
The optimal weights depend on all means, variances and correlations together (lecture 1, slide 27). A correlation change shifts the whole trade-off, so the exact new weights need the full optimisation.
:::
::::

::: breaks {#b-breaks source=general}
- **Only linear co-movement.** Correlation measures how well a *straight line* describes the relation. Two assets can be tightly related in a non-linear way (an option and its underlying stock: the option barely moves for falls but rises steeply for rises) and still show a modest correlation.
- **Zero correlation is not independence.** If $y = x^2$ and $x$ is symmetric around zero, the correlation is 0, yet $y$ is completely determined by $x$.
- **Estimates move.** Correlations estimated from history change over time and tend to rise in crises (past exam Oct Q3). A portfolio built on calm-period correlations can be riskier than it looks.
- **Two states always give ±1.** With only two equally likely states, any two (non-constant) assets are perfectly correlated, positively or negatively, because each has just one "up" and one "down". Do not read anything into a ±1 from a two-state example.
:::

::: connections {#b-conn source=general}
**Where this is used in the course.**

- *Lecture 1, the pricing formula*: price = present value + covariance of the payoff with the stochastic discount factor. Covariance is how "timing" enters prices.
- *Lecture 1, portfolio theory*: portfolio variance is built from all the pairwise covariances; the optimal weights depend on "correlations!" (slide 27).
- *Lecture 2, beta*: an asset's beta is its covariance with the market divided by the market's variance.
- *Lectures 3 and 5*: anomalies and downside risk measures are about how an asset co-moves with bad times.

**Common mistakes.**

- Treating a correlation change between A and B as irrelevant for asset C. Every weight can change (the lecturer's "silliest error" #10).
- Averaging deviation products without the state probabilities.
- Comparing covariances across pairs with very different volatilities. Compare correlations instead.
:::

:::: check {#b-chk}
1. Asset A has $\sigma_A = 20\%$, asset B has $\sigma_B = 10\%$ and $\operatorname{cov}(A, B) = 0.01$ (returns in decimals). What is their correlation?

::: answer
$\rho = 0.01 / (0.20 \times 0.10) = 0.01 / 0.02 = 0.5$.
:::

2. You double your position in asset A. What happens to its covariance with B, and to its correlation with B?

::: answer
The covariance doubles ($\operatorname{cov}(2A, B) = 2\operatorname{cov}(A, B)$) but the correlation stays the same: the standard deviation of $2A$ also doubles, and the two effects cancel.
:::

3. What is the covariance between a risk-free asset and any stock, and why?

::: answer
Zero. The risk-free return is the same in every state, so its deviation from its mean is always 0 and every product is 0.
:::

4. Why is correlation, rather than covariance, the number to compare across asset pairs?

::: answer
Covariance mixes "how much they move together" with "how volatile each one is" (and depends on units). Correlation divides out the volatilities, so it is unit-free and always between −1 and +1, which makes pairs comparable.
:::
::::

::: exam {#b-exam src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:14, 27"}
Not examined on its own, but used everywhere: the optimal portfolio depends on the correlations (lecture 1), and every past exam has a question on what happens when a correlation changes (Jul 16 Q3, Jul 2020 Q1, Oct Q3).
:::

::: summary {#b-sum}
Covariance is the probability-weighted average product of two assets' deviations from their means; positive means they tend to move together. Correlation divides it by both standard deviations, so it is unit-free and lies between −1 and +1. Constants and scaling do not change correlation, and a riskless payoff has zero covariance with everything. Correlation captures only linear co-movement, and estimated correlations change over time, notably in crises.
:::
