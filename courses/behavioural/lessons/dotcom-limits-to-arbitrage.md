---
concept: bf:dotcom-limits-to-arbitrage
title: "The dot-com bubble and limits to arbitrage: name changes, short-sale constraints and IPO lockups"
est_minutes: 12
revised: 2026-12-06
revision_note: "Expanded to a full lesson: worked answer to mock exam Q4b, connections, a perturbation check."
---
:::: pretest {#dc-pre}
A firm announces it is changing its name to "something.com" with no change in its business. What would you expect its share price to do, and why might nobody trade against it?

::: answer
Rationally nothing; the paper evidence shows a large rise. Arbitrageurs may not step in because of the limits to arbitrage from lecture 1.
:::
::::

::: intuition {#dc-int src="slides/ABF 4 - Financial Bubbles.pdf:31,32,33,34,35,36; readings/S4-2 Griffin, Harris, Shu & Topaloglu (2011) - Who drove and burst the tech bubble.pdf:3"}
**The episode.** Internet stocks rose far more than the S&P 500 and the Nasdaq, then crashed (slide 31). A striking sign of [[mispricing|mispricing]]: Cooper, Dimitrov & Rau (2001) find that 147 small firms changed their names to "dotcom" in 1998-99, with a 10-day [[car|cumulative abnormal return]] (CAR) of 74% around the announcement (slide 32). A name is not a [[fundamental-value|fundamental]] change, so this is a large [[abnormal-return|abnormal return]] with no news about cash flows.

**Where were the arbitrageurs?** Slide 33 lists the [[arbitrage|arbitrage]] obstacles from lecture 1: [[fundamental-risk|fundamental risk]]; [[noise-trader-risk|noise trader risk]] (the "zealots" problem: the mispricing can widen before it closes); and frictions such as transaction costs, limited share supply and [[short-sales-constraints|short-sales constraints]]. A further possibility is that arbitrageurs choose to ride the [[bubble|bubble]].

**Ofek & Richardson (2003)** (slide 34). Many retail investors held Internet stocks, a source of noise. Short-sale constraints were much higher in the run-up. And [[ipo-lockup|IPO lockup]] expiry (insiders cannot sell for 90 to 180 days after the IPO) raised share supply and contributed to the burst (slides 35-36).

**The contested point.** Griffin et al. (2011, p.3) find "little evidence that new supply of shares through lockup expirations drives price reversals in March 2000 or around individual stock peaks", contrary to Ofek & Richardson. They find instead that institutions pulled out from mid-March 2000 while individuals kept buying. Both sides are published results. The slides present the lockup story, the later paper contradicts it for the March 2000 reversal, and the course's other view (rational speculators riding the bubble) fits the latter, so treat the lockup channel as a contributor at most, not the established cause.

**Numeric illustration (from the slides).** VA Linux, December 1999, opened at USD 30 and closed the first day at USD 239; that is 239 / 30 ≈ 8 times the opening price in one day, with no change in cash flows.
:::

:::: worked {#dc-work src="slides/ABF 4 - Financial Bubbles.pdf:7,8,20,29,31,32,33,34,35,36,50; readings/S4-2 Griffin, Harris, Shu & Topaloglu (2011) - Who drove and burst the tech bubble.pdf:2,3"}
**Mock-style practice question (written for this app, not from a real exam).** "a) Using the dot-com bubble, describe how a bubble can arise and burst. (3 points) b) Why did arbitrageurs not stop it? (3 points) c) Explain the debate on the role of IPO lockup expiries in the burst. (2 points)"

These are model answers built from the slides and Griffin et al.

**a)** New technology brought new uncertainty about future cash flows and new liquidity, the conditions in which bubbles arise (slides 20, 29). Internet stocks rose far more than the S&P 500 and Nasdaq (slide 31); VA Linux was worth USD 9.5 billion with 179 employees, and 147 firms adding "dotcom" to their names earned a 74% CAR with no change in fundamentals (slides 7, 32). Institutions made 63.6% of active tech purchases in the run-up, and IPOs and insider sales raised share supply, so rational speculators rode the bubble expecting momentum traders to buy higher (slides 37, 41; GHST p.2). It burst in March 2000 when institutions, above all hedge funds, sold together while individuals kept buying; a bubble ends only with coordinated selling (slide 50).

**b)** Arbitrage faces limits (slide 33). Fundamental risk: the true value is uncertain. Noise trader risk: zealots can push prices further from value before they fall, so a short seller may be forced out first. Frictions: transaction costs, limited share supply and short-sale constraints, which Ofek & Richardson find much higher in the run-up. Many retail investors in Internet stocks added noise. Finally arbitrageurs may choose to ride the bubble, since selling alone does not end it.

**c)** Ofek & Richardson (2003): insiders could not sell for 90 to 180 days after the IPO, so lockup expiry raised share supply and contributed to the burst (slides 34-36). Griffin et al. (2011) find "little evidence" that lockup expirations drive reversals in March 2000 or around individual stock peaks; they point to institutional selling instead (GHST p.3). Both are published results, so present both and treat lockups as a possible contributor, not the established cause.

::: why Why does noise trader risk limit arbitrage?
The mispricing can widen before it closes, so an arbitrageur with a short horizon or limited capital can suffer losses and be forced to close the position.
:::
::::

::: connections {#dc-conn src="slides/ABF 4 - Financial Bubbles.pdf:33,37,40,44,49,50; readings/S4-2 Griffin, Harris, Shu & Topaloglu (2011) - Who drove and burst the tech bubble.pdf:3"}
The mechanism of the burst, who sold and who bought, is the Griffin et al. evidence of lecture 4, and lecture 6 revisits institutions as active, not always rational, investors. Limits to arbitrage come from lecture 1. Common mistakes: blaming individual investors for the run-up (institutions bought about two thirds of tech purchases; the press wrongly blamed individuals, slide 49), and presenting the lockup story as settled.
:::

:::: check {#dc-chk}
1. Give two reasons arbitrageurs may not have corrected Internet stock prices.

::: answer
Any two of: noise trader risk (mispricing can worsen), short-sale constraints and limited supply, fundamental risk, or choosing to ride the bubble.
:::

2. Suppose lockup expiries had caused the March 2000 reversal. What would Griffin et al. have found around the peaks, and what do they find?

::: answer
Price reversals around lockup expiries. They find little evidence of this.
:::

3. Perturbation: if short-sale constraints were removed in the run-up, would that guarantee arbitrage ends the bubble? Why?

::: answer
No. Noise trader risk and fundamental risk remain, and rational speculators may ride the bubble; the slides say only a coordinated selling effort ends it.
:::
::::

::: exam {#dc-exam}
Mock exam Q4b (signal bf-s01, 2 points, exams/mock_exam.pdf p1) asks how bubbles arise and burst with recent examples; the dot-com episode is the lecture's main one. Likely as a short "why did arbitrage fail?" question: name the limits and present the lockup debate with both sides.
:::

::: summary {#dc-sum}
Internet prices and the 74% name-change CAR show large mispricing. Limits to arbitrage, especially noise trader risk and short-sale constraints, help explain why it persisted. Lockup expiry is proposed as a cause of the burst by Ofek & Richardson but disputed by Griffin et al.
:::
