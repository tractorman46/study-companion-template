---
concept: bf:disposition-effect
title: "The disposition effect: selling winners and holding losers, and why prospect theory with narrow framing explains it"
est_minutes: 12
---
:::: pretest {#de-pre}
You hold two stocks, both bought at EUR 50. One is now at EUR 60, the other at EUR 40. You must raise cash and sell one. Which do you sell, and which would a tax-minimising investor sell?

::: answer
Most people sell the winner. A tax-minimiser sells the loser, because the realised loss can reduce the tax bill. The gap between the two answers is the [[disposition-effect|disposition effect]].
:::
::::

::: intuition {#de-int src="slides/ABF 5 - Individual Investors.pdf:5,31,32,33; slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:46; readings/S5-1 Chang, Solomon & Westerfield (2016) - Looking for someone to blame.pdf:1"}
**The pattern.** The disposition effect (Shefrin and Statman 1985) is the preference for selling winners relative to losers: "sell winners, hold losers" (slide 31). It is one of the ways individual investors trade suboptimally (slide 5). The paper CSW (p.1) notes it has been documented in stocks, options, real estate and betting, among futures traders, fund managers and individuals, in the US, Finland and China.

**Rational explanations fail** (slide 32). Taxes point the other way, since selling losers is what saves tax. Information does not help either: if winners were sold because they would soon do worse, the data would show it, but the slide says future performance is not confirmed in the data (Odean 1998 and later research). One behavioural explanation is an irrational belief in mean reversion, meaning that losers will bounce back.

**Prospect theory with narrow framing** (slides 32-33). Under [[narrow-framing|narrow framing]], each stock is evaluated separately, so gains and losses are assessed stock by stock. This is [[mental-accounting|mental accounting]]: every position is its own account, and the purchase price is its [[reference-point|reference point]]. Now apply [[prospect-theory|prospect theory]]. The value function is concave over gains and convex over losses (lecture 1, slide 46). Step by step:

1. A stock above its purchase price sits in the gain domain, where the investor is risk averse. Keeping it means a gamble between a higher and a lower price, and a risk-averse person prefers the sure gain, so she sells and locks it in.
2. A stock below its purchase price sits in the loss domain, where the investor is risk seeking (the [[reflection-effect|reflection effect]]). Keeping it is a gamble on recovery, which she prefers to a sure loss, so she holds.
3. [[loss-aversion|Loss aversion]] adds to step 2: selling turns a paper loss into a realised one, which hurts more than an equal gain pleases.

**Example 1 (numeric, fictional).** A stock bought at EUR 50 now trades at EUR 60. Sell it and the investor books EUR +10. Hold it and, say, it is equally likely to be EUR 50 or EUR 70 next month: the same average of EUR 60. With a concave value function, the sure +10 is worth more than the average of +0 and +20, so she sells.

**Example 2 (real-world).** Slide 66 states the cost: the disposition effect creates unnecessary tax liabilities, because gains are realised and losses are left unrealised.
:::

:::: worked {#de-work src="slides/ABF 5 - Individual Investors.pdf:31,32,33,66"}
**Worked example (fictional).** An investor bought stock A and stock B at EUR 50 each. A is now EUR 60 and B is EUR 40. She needs EUR 1,000 in cash.

1. **Frame.** Under narrow framing she keeps two accounts, each with reference point EUR 50. A is +EUR 10 per share, B is -EUR 10 per share.
2. **Decision.** Selling A realises a gain, which is attractive for a risk-averse investor in the gain domain. Selling B realises a loss; loss aversion makes this painful, and in the loss domain she is willing to gamble on a rebound.
3. **Tax.** Selling B would realise a deductible loss, so a tax-minimiser sells B, not A (slide 32).
4. **Conclusion:** the disposition investor sells A, the winner, and gives up the tax benefit; this is the extra tax cost of slide 66.

::: why Why does the same EUR 10 change feel different for A and B?
Because each is measured from its own reference point, and the value function is steeper for losses than for gains. Losses loom larger.
:::
::::

::: connections {#de-conn src="slides/ABF 5 - Individual Investors.pdf:5,33,44"}
**Back to lecture 1.** The explanation reuses [[prospect-theory|prospect theory]] and [[narrow-framing|narrow framing]], first met in the equity premium puzzle. Narrow framing is the key extra step: the S-shaped function is applied to each stock, not to total wealth.

**Forward.** In mutual funds, investors do roughly the opposite: they sell losing funds more readily than winning ones (slide 44). The next paper lesson (CSW 2016) explains why the same people behave in both ways.

**Common mistakes.** Calling the effect a "tax strategy" (taxes predict the reverse), and forgetting that prospect theory alone is not enough: it needs narrow framing so that gains and losses are measured per stock.
:::

:::: check {#de-chk}
1. State the disposition effect and give two reasons the rational explanations fail.

::: answer
A preference for selling winners over losers. Taxes favour selling losers, and information does not confirm that winners will underperform (slide 32).
:::

2. Suppose the investor looked at her total portfolio value, not each stock (broad framing). What would happen to the effect, and why?

::: answer
It should weaken. With one account, the loss on B is netted against the gain on A, so neither position has its own reference point and the gain-versus-loss domain split by stock disappears. This is why narrow framing is needed (slide 33).
:::
::::

::: exam {#de-exam}
Likely short open question (lecture 1, p5: closed book): define the disposition effect, say why taxes and information do not explain it, and explain it with prospect theory and narrow framing.
:::

::: summary {#de-sum}
The disposition effect is the tendency to sell winners and hold losers. Taxes and information cannot explain it; it follows from prospect theory applied under narrow framing, where each stock is its own account with its purchase price as reference point. It costs investors unnecessary tax.
:::
