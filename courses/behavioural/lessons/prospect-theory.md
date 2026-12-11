---
concept: bf:prospect-theory
title: "Prospect theory: reference dependence, loss aversion and probability weighting"
est_minutes: 12
revised: 2026-12-05
revision_note: "New connections block: lecture 5 applies prospect theory to the disposition effect and to lottery-like single-stock holdings."
---
:::: pretest {#pt-pre}
Would you accept a coin flip that wins USD 100 on heads and loses USD 100 on tails?

::: answer
Most people refuse, although the expected value is zero. The lesson shows that losses weigh about twice as much as equal gains.
:::
::::

::: intuition {#pt-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:37,45,46,47,48,49,50"}
[[prospect-theory|Prospect theory]] (Kahneman and Tversky 1979) is the best available descriptive summary of how people think about risk, whereas expected utility is normative (p.37). It changes two steps. **Framing:** outcomes are coded as gains and losses relative to a [[reference-point|reference point]], such as the status quo or current wealth, not as final wealth (p.45). **Evaluation:** each outcome gets a value $\nu(x)$ and each probability a decision weight $\pi(p)$, so $U=\sum\pi(p_i)\nu(x_i)$ (p.45), against $\sum p_iu(x_i)$ in EU (p.37).

The value function is S-shaped (p.46): concave for gains, convex and steeper for losses. This captures three features (p.47): reference dependence; satiation (diminishing sensitivity to gains and losses, $\alpha,\beta\in(0,1)$); and [[loss-aversion|loss aversion]], meaning losses hurt more than equal gains please (steeper for losses).

The weighting function, or [[probability-weighting|probability weighting]], is inverse-S shaped (p.48-49): it overweights small probabilities (so lottery tickets attract), is flat in the middle, and is steep near 1, which produces the [[certainty-effect|certainty effect]] (sure gains preferred even when the gamble has the higher EV).

**Numeric example (computed with the slide's typical parameters, ignoring weighting).** $\nu(100)=100^{0.88}\approx57.5$ and $\nu(-100)=-2.25\times57.5\approx-129.5$. The coin flip is worth $0.5\times57.5+0.5\times(-129.5)\approx-36$, so it is rejected though its expected value is 0.

**Real-world link.** The slides say most stock market models assume EU with mixed empirical support, and that prospect theory investors (loss aversion plus weighting) seem to do better, but this is a positive, not normative, model: it describes behaviour, it does not say people are right (p.50).
:::

:::: formal {#pt-formal src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:45,47,49"}
1. [definition] Value of outcome $x$ relative to the reference point: $\nu(x)=x^{\alpha}$ for $x\ge0$ and $\nu(x)=-\lambda(-x)^{\beta}$ for $x<0$.
2. [assumption] Typical estimates: $\alpha=\beta=0.88$ (diminishing sensitivity) and $\lambda=2.25$ (loss aversion). Here $\lambda$ is loss aversion; the later Malmendier-Nagel weighting parameter uses the same letter.
3. [definition] Decision weight: $\pi(p)=p^{\gamma}/(p^{\gamma}+(1-p)^{\gamma})^{1/\gamma}$, with typical $\gamma=0.64$.
4. [definition] Prospect value of a gamble: $U=\sum_i\pi(p_i)\nu(x_i)$.
5. [economics] Because $\gamma<1$, small probabilities are overweighted and large ones underweighted: $\pi(0.01)\approx0.049$, $\pi(0.5)\approx0.435$, $\pi(0.99)\approx0.926$ (computed with $\gamma=0.64$).
::::

:::: worked {#pt-work src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:47,49"}
**Worked example (exam-style, not a past exam).** "An investor turns down a bet that wins USD 100 or loses USD 100 with equal probability, and buys a lottery ticket with a 1% chance of a prize. Explain both choices with prospect theory."

1. The bet is coded as a gain or a loss relative to current wealth (the reference point), not as final wealth.
2. With the slide's typical parameters, $\nu(100)=100^{0.88}\approx57.5$ and $\nu(-100)=-2.25\times57.5\approx-129.5$. Ignoring probability weighting, the bet is worth $0.5\times57.5+0.5\times(-129.5)\approx-36$, so it is rejected even though its expected value is zero: loss aversion.
3. The weighting function turns a 1% chance into a decision weight of about $\pi(0.01)\approx0.049$, roughly five times too large, so a small chance of a big prize looks attractive.
4. **Conclusion:** loss aversion explains rejecting the fair bet; overweighting small probabilities explains the lottery ticket. Expected utility with one concave utility function struggles to produce both.

::: why Why does the reference point matter in step 2?
Without it there are no "losses": a USD 100 swing on top of a large wealth would be close to risk-neutral under expected utility.
:::
::::

::: breaks {#pt-breaks src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:47,49,50"}
- **Reference point is fixed.** The theory takes the status quo as given; if people code outcomes against another benchmark, gains and losses flip, and so do predictions (p.45).
- **Loss aversion fails ($\lambda=1$).** The value function becomes symmetric and the coin flip above is worth 0, so it would no longer be refused (p.47).
- **No probability weighting ($\pi(p)=p$).** The certainty effect and lottery-ticket demand disappear (p.49).
- **Normative reading.** The model is positive; it does not show the behaviour is optimal (p.50).
:::

::: connections {#pt-conn src="slides/ABF 5 - Individual Investors.pdf:14,16,17,32,33"}
Lecture 5 uses prospect theory twice. The disposition effect (selling winners, holding losers) follows when each stock is judged separately against its purchase price and losses loom larger than gains (slides p.32-33). Inverse-S probability weighting explains why households hold a few lottery-like single stocks next to diversified funds (slides p.14, 16-17).
:::

:::: check {#pt-chk}
1. Compute the prospect value of the +100/-100 coin flip with $\alpha=0.88$, $\lambda=2.25$ and no weighting (use $100^{0.88}\approx57.5$).

::: answer
$0.5\times57.5+0.5\times(-2.25\times57.5)\approx-36$, so it is rejected (p.47).
:::

2. What changes if $\lambda$ falls from 2.25 to 1, and why?

::: answer
The loss side then mirrors the gain side, the flip is worth $0.5\times57.5-0.5\times57.5=0$, and the refusal disappears. Loss aversion drives the rejection.
:::
::::

::: exam {#pt-exam}
Likely: name the two stages (framing, evaluation), describe the shapes of $\nu$ and $\pi$ in words, state what loss aversion and the certainty effect mean, and say that the model is positive. Parameters would be given or simple.
:::

::: summary {#pt-sum}
Prospect theory codes outcomes as gains and losses from a reference point and values them with an S-shaped function that is steeper for losses. Probabilities are replaced by weights that overweight small and underweight large probabilities. It describes behaviour; it is not a normative standard.
:::
