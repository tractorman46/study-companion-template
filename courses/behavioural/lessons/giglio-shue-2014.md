---
concept: bf:giglio-shue-2014
title: "Giglio & Shue (2014): no news is news, underreaction to the passage of time in mergers"
est_minutes: 12
revised: 2026-12-11
revision_note: "Added a mock-style (a)/(b)/(c) worked question with model answer; exam block now follows the mock."
---
:::: pretest {#gs-pre}
A target trades at USD 25 after a bid of USD 30 (target was USD 20 before the bid). There is a 50% chance the deal completes at USD 30 and 50% that it fails and the price returns to USD 20. Can you expect to make a profit by buying at USD 25 after the announcement?

::: answer
Not on these numbers: the [[expected-value|expected value]] is 0.5 x 30 + 0.5 x 20 = USD 25, the price you paid. A profit needs the market to have the probabilities wrong. The paper shows the chance of completion changes predictably with time, and prices do not fully follow.
:::
::::

::: intuition {#gs-int src="slides/ABF 2 - Corporate Finance - M&A.pdf:51,52,53,54,55; readings/S2-3 Giglio & Shue (2014) - No news is news.pdf:1,2,3,4"}
**Question.** Does the market learn from the absence of news? The paper (p.1) argues that the passage of time itself carries information, as in the story of the dog that did not bark. It tests this on mergers, which have a clear start (the announcement), and a stochastic end: the deal completes or is withdrawn, after an interim period of several months to a year (pp.2-3). Its sample covers over 5,000 mergers (p.3).

**The hazard rate.** The [[hazard-rate|hazard rate]] of completion in week $t$ is the probability that the merger completes in week $t$, given that it has neither completed nor been withdrawn before. If this changes with time, then time tells us something. The finding (slide 55, paper p.3): the completion hazard is hump-shaped. It rises from about zero, peaks around week 25 and falls towards zero at one year. The withdrawal hazard is roughly flat.

**Why returns should not be predictable, and are.** If the market understood this pattern, the price today would already reflect a high completion chance tomorrow, and the average return would be the risk-free rate plus compensation for risk. Instead, average returns rise and fall with the hazard rate: just above 20 bp per week early on and above 40 bp per week between weeks 20 and 30 (p.3). A basis point (bp) is 0.01%.

**Example 1 (numeric, using slide 52).** At USD 25 with a 50/50 chance of USD 30 or USD 20, the expected payoff is USD 25, so the expected profit is zero. The paper's point is not that the 50% is wrong on average. It is that the true completion chance per week moves over time (low at first, high around the peak, low again) while the market acts as if the chance were flatter.

**Candidate explanations (slide 54).** Compensation for risk; variation in frictions and asymmetric information; or [[underreaction|underreaction]] plus limits to arbitrage. Underreaction fits because the passage of time is less salient than explicit news, and people underreact to less vivid information (p.2).

**Example 2 (real world, the strategy).** An investor buys targets only in event weeks 12 to 38 (high hazard) and not in weeks 1 to 10 or 40 to 45 (low hazard) (p.27). That strategy earns a much higher alpha, as the table below shows.
:::

:::: formal {#gs-formal src="slides/ABF 2 - Corporate Finance - M&A.pdf:57,58; readings/S2-3 Giglio & Shue (2014) - No news is news.pdf:3,4"}
1. [definition] $h(t)$ and $w(t)$ are the true completion and withdrawal hazards. $\hat h(t)$ and $\hat w(t)$ are the market's beliefs. $P_C$ is the price if the deal completes, $P_0(t)$ the price if it is withdrawn, and $\hat P(t)$ the current price.
2. [assumption] Investors underreact to the passage of time: they act as if the completion hazard were flatter than it is (the paper's estimated beliefs vary about 40% less than the true hazard, p.4).
3. [economics] The expected return is $$E[ret_t]=r\,dt+\left(\frac{P_C}{\hat P(t)}-1\right)[h(t)-\hat h(t)]+\left(\frac{P_0(t)}{\hat P(t)}-1\right)[w(t)-\hat w(t)]$$ with $r\,dt$ the risk-free return over the interval.
4. [economics] The first bracket is positive (completion is a gain) and the second is negative (withdrawal is a loss). When the true completion hazard exceeds the belief, $h>\hat h$, the first term is a positive surprise. When it is below, the term is negative. So mean returns are high when hazards are high and low when they are low. If beliefs were right, both gaps would be zero and returns would be constant.
::::

::: visual {#gs-vis src="slides/ABF 2 - Corporate Finance - M&A.pdf:59,60; readings/S2-3 Giglio & Shue (2014) - No news is news.pdf:5,28"}
Fama-French alphas (the abnormal return left after adjusting for exposure to three standard risk factors) for the paper's strategies, from Table 3 panel A. The slide labels these "weekly", but the paper reports them per calendar month (see Limits).

| Strategy | Alpha | Test |
|---|---|---|
| Low hazard 1 (weeks 1-10) | 0.0027 | |
| High hazard (weeks 12-38) | 0.0105 | high > low, p = 0.0004 |
| Low hazard 2 (weeks 40-45) | 0.0039 | |
| Buy-and-hold | 0.0071 | |

Fama-French betas do not differ between the high-hazard and low-hazard strategies (p-values 0.19, 0.84, 0.70 on slide 60).
:::

:::: worked {#gs-work source=general}
**Worked example (exam-style, not a past exam; fictional numbers).** A target trades at USD 25 after a USD 30 bid (withdrawal price USD 20). The market believes the weekly completion hazard is 4% and the withdrawal hazard 1%. In the peak weeks the true completion hazard is 6% and the withdrawal hazard is 1%. What is the expected excess return per week over the risk-free rate, and what does it show?

1. Use the formula in the formal block. The withdrawal term is zero because $w=\hat w$.
2. The completion term is $(30/25-1)(0.06-0.04)=0.2\times0.02=0.004$.
3. **Conclusion:** about 0.4% (40 bp) per week above the risk-free rate, from the market underestimating the completion chance, not from risk. Early in the deal, if the true hazard is below the belief, the same formula gives a negative premium.

::: why Why would a hazard rate predicting returns be surprising in a rational market?
Because anyone can estimate the hazard from past deals, a rational price would already include it, leaving only risk compensation.
:::
::::

:::: worked {#gs-mock src="slides/ABF 2 - Corporate Finance - M&A.pdf:55,59,60,61,62,63; readings/S2-3 Giglio & Shue (2014) - No news is news.pdf:3,4,5,6,27"}
**Mock-style practice question (written for this app, not from a real exam).** "No news is news. a) What do Giglio and Shue find about the completion of mergers over time and about returns to targets? (3 points) b) Describe their trading strategy and the evidence that risk does not explain its returns. What does the paper say limits the arbitrage? (4 points) c) Why would investors underreact to the passage of time? (2 points)"

**a)** The completion hazard is hump-shaped (rising from about zero, peaking around week 25 and falling towards one year), while the withdrawal hazard is roughly flat. So time itself is informative. Returns to targets follow the hazard instead of staying constant: just above 20 bp per week early and above 40 bp per week in weeks 20 to 30.

**b)** Buy targets only in the high-hazard weeks 12 to 38. This earns a Fama-French alpha of 0.0105 against 0.0027 and 0.0039 in the low-hazard weeks (high > low, p = 0.0004). Fama-French betas do not differ between strategies (p-values 0.19, 0.84, 0.70), and risk exposures do not vary over the event period. Frictions do not explain it either, since they concentrate in the first two weeks. Limits to arbitrage: alphas are larger for small targets, low-liquidity stocks and the earlier sample, and transaction costs reduce them. Note the alphas are per month, not per week (about 72 bp per month, 8.6% a year).

**c)** The passage of time is less salient than explicit news, and people underreact to less vivid information. They act as if the completion hazard were flatter than it is (beliefs vary about 40% less than the true hazard).

::: why Why does flat beliefs about the hazard produce return predictability?
The expected return depends on the gap between the true and the believed hazard. When the true completion hazard is above the belief, the market is on average pleasantly surprised and returns are high. When it is below, returns are low.
:::
::::

::: breaks {#gs-breaks src="slides/ABF 2 - Corporate Finance - M&A.pdf:53,59,60,61,62,63; readings/S2-3 Giglio & Shue (2014) - No news is news.pdf:5,6,28,37"}
- **Risk does not explain it.** The betas on the Fama-French factors, downside risk, and idiosyncratic risk do not vary significantly over the event life (slide 61, paper pp.5-6).
- **Frictions do not explain it.** Variation in liquidity and asymmetric information is concentrated in the first two weeks after announcement, but returns vary over months. The last-trading-day effect cannot produce the pattern (p.5).
- **Limits to arbitrage.** Alphas of the high-hazard strategy are larger for small targets, low-volume or low-turnover stocks, wide bid-ask spreads, and the earlier sample. After transaction costs and position limits the alphas move toward zero, though the high-low difference remains significant (pp.6, 37). So retail investors cause the mispricing and professionals cannot fully remove it.
- **Limits (units).** The slides label the alphas weekly (0.0105, 0.0027, 0.0039, 0.0071), but the paper says they are per month: high hazard 105 bp, low hazard 33 bp on average, buy-and-hold 71 bp, a difference of about 72 bp per month, or about 8.6% a year (pp.5, 27). This reconciles the "72 bps per month" on slide 63. The per-week numbers in the paper are the 20 and 40 bp average returns. Use "per month" for the alphas.
:::

::: connections {#gs-conn src="slides/ABF 2 - Corporate Finance - M&A.pdf:54,63,65"}
This is an asset-pricing paper filed under the M&A session. It combines the underreaction idea with [[arbitrage|arbitrage]] limits from the first lecture: the mispricing persists because trading on it is costly. Slide 65 gives its practical conclusion: you can profit by trading on variation in completion hazard rates after announcement. Common mistakes: saying the hazard peak is "news" (it is information in the passage of time, with no announcement), and blaming risk, which the betas reject.
:::

:::: check {#gs-chk}
1. Why does a rise in the true completion hazard above the market's belief imply a positive excess return?

::: answer
The completion term, $(P_C/\hat P-1)(h-\hat h)$, is positive when $h>\hat h$: the market underestimates the chance of the good outcome, so on average it is pleasantly surprised.
:::

2. If the true completion hazard were flat over event time, would returns still depend on event week, and why?

::: answer
No. Beliefs of a flat hazard would then be right, so $h-\hat h=0$ and the model gives constant returns. The predictability comes from the hump.
:::
::::

::: exam {#gs-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; lecture 2's mock question was Q2 on Rhodes-Kropf et al., so this paper is more likely to be a part of a question or a slide topic. Be ready for (a) the hump-shaped hazard and return predictability, (b) the high-hazard strategy, why risk and frictions fail, and the limits to arbitrage, (c) why investors underreact to the passage of time. Closed book: know the hump shape, the high against low hazard alphas, and the 72 bp per month figure.
:::

::: summary {#gs-sum}
After a merger announcement, the completion hazard is hump-shaped and the withdrawal hazard flat, so time is informative. Returns follow the hazard instead of staying constant, because investors underreact to the passage of time. A strategy that invests in high-hazard weeks earns an alpha of 105 bp per month against 33 bp for the low-hazard weeks, a difference of about 72 bp, which risk and frictions do not explain. Limits to arbitrage keep it from disappearing.
:::
