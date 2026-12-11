---
concept: bf:option-exercise-overconfidence
title: "Measuring CEO overconfidence from option exercise and stock purchases (Holder 67, Longholder, Net buyer, press)"
est_minutes: 12
---
:::: pretest {#oem-pre}
A CEO holds vested stock options that are deep in the money and will not expire for years. Her wealth is mostly tied up in her own company. If she is rational and risk averse, what should she do with the options, and what would it tell you if she keeps holding them?

::: answer
She should exercise and diversify, because her human capital and her wealth already bear the same firm-specific risk. Holding on anyway reveals that she believes the stock will rise more than is objectively likely. That is the idea behind measuring [[overconfidence|overconfidence]] from behaviour.
:::
::::

::: intuition {#oem-int src="slides/ABF 3 - CEO Overconfidence.pdf:34,35,36,37,38; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:11,12"}
**The problem.** We cannot ask CEOs how overconfident they are, so the slides use "revealed beliefs": what a CEO does with her own money (p35). CEOs are [[underdiversification|underdiversified]] by design. Their options cannot be traded, usually become exercisable from about year 5, and CEOs may not short the stock or hedge. Their human capital sits in the same firm too (p34). Such a CEO has too much firm-specific risk, so a rational risk-averse one should exercise vested options and diversify (Hall and Murphy, slide p36). Someone who keeps the exposure, or adds to it, believes the stock will rise more than is objectively likely.

**How early should she exercise?** The Hall and Murphy calibration uses [[crra-utility|CRRA utility]] with risk aversion 3, a 10-year [[call-option|option]] with [[strike-price|strike]] USD 30, and a stock at USD 50. [[moneyness|Moneyness]] is (50 - 30)/30 = 66.7%, about 67%. The optimal rule is a threshold that falls over time: at point A it is optimal to exercise after 5.5 years, and a higher risk aversion lowers the threshold (p36-37). MT (p12) say the 67% threshold fits risk aversion 3 with 66% of wealth in company equity, and they check robustness from 50% to 150%.

**Real-world example.** In the MT sample, more than 85% of the options held to the final year are in the money, and the median is 253% in the money (MT p12). Nobody who held to the end of the option's life was waiting for it to reach the money.

**Why only better-than-average beliefs.** Holding is predicted by the [[better-than-average-effect|better-than-average effect]] and self-attribution, not by [[miscalibration|miscalibration]]. Miscalibration lowers the perceived volatility of the stock, and lower volatility lowers the perceived option value, so a miscalibrated CEO would exercise sooner (MT p11).
:::

:::: formal {#oem-formal src="slides/ABF 3 - CEO Overconfidence.pdf:36,37,38; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:12,13" examined=no}
1. [economics] Vested options are non-tradeable and cannot be hedged, so a risk-averse, underdiversified CEO gains from exercising early to diversify (Hall and Murphy).
2. [definition] Moneyness $=(S-K)/K$, with $S$ the stock price and $K$ the strike.
3. [economics] For CRRA risk aversion 3 and 66% of wealth in company equity, the exercise threshold at year 5 is 67% moneyness; it falls as time passes.
4. [definition] Holder 67: overconfident if, at least twice in the sample, the CEO did not exercise options more than 67% in the money beyond year 5. Result: 58 of 113 CEOs, 51.3%.
5. [definition] Longholder: ever holds an option until the last year of its duration. Result: 85 of 661, 12.9%.
6. [definition] Net buyer: a net buyer of company equity during the first five years in the sample. Result: 97 of 158, 61.4%. The first five years classify the CEO and later years test the effect, so the two subsamples are disjoint (MT p13).
::::

:::: worked {#oem-work src="slides/ABF 3 - CEO Overconfidence.pdf:36,37,38,42; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:17,19"}
**Worked example (fictional).** A CEO holds options with strike USD 30. In year 5 the stock is USD 75 and she does not exercise. Is she overconfident?

1. Moneyness is (75 - 30)/30 = 150%, far past the 67% threshold. The rational benchmark says exercise.
2. Holder 67 counts this year as one violation; she is classed overconfident if it happens at least twice. If she then holds to the final year, she is also a Longholder. If she also buys company shares, she may be a Net buyer.
3. Before concluding, rule out the alternatives (slide p42; MT p17, p19). Inside information: holders beat the S&P 500 only 45.86% of the time, so they do not profit from it. Risk tolerance: a risk lover would lever up and be less cash-flow sensitive, and it cannot explain buying. Taxes: they give no prediction. Procrastination: more than 8% of Longholders trade in the two years before expiry, so they are not inert.
4. **Conclusion:** holding at 150% is consistent with overconfidence, and the alternatives must fail before we say so.

::: why Why does buying imply risk seeking?
An already underdiversified, risk-averse CEO should reduce firm-specific exposure, not add to it. Adding is rational only for a risk lover, or for someone who believes the expected return is higher.
:::
::::

::: breaks {#oem-breaks src="slides/ABF 3 - CEO Overconfidence.pdf:38,42,51; readings/S3-3 Hirshleifer, Low & Teoh (2012) - Are overconfident CEOs better innovators.pdf:7,8"}
**Different measures, different shares.** Holder 67 classes 51% of CEOs as overconfident, Longholder 13% and Net buyer 61% (slide p38). Longholder is the most conservative: it needs the strongest evidence. The slide asks whether the gap is worrying and does not answer it.

**Press measure (HLT p8).** Hirshleifer, Low and Teoh count articles in seven business outlets (New York Times, BusinessWeek, Financial Times, Wall Street Journal, Economist, Fortune, Forbes) that call the CEO "confident" or "optimistic" against those that call him "cautious" or "conservative" and similar terms. The press measure varies by CEO-year, while the options measure is persistent. In their options version, HLT use the average moneyness of the vested option portfolio, which is less precise than MT's (HLT p7). On this data 61.08% of observations are overconfident by options and only 8.12% by press (slide p51), another discrepancy the slide leaves open.

**Limits.** All measures rely on the belief that holding reveals beliefs. The alternatives are not ruled out perfectly, and the Holder 67 sample falls from 3,728 to 1,058 observations (MT p12).
:::

::: connections {#oem-conn src="slides/ABF 3 - CEO Overconfidence.pdf:38,42,51; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:19"}
These measures feed the Malmendier and Tate (2005) paper on investment and cash flow, the Hirshleifer, Low and Teoh paper on innovation, and the mergers study in the dark-side material (all lecture 3). Common mistakes: mixing up which measure uses which rule (Longholder needs holding to the last year, Net buyer is about stock purchases), and saying that miscalibration predicts holding.
:::

:::: check {#oem-chk}
1. State the three option and stock measures with their sample shares.

::: answer
Holder 67: 58 of 113 (51.3%). Longholder: 85 of 661 (12.9%). Net buyer: 97 of 158 (61.4%).
:::

2. Suppose the CEO were far more risk averse than the calibration assumes (higher risk aversion). What happens to the exercise threshold, and what does continued holding then show?

::: answer
The threshold falls, so she should exercise even earlier. Continued holding is then an even stronger signal.
:::
::::

::: exam {#oem-exam}
The exam is short open questions on slides and papers (lecture 1 p5). Slide prompts that may appear: the discrepancy between measures (p38, p51) and why buying implies risk seeking (p42).
:::

::: summary {#oem-sum}
CEOs should exercise vested options once they are about 67% in the money after year 5. Holding on anyway (Holder 67, Longholder) or buying more stock (Net buyer) reveals beliefs that the firm will do better than average. Alternatives such as inside information, risk tolerance, taxes and inertia fit the evidence poorly. The press measure of HLT gives a different, time-varying classification.
:::
