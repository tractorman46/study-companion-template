---
concept: bf:lamont-thaler-2003
title: "Lamont & Thaler (2003): negative stubs in tech carve-outs (3Com/Palm)"
est_minutes: 12
revised: 2026-12-11
revision_note: "Added a mock-style (a)/(b)/(c) worked question on negative stubs and limits to arbitrage; exam block cites the mock pattern."
---
:::: pretest {#lt-pre}
A parent company owns 95% of a subsidiary that will be handed to the parent's shareholders. Can the parent's share price be below the value of the subsidiary shares it will deliver?

::: answer
It should not be, because the parent also owns other assets and equity cannot be worth less than zero. The paper shows it happened anyway, and why it was not a free lunch.
:::
::::

::: intuition {#lt-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:15,16,18,19,20,26; readings/S1-2 Lamont & Thaler (2003) - Can the market add and subtract.pdf:1,4,5,6" source=general}
**Question and setting.** Lamont and Thaler ask whether the law of one price holds for identical assets. They study equity carve-outs, where a parent sells a small stake in a subsidiary to the public in an IPO and has announced a [[spin-off|spin-off]] of the rest. A [[equity-carve-out|carve-out]] (partial IPO) leaves the parent holding most of the shares. The sample (1998-2000) contains six cases. The famous one is 3Com/Palm: on 2 March 2000 3Com sold 5% of Palm, and 3Com holders were to receive 1.525 Palm shares per 3Com share.

**Why it matters.** A 3Com share is a claim on 1.525 Palm shares plus 3Com's other assets, so it must trade at no less than 1.525 times the Palm price. On the first day, Palm closed at USD 95.06 while 3Com fell to USD 81.81, instead of rising to at least about USD 145. The market valued 3Com's non-Palm business at a large negative number. This challenges the efficient market claim that price equals fundamental value.

**Main results.** All six cases had negative stubs, in five for at least two months. For 3Com/Palm the minimum was USD -63.16 per 3Com share (-0.77 of the parent's price), and investors worth USD 2.5 billion chose Palm over the cheaper route through 3Com. A strategy of buying the parent and shorting the subsidiary returned 30-33% more than the subsidiary over the period, with a Sharpe ratio of about 0.70 per month against 0.12 for the market. Stubs turned positive only when the IRS approved the spin-off and the distribution date came near.

**Mechanism.** Almost no risk is left: the cash flows are the same, and the distribution date fixes convergence, so [[fundamental-risk|fundamental risk]] and [[noise-trader-risk|noise trader risk]] are small. What blocks the trade is [[short-sales-constraints|short-sales constraints]]: the authors say two things are necessary, trading costs and investors willing to hold overpriced shares. Short interest (shares sold short as a share of shares outstanding) was 3.7% for parents but 19.1% for subsidiaries in the first month, rising to an average peak of 79.5% (147.6% for Palm). Because lendable shares were scarce, supply could not meet demand. The paper reports a borrowing cost of 35% a year for Palm in July 2000.
:::

:::: formal {#lt-formal src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:17,23"}
1. [definition] The stub is the implied value of the parent's other assets, as a share of the parent price: $s_0 = (P^P_0 - xP^S_0)/P^P_0$. Here $x$ is the number of subsidiary shares per parent share, $P^P_0$ the parent price, $P^S_0$ the subsidiary price.
2. [economics] Equity cannot be worth less than zero and the parent keeps other assets, so $s_0$ should lie strictly between 0 and 1. A negative $s_0$ is a violation of the law of one price.
3. [identity] [[put-call-parity|Put-call parity]] without frictions is $c + Ke^{-rT} = p + S_0$, where $c$ is the [[call-option|call]] price, $p$ the put price, $S_0$ the share price and $K$ the [[strike-price|strike price]]. Rearranging gives $-S_0 = p - c - Ke^{-rT}$: buying a put, selling a call and borrowing the present value of the strike builds a synthetic short.
4. [economics] The synthetic short is a way to short without borrowing the share. If it costs less than the real thing, shorting the real share is expensive.
::::

:::: worked {#lt-work src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:17,24" source=general}
**Worked example (exam-style, not a past exam).** Using the prices in the options table (Palm USD 55.25, 3Com USD 69, x = 1.525), compute the stub and explain why it is not an exploitable arbitrage.

1. Stub in dollars per 3Com share: $69 - 1.525 \times 55.25 = 69 - 84.26 = -15.26$.
2. A negative stub says the market values 3Com's other assets below zero. An arbitrageur would buy 3Com and short 1.525 Palm shares.
3. That requires borrowing Palm shares, which was scarce and costly. The options table shows puts about twice as expensive as calls, and the synthetic short worth 14% to 29% less than the actual share (39.12 for November against 55.25).
4. **Conclusion:** the pricing violates the law of one price, but shorting costs eat the profit, so it is mispricing, not an exploitable arbitrage.

::: why Why do puts costing more than calls signal expensive shorting?
Buyers of puts are really buying a way to short, so when direct shorting is hard, put prices are bid up above what put-call parity implies.
:::
::::

:::: worked {#lt-mock src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:17,24,26; readings/S1-2 Lamont & Thaler (2003) - Can the market add and subtract.pdf:4,5,6,39,40"}
**Mock-style practice question (written for this app, not from a real exam).** "Carve-outs. a) What do Lamont and Thaler (2003) find about the prices of 3Com and Palm? (2 points) b) Explain the stub and how the authors use short interest and options to show that the mispricing could not be traded away. Name one weakness of the evidence. (4 points) c) Why did the mispricing persist? (2 points)"

**a)** The law of one price failed. On the first day Palm closed at USD 95.06 while 3Com fell to USD 81.81, when it should have been at least about USD 145. The stub was negative (minimum -0.77 of the parent price, USD -63.16 per 3Com share), as in all six carve-outs, so the market valued 3Com's other assets below zero.

**b)** The stub is $s_0=(P^P_0-xP^S_0)/P^P_0$, the implied value of the parent's other assets, which should lie between 0 and 1. Short interest was 3.7% for parents but 19.1% for subsidiaries in the first month, rising to an average peak of 79.5%, and the paper reports a borrowing cost of 35% a year for Palm. Puts cost about twice as much as calls and the synthetic short was 14% to 29% cheaper than the actual share, which also points to expensive shorting. Weakness: only six cases with an unusual setup (a spin-off with a fixed date).

**c)** [[short-sales-constraints|Short-sales constraints]]: lendable Palm shares were scarce and costly, so arbitrageurs could not short the subsidiary at scale. Optimists, mostly high-turnover individual investors, set the price until the spin-off became close and approved.

::: why Why does the lack of fundamental risk make this such a clean case of limits to arbitrage?
The cash flows are the same and the distribution date fixes convergence, so [[fundamental-risk|fundamental risk]] and [[noise-trader-risk|noise trader risk]] are small. What remains is the cost and availability of shorting, so persistence can only come from the constraint.
:::
::::

::: breaks {#lt-breaks src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:25,26; readings/S1-2 Lamont & Thaler (2003) - Can the market add and subtract.pdf:36,38,39,40"}
- **Liquidity is not the explanation.** Bid-ask spreads are similar (parents 0.43, subsidiaries 0.47).
- **Institutions are not the story.** Subsidiaries had higher daily turnover (37.80 vs 6.56) and lower institutional ownership (45.20% vs 60.12%), so most owners are individuals who trade often. High turnover and retail ownership also slow share lending.
- **Limitation (our critique, not the paper's alone).** Six cases with an unusual setup (a spin-off with a fixed date) are a tiny part of the market. The paper replies that if mispricing occurs even where arbitrage is this easy, it is more likely elsewhere.
:::

::: connections {#lt-conn src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:26; readings/S1-2 Lamont & Thaler (2003) - Can the market add and subtract.pdf:39,40; slides/ABF 4 - Financial Bubbles.pdf:48; readings/S4-2 Griffin, Harris, Shu & Topaloglu (2011) - Who drove and burst the tech bubble.pdf:3"}
The paper's conclusion is that the "no free lunch" part of market efficiency survives but "price equals intrinsic value" does not: limits to arbitrage allow market segmentation, with optimists setting the price. It recurs as the model case of mispricing in later sessions. In lecture 4, Griffin et al. (2011) find that institutional investors were net buyers of these six overpriced carve-outs (paper p.3, slide p.48): sophisticated money sometimes buys into mispricing. Common mistake: calling the negative stubs an arbitrage you could trade. The paper says explicitly they are not exploitable.
:::

:::: check {#lt-chk}
1. Why is 3Com's price bounded below by 1.525 times Palm's?

::: answer
A 3Com share gives a claim on 1.525 Palm shares plus other assets whose value cannot be negative.
:::

2. What would change if Palm shares were easy and cheap to borrow?

::: answer
Arbitrageurs would short Palm and buy 3Com, pushing the stub up toward zero, as happened when more shares were shorted over time.
:::
::::

::: exam {#lt-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; for lecture 1 it was Q1 on myopic loss aversion (Benartzi and Thaler 1995), so any lecture 1 paper, including this one, can be the one asked, in the same "what is it / how does it help us understand / is it reliable" pattern. Be ready for (a) the main finding (negative stubs, 3Com/Palm numbers), (b) the stub formula and the evidence (short interest, put-call parity) with one critique, (c) why the mispricing persisted (short-sales constraints). Closed book, short open questions (L1 p5).
:::

::: summary {#lt-sum}
In six tech carve-outs, the parent traded below the value of the subsidiary shares it would deliver, giving negative stubs (3Com/Palm: -0.77 of the parent price). Arbitrageurs could not exploit this because shorting the subsidiary was expensive or impossible, shown by short interest and put-call parity violations. The subsidiaries were held by high-turnover, mostly individual investors. The result shows that limits to arbitrage can keep prices wrong for months.
:::
