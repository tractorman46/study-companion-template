---
concept: bf:lottery-underdiversification
title: "Risk seeking in single stocks: probability weighting and lottery-like underdiversification (Polkovnichenko; Dimmock et al.)"
est_minutes: 5
---
:::: pretest {#lud-pre}
A household holds a broad mutual fund and, next to it, three single stocks. Is this one risk attitude or two?

::: answer
It looks like two: risk aversion (the fund) and risk seeking (the stocks). Expected utility struggles with this; probability weighting explains it.
:::
::::

::: intuition {#lud-int src="slides/ABF 5 - Individual Investors.pdf:12,13,14,16,17,19"}
**Facts** (Polkovnichenko 2005, Survey of Consumer Finances 1983-2001, p13). Households hold diversified mutual funds and also undiversified stock portfolios (median 2-3 firms; about 80% hold at most 5 stocks). 10-16% of households with liquid wealth above USD 10,000 hold no equities, and direct equity falls with risk aversion, so investors do recognise idiosyncratic risk.

**Why expected utility fails** (p14). It predicts positive equity demand whenever the expected excess return is positive (the "participation principle"), and convex utility predicts extreme plunging, 100% in single stocks, not mixtures. The alternative is [[rank-dependent-utility|rank-dependent utility]]: rank outcomes best to worst and apply non-linear decision weights. Inverse-S [[probability-weighting|probability weighting]] (lecture 1) overweights small right-tail probabilities, giving risk seeking over a "shot at riches" in single stocks, with risk aversion over losses keeping funds attractive. First-order risk aversion ([[loss-aversion|loss aversion]]) gives zero-equity portfolios.

**Real-world evidence** (Dimmock et al. 2021, p16-17, 19). An incentivised survey (N = 2,670) elicits [[certainty-equivalent|certainty equivalents]] at winning probabilities p from 5% to 88%. Percentage risk premium = (expected value - certainty equivalent) / expected value: negative at low p (risk seeking), positive at high p (risk aversion). One SD more inverse-S raises the equity share held in individual stocks by 10.3 percentage points, 10.3/45 = 22.9%, about 23% of the 45% mean. Investors seem aware of the risk and load up on it to "get ahead", the lottery principle of a small chance of a large gain (p19).
:::

:::: worked {#lud-work src="slides/ABF 5 - Individual Investors.pdf:16"}
**Worked example (fictional numbers).** A lottery pays USD 100 with probability 5%, expected value USD 5. A person states a certainty equivalent of USD 8.

1. Risk premium = (5 - 8)/5 = **-60%**: they would give up a sure USD 8 for a ticket worth USD 5, so they are risk seeking.
2. A second lottery pays USD 100 with probability 88%, expected value USD 88. The person's certainty equivalent is USD 70.
3. Risk premium = (88 - 70)/88 = **20.5%**: they accept less than the expected value, so they are risk averse.

**Conclusion:** negative at low p and positive at high p is the inverse-S pattern. One person can be risk seeking in single stocks and risk averse in funds.
::::

:::: check {#lud-chk}
1. Why does expected utility fail to explain households with both funds and a few stocks?

::: answer
It predicts equity demand whenever the expected excess return is positive, and convex utility predicts plunging into single stocks, not a mix (p14).
:::

2. In the example, the 5% lottery's certainty equivalent falls to USD 3. What happens to the sign of the risk premium?

::: answer
(5 - 3)/5 = +40%: positive, so risk aversion. Risk seeking at low p needs a certainty equivalent above the expected value.
:::
::::

::: exam {#lud-exam}
Short open question: explain why one investor holds funds and single stocks, using probability weighting. Know the premium formula and the direction of each sign.
:::

::: summary {#lud-sum}
Households combine diversified funds with concentrated stock holdings, which expected utility cannot explain. Inverse-S probability weighting gives risk seeking at low probabilities and risk aversion at high ones. Dimmock et al. find one SD more inverse-S raises the single-stock share by 10.3 points, about 23% of the mean.
:::
