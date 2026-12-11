---
concept: bf:representativeness-extrapolation
title: "Representativeness and the law of small numbers: extrapolation and P/E swings"
est_minutes: 5
---
:::: pretest {#rep-pre}
A fund beats the market three years in a row. Is that strong evidence that it is a skilled fund?

::: answer
Not necessarily: three years is a tiny sample, and luck produces such runs. People nonetheless read small samples as telling the truth about the underlying process, which is the bias this lesson covers.
:::
::::

::: intuition {#rep-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:28,29,30,31,32,33"}
[[representativeness|Representativeness]] means judging how likely something is by how well it matches a familiar pattern, so people overestimate the probability of events that resemble their examples (p.29). One consequence is sample size neglect, or the [[law-of-small-numbers|law of small numbers]]: people expect even a small sample to look like the process that generated it, so they infer the process from too few data points and see trends too quickly in random data (p.29-30). In finance the result is trend chasing. The slides cite return-chasing by mutual fund investors (Frazzini and Lamont 2008; Goyal and Wahal 2008) and say that trend chasing can create momentum, reversals and bubbles (p.30).

[[extrapolation|Extrapolation]] is the market-level version: investors project a few years of strong earnings far into the future. To see why that moves prices, write the price as the [[present-value|present value]] of future earnings, $P_t=\sum_{i=1}^{\infty} E_{t+i}/(1+r_{t+i})^i$. Dividing by current earnings gives
$$\frac{P_t}{E_t}=\sum_{i=1}^{\infty}\frac{1+g_{t+i}}{(1+r_{t+i})^i},$$
so the P/E ratio can change only if expected earnings growth $g$ or the discount rate $r$ changes (p.32). **Numeric illustration (fictional, one period only).** With $r=5\%$, expecting earnings growth $g=10\%$ instead of $2\%$ raises that period's term from $1.02/1.05\approx0.97$ to $1.10/1.05\approx1.05$; if investors believe the high growth lasts forever, the whole sum rises, and the P/E rises with it.

**Real-world example.** US market P/E peaked near 25 in 1901, 32 in 1929, 24 in 1966 and 44 in 2000, while interest rates were low and smooth (p.31). The slides say there is no consensus on why (p.31, p.33). Rational stories struggle: P/E should track cash-flow growth but may not, and this was rejected by Shiller (1981) (variation in $g$); P/E does not predict interest rates and shows little evidence of predicting changes in risk (variation in $r$); large shifts in risk aversion remain, but are hard to tell apart from sentiment (Tetlock 2007) (p.33). The behavioral story is that investors extrapolate recent market performance, which is incorrect by the law of small numbers, and survey data support this (p.33).
:::

:::: check {#rep-chk}
1. In $P_t/E_t=\sum(1+g)/(1+r)^i$, which two inputs can move the P/E, and which does the behavioral story point to?

::: answer
Expected earnings growth $g$ and the discount rate $r$. The behavioral story says $g$ is overstated because investors extrapolate recent strong earnings (p.30, 32-33).
:::
::::

::: exam {#rep-exam}
Likely prompt: explain representativeness or the law of small numbers and how it links to P/E swings and trend chasing. Name the rational explanations (growth, discount rate) and why the slides find them wanting.
:::

::: summary {#rep-sum}
People judge by resemblance and read too much into small samples, so they extrapolate recent performance. Since P/E depends only on expected growth and discount rates, and the rational stories explain the 1901-2000 swings poorly, extrapolation is the behavioral explanation. Trend chasing can then produce momentum, reversals and bubbles.
:::
