---
concept: bf:limits-to-arbitrage
title: "Limits to arbitrage: fundamental risk, noise trader risk, implementation costs and the joint-hypothesis problem"
est_minutes: 12
revised: 2026-12-01
revision_note: "Connections now point to lecture 4: limits to arbitrage in the dot-com bubble, and arbitrageurs riding the bubble."
---
:::: pretest {#lta-pre}
Two shares have claims on exactly the same cash flow, yet one trades 15% above its fair ratio. Would you expect a trader with no capital limits to profit from this, and why might the gap still persist?

::: answer
Yes in principle (buy the cheap share, short the dear one), but the gap can widen before it closes, so the trader may be forced out at a loss. This lesson shows why.
:::
::::

::: intuition {#lta-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:9,10,11,12,13,14,21" source=general}
[[arbitrage|Arbitrage]] is the force that is supposed to push prices back to [[fundamental-value|fundamental value]]: if an asset is mispriced, rational traders buy it or sell it until the gap closes. The slides argue it is limited, so [[mispricing|mispricing]] can be large and long-lived. They list three obstacles.

[[fundamental-risk|Fundamental risk]]: there is usually no perfect hedge, because the law of one price (identical assets have identical prices) holds only in special cases. Betting that a cheap oil stock will beat an expensive tech stock can lose money because oil prices fall for reasons unrelated to the mispricing. [[noise-trader-risk|Noise trader risk]]: the mispricing can get worse in the short run, as in a bubble, so an arbitrageur who must liquidate early realises a loss even if prices would eventually converge. Implementation costs: transaction costs, information costs and [[short-sales-constraints|short-sales constraints]], plus the fact that arbitrageurs cannot afford to wait indefinitely (horizon risk) or to act alone (synchronization risk).

The [[joint-hypothesis-problem|joint-hypothesis problem]] makes mispricing hard to even detect. Any test of mispricing is a joint test of mispricing and of an asset pricing model. If a strategy earns "alpha" (average return not explained by risk), we cannot tell whether it is mispricing or a risk factor missing from the model. The slides' point is that only a few cases identify mispricing beyond doubt, such as [[twin-shares|twin shares]].

Twin shares are the same company listed under separate legal identities in different countries, with claims on exactly the same cash flow. Royal Dutch (Netherlands) and Shell Transport (UK) merged in 1907 and shared cash flows 60/40 until 2005. Parity therefore means Royal Dutch should trade at 1.5 times Shell's value (60/40 = 1.5). The slide's figure shows deviations from parity ranging from about -0.07 to +0.20 over 1989-2004, with long swings (about +0.15 to +0.20 around 1996 and 1998-99).

The slides ask why noise trader risk is high for twin shares. Fundamental risk is zero (same cash flow) and costs are small (liquid shares), so the only risk left is that the gap widens before closing, and nothing forces it to close before the shares merge. In 1989-2004 the gap moved for years, so an arbitrageur holding a position could suffer large paper losses. Short selling (slide 21) means borrowing the stock for a fee, selling it at the current price, buying it back later and returning it, so profit is the price change minus the fee. The slides ask for the number one risk of a short sale. Our answer: the price rises instead of falling, since a short position has no cap on its loss. Other examples on the slides: index inclusions (price jumps when a stock joins the S&P 500 although its fundamental value is unchanged, purely from demand by passive investors), closed-end funds (price differs from net asset value, mostly noise trader risk) and equity carve-outs, the subject of the next lesson.
:::

:::: worked {#lta-work source=general}
**Worked example (exam-style, not a past exam; fictional numbers).** A fictional pair of twin shares has claims split 60/40, with Shell at 20 and Royal Dutch at 33. Is there mispricing, and why might it persist?

1. Parity requires Royal Dutch = 1.5 x Shell = 1.5 x 20 = 30, because both claim the same cash flow in the ratio 60:40.
2. The actual price of 33 is 10% above 30 (3/30), so Royal Dutch is overpriced relative to Shell.
3. The arbitrage is to short Royal Dutch and buy Shell. It is safe on fundamentals, but if the premium widens to 20% before it closes, the arbitrageur loses on paper and may be forced to close the position.
4. **Conclusion:** there is a clear mispricing, and it can persist because of noise trader risk, not fundamental risk.

::: why Why is the 10% gap not necessarily a risk-free profit?
Nothing guarantees convergence before the position must be closed, so the trade carries noise trader risk.
:::
::::

::: connections {#lta-conn src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:9,11,14; slides/ABF 4 - Financial Bubbles.pdf:33,34,37"}
Limits to arbitrage are one of the two pillars of behavioral finance (the other being biases). The next lesson, Lamont and Thaler (2003), studies a case with almost no fundamental or noise trader risk, where short-sales constraints do the work. Lecture 4 applies the same list to the dot-com bubble (slides p.33-34) and adds a twist: arbitrageurs may choose to ride a bubble instead of fighting it (slide p.37). Common mistake: saying mispricing implies arbitrage profits. It does not, because costs and risks can make the gap unprofitable to exploit.
:::

:::: check {#lta-chk}
1. Name the three obstacles to arbitrage.

::: answer
Fundamental risk, noise trader risk, implementation costs (including short-sales constraints).
:::

2. What if the twin shares were certain to merge in one year at parity? Which risk shrinks?

::: answer
Noise trader risk shrinks, since convergence is guaranteed by a known date. Some risk remains before then, because the gap can still widen in the meantime.
:::
::::

::: exam {#lta-exam}
Likely prompts: list and explain the risks and costs of arbitrage, explain the joint-hypothesis problem, and say why twin shares are a clean test (and why noise trader risk is high). Closed book (L1 p5).
:::

::: summary {#lta-sum}
Arbitrage is risky and costly: fundamental risk, noise trader risk and implementation costs including short-sales constraints. The joint-hypothesis problem makes mispricing hard to identify, since any test also tests the asset pricing model. Twin shares such as Royal Dutch and Shell have identical cash flows, yet deviated from 60/40 parity for years.
:::
