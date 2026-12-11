---
concept: bf:experimental-asset-markets
title: "Experimental asset markets: the Smith-Suchanek-Williams design, bubbles with known fundamentals, and what dampens them"
est_minutes: 12
---
:::: pretest {#eam-pre}
In a lab market, an asset pays an expected 24 cents per period for 15 periods, then nothing. Everyone knows this. Do you expect trades near the fundamental value?

::: answer
Theory says yes, but the experiments find large bubbles with inexperienced subjects. The lesson shows what the design is, what the data look like and what removes the bubble.
:::
::::

::: intuition {#eam-int src="slides/ABF 4 - Financial Bubbles.pdf:11,12,14,15,16,17,25; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:1,2"}
**Why experiments (p11).** In real markets, bubbles are hard to identify because fundamentals are hard to estimate. In a lab you can fix the fundamental value, fix the duration and pay real money, then check whether a bubble still arises.

**The Smith, Suchanek and Williams (1988) setup (p12).** One risky asset pays dividends for 15 periods. Each period the dividend is 0, 8, 28 or 60 cents, each with probability 25%, so the [[expected-value|expected]] dividend is (0 + 8 + 28 + 60) / 4 = 24 cents. Subjects get cash and shares and trade in a [[double-auction|double auction]], where many buyers and sellers post bids and asks at once. There is no asymmetric information and no ambiguity, and the same traders repeat the market.

**Example 1 (numeric).** The [[fundamental-value|fundamental value]] in a period is 24 cents times the number of periods remaining, including the current one. It starts at 24 × 15 = 360 cents (USD 3.60), then 336, 312, and so on down to 24 in period 15. Period 9 has 7 periods left, so the value is 168; period 10 has 6 left, so 144. A trader who pays 330 in period 9 pays about 1.96 times the value (330 / 168), although the expected payout from then on is only 168.

**Example 2 (real world, p14-17 and p25).** The figure shows two groups. An inexperienced group trades near 75 at the start, far below value, then climbs to about 330 around periods 9-10 and crashes to about 35 by period 15. This is a [[bubble|bubble]] in a market where everyone can compute the value. A twice-experienced group starts around 270, which is 25% below 360, and then tracks the value down to about 25.

**Robust to many changes (p18; paper pp.1-2).** Bubbles persist with professionals (business owners, executives, dealers, advisors), fees, capital gains taxes, price limits, short selling, margin buying, market size of 9 or 300 participants, certain dividends and futures markets. The paper's phrase is that "it seems to be everybody". Prices do converge to fundamental value across experience levels, but the idea that information is immediately incorporated by rational calculation is falsified.
:::

::: visual {#eam-vis src="slides/ABF 4 - Financial Bubbles.pdf:14,15,16,17,25"}
Fundamental value F and approximate prices read off the slide figure (cents, approximate):

| Period | 1 | 3-4 | 9-10 | 15 |
|---|---|---|---|---|
| F | 360 | 312, 288 | 168, 144 | 24 |
| Inexperienced | about 75 | not read | about 330 | about 35 |
| Twice-experienced | about 270 | about 320 | not read | about 25 |

The twice-experienced group also trades much lower volume.
:::

:::: formal {#eam-formal src="slides/ABF 4 - Financial Bubbles.pdf:12"}
1. [assumption] Dividends are i.i.d. draws from {0, 8, 28, 60} cents, each with probability 1/4, for T = 15 periods, with no terminal value.
2. [definition] The expected dividend is E[d] = 24 cents.
3. [identity] The value in period t is F_t = 24 × (16 − t), the sum of the remaining expected dividends, so F_1 = 360 and F_15 = 24.
4. [identity] F_t − F_{t+1} = 24 cents each period.
::::

:::: worked {#eam-work src="slides/ABF 4 - Financial Bubbles.pdf:12,14,15,16,17"}
**Worked example.** "Why does the fundamental value fall by 24 cents each period?"

1. Each period one expected dividend of 24 cents is paid out to the holder.
2. The asset has no terminal value, so after the period one fewer dividend remains.
3. **Conclusion:** F falls by exactly 24 cents. A price that rises toward 330 in period 9 (value 168) therefore goes against a declining value.

::: why Why is a price of 75 in period 1 also a mispricing?
It is far below 360, so the market starts underpriced before the run-up; underpricing can also occur (p2).
:::
::::

::: connections {#eam-conn src="slides/ABF 4 - Financial Bubbles.pdf:19,24,28; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:2"}
**What dampens bubbles.** Caginalp, Porter and Smith (2001), with inexperienced subjects, find two factors: low liquidity (low cash-to-asset ratio or deferred dividends, so less cash to bid prices up) and revealed beliefs (the whole bid-ask book is visible) (p19).

**Experience (p24; paper p.2).** Taking part three times in the same experiment and group removes the bubble. In the paper's words, experience in the same environment is the only condition that reliably eliminates bubbles; with a certain dividend, once-experienced subjects suffice. Whether that survives a changed environment is the next paper's question (the rekindle experiment).

**Three measures (p28).** [[bubble-amplitude|Amplitude]]: trough-to-peak change in price relative to fundamental value. [[bubble-duration|Duration]]: number of periods with price rising relative to fundamental value. Turnover: volume relative to shares outstanding.

**Common mistake.** Comparing the 330 peak with the starting value 360: the comparison is with the value in that period (168 in period 9).
:::

:::: check {#eam-chk}
1. State the fundamental value in period 10 and say how it is computed.

::: answer
144 cents: 24 times the 6 periods remaining (including period 10).
:::

2. Suppose the dividend were certain at 24 cents each period. Would the value path change, and what does the paper say about experience?

::: answer
The value path is the same, 24 times periods remaining. The paper (p.2) notes that with a certain dividend only once-experienced subjects are needed to remove the bubble.
:::

3. Name the three mispricing measures.

::: answer
Amplitude, duration and turnover.
:::
::::

::: exam {#eam-exam}
Slide prompt p12 ("why does F fall by 24 cents?") is likely material, as is what dampens bubbles. Exams are short open questions on slides and papers, closed book (lecture 1 p5).
:::

::: summary {#eam-sum}
In the SSW design the value is known and falls by 24 cents per period, yet inexperienced groups trade up to about 330 around periods 9-10 against a value of 168. Bubbles survive many robustness changes. Low liquidity and revealed beliefs dampen them, and repeated experience in the same environment removes them.
:::
