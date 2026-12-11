---
concept: bf:bubble-definition-fundamentals
title: "What a bubble is: famous episodes, fundamentals of goods vs assets, and today's candidates"
est_minutes: 12
revised: 2026-12-06
revision_note: "Expanded to a full lesson: worked answer to mock exam Q4a-b, connections, a perturbation check."
---
:::: pretest {#bdf-pre}
A stock's price triples in a year. Is that a bubble?

::: answer
Not necessarily. A [[bubble|bubble]] needs prices to rise above [[fundamental-value|fundamental value]], not just to rise. If the price tripled because expected cash flows tripled, it reflects news. The hard part is knowing the fundamental value.
:::
::::

::: intuition {#bdf-int src="slides/ABF 4 - Financial Bubbles.pdf:2,3,4,5,6,7,8,9,11,66,67,68,69,70,71,72,73"}
**Definition (p2).** A financial bubble is a prolonged period of prices rising above fundamental value (a boom), followed by a sharp decline (a bust). It is [[mispricing|mispricing]] in the form of overpricing. The reverse, underpricing, also occurs, often during reversals.

**Four episodes (pp3-8).** Tulip mania in the 17th-century Netherlands combined demand (rarity, novelty, status) with speculation, the hope of reselling higher: the [[resale-option|resale option]]. The South Sea Company in the 18th century rested on exaggerated profit expectations from trade with South America. Japanese land in 1991 was worth USD 20 trillion, 20% of world wealth and twice the value of the world equity market. In the dot-com boom, VA Linux's IPO in December 1999 opened at USD 30, traded as high as USD 320 and closed at USD 239.

**Example 1 (numeric).** VA Linux was worth USD 9.5 billion with 179 employees, which is 9,500 / 179 ≈ USD 53.1 million of market value per employee. Justifying that needs [[present-value|discounted]] future cash flows of that size per employee.

**Fundamentals differ by asset (p9).** For goods such as tulips or housing, value reflects consumption utility, price elasticity of demand, production or replacement cost, supply constraints and depreciation. For financial assets such as South Sea shares or dot-com stocks, it is discounted expected future cash flows.

**Example 2 (real world, pp66-72).** The slides ask the same question of today's candidates: is the S&P 500 a bubble (compare it with the real economy: directionally consistent, but is the magnitude?), and what is the fundamental value of bitcoin or ethereum, which Shiller calls "another example of faddish human behavior"? Mark Cuban's remark that "everything's a meme stock now" points to price swings (such as -18%) on tiny earnings misses. The conclusion (p73) is to be cautious about inferring a healthy economy from a rising market, and to look at real macro variables.

**Why identification is hard (p11, p68).** The theory says price equals fundamental value and moves on news, so a move that reflects news is not a bubble. Because fundamentals must be estimated, small changes in assumptions matter: with the slide-68 check P/E = p / (r_e - g), a payout ratio p = 0.5 (fictional) gives P/E = 12.5 at r_e = 8%, g = 4% but 50.0 at r_e = 7%, g = 6%. That is why experiments with a known fundamental value (lecture 4, next lesson) are used.
:::

:::: worked {#bdf-work src="exams/mock_exam.pdf:1; slides/ABF 4 - Financial Bubbles.pdf:2,3,4,5,6,7,8,9,11,12,14,15,16,17,20,21,23,26,27,29,31,34,50,53,54,66,69,70,71,72; readings/S4-3 Cheng, Raina & Xiong (2014) - Wall Street and the housing bubble.pdf:5"}
**Mock exam Q4 a-b (4 of 7 points).** "a) What is a financial bubble? Describe the shape of the possible price patterns. (2 points) b) Describe how financial bubbles can arise and burst, providing some examples from both old and recent history. (2 points)" Part c) is answered in the lesson on why traders speculate.

No official answers exist, so these are model answers built from the slides and papers.

**a)** A financial bubble is a prolonged period in which the price rises above fundamental value (a boom), followed by a sharp decline (a bust); it is overpricing (slide 2). Fundamental value is the discounted expected cash flows for a financial asset, and consumption value and cost for a good (slide 9). The shape is a run-up above fundamentals, a peak, then a fast collapse. In the experimental market (slides 14-17) the inexperienced group's price starts far below the fundamental value (about 75 against 360 cents), rises to about 330 around periods 9-10 when fundamental value is only about 170-150, then crashes to about 35 by period 15. Internet stocks looked alike: a far larger rise than the Nasdaq, then a crash (slide 31). Two other patterns exist: a market that stays close to the declining fundamental value (the twice-experienced group), and underpricing, which often occurs during reversals (slide 2).

**b)** Bubbles arise when high demand and the hope of reselling at a higher price (the resale option) push prices above value. Old examples: tulip mania in the 17th-century Netherlands (rarity, novelty, status, resale), the South Sea Company in the 18th century (exaggerated profit expectations from South American trade), and Japanese land in 1991 (USD 20 trillion, twice the world equity market). Recent examples: the dot-com boom (VA Linux, USD 9.5 billion with 179 employees, and 147 firms adding "dotcom" to their names for a 74% CAR) and the US housing bubble of 2004-2006 (Los Angeles +170% 2000-2006, then -40%). New technology brings new uncertainty and liquidity (slides 20, 29), and momentum traders chase the price up (slide 23). Rational speculators can also ride the bubble, and Wall Street housing agents bought more homes in the boom (CRX). Bubbles burst because the resale option loses value as the horizon shrinks and traders become jittery (slide 21), and because sophisticated investors sell together: institutions sold tech from March 2000 while individuals kept buying (slide 50). Ofek & Richardson add lockup expiries as a contributor, which Griffin et al. dispute. Candidates today: the S&P 500, meme stocks, bitcoin and ethereum (slides 66-72), where fundamentals are hard to pin down.

::: why Why does the fundamental value fall by 24 cents each period in the experiment?
The expected dividend is 0.24 and one fewer payment remains each period, so 15 periods give 0.24 x 15 = 3.60, then 3.36, and so on (slide 12).
:::
::::

::: connections {#bdf-conn src="slides/ABF 4 - Financial Bubbles.pdf:11,18,26,29,37,50,54,73"}
The experiments (lecture 4, next lessons) use a known fundamental value to get around the problem that real fundamentals are unobservable. The speculation lesson explains why bubbles form and what moderates them; the dot-com lesson covers who traded and why arbitrageurs did not stop it; the papers by Hussam, Porter & Smith, Griffin et al. and Cheng, Raina & Xiong are the lecture's evidence. Common mistakes: calling any big price rise or fall a bubble (it must be above fundamental value), and describing only the boom (the sharp bust is part of the definition).
:::

:::: check {#bdf-chk}
1. Why is "the price fell 40%" not by itself proof there was a bubble?

::: answer
A bubble requires prices above fundamental value. A fall can also reflect bad news about fundamentals, and fundamentals are hard to estimate.
:::

2. Perturbation: in the slide-68 check with p = 0.5, r_e = 8% and g = 4%, what happens to the justified P/E if growth is 5% instead, and what does that say about spotting bubbles?

::: answer
P/E = 0.5 / 0.03 = 16.7 against 12.5, a third higher from one point of growth. A price that looks "too high" may be justified by slightly different assumptions, so identifying a bubble is hard.
:::
::::

::: exam {#bdf-exam}
Mock exam Q4a-b (signal bf-s01, 2 + 2 points, exams/mock_exam.pdf p1): define a bubble and describe its price patterns, then how bubbles arise and burst with old and recent examples. Also likely: why fundamental value is hard to pin down, and the caveats of the P/E check (slide 68 prompt).
:::

::: summary {#bdf-sum}
A bubble is a prolonged rise above fundamental value followed by a sharp fall. For goods fundamentals come from use and cost, for financial assets from discounted expected cash flows. Small changes in growth or discount-rate assumptions shift justified P/E ratios a lot, so identifying a bubble is hard.
:::
