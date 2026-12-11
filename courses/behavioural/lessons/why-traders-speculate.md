---
concept: bf:why-traders-speculate
title: "Why traders bubble: the greater-fool resale option, confusion about fundamentals, and momentum traders"
est_minutes: 12
revised: 2026-12-06
revision_note: "Expanded to a full lesson: worked answer to mock exam Q4c, connections, a perturbation check."
---
:::: pretest {#wts-pre}
If every trader in a lab market can compute the fundamental value, why might prices still rise above it?

::: answer
Because a trader may buy an overpriced asset expecting to resell it to someone else at a higher price, or may not trust that others value it correctly. The lesson covers these and a third force, momentum.
:::
::::

::: intuition {#wts-int src="slides/ABF 4 - Financial Bubbles.pdf:12,18,19,20,21,22,23,24,26,27,29; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:4,14"}
**Where bubbles arise more easily (p20).** The slides list quantitative easing, more uncertain valuations and IPOs with a small float, as in the late-1990s IPO market. Why uncertain valuations? It is harder to anchor on a [[fundamental-value|fundamental value]], so there is more room for disagreement and for [[momentum-trader|momentum traders]] to move prices. Traders speculate because of uncertainty about investor behaviour or about fundamentals.

**Explanation 1: greater fool (p21).** A trader buys expecting to resell to a [[greater-fool|greater fool]] at a higher price. That is the [[resale-option|resale option]]. As the horizon shrinks, fewer future buyers remain, so the option loses value. Why jittery? Because its value is fragile, traders become sensitive to news and prices eventually fall. **Example (fictional).** In the 15-period market the value in period 12 is 24 × 4 = 96 cents. A trader who pays 150 is betting she can resell above 150 before the end; with only three periods left, few buyers remain, so a small piece of bad news can trigger a rush to sell. Cheung et al. (2012) induced common knowledge of rationality through training and got fewer, smaller bubbles.

**Explanation 2: confusion (p22).** Subjects may be unable to compute fundamental value. Kirchler et al. (2012) use a flat fundamental value with zero expected dividends. Lei and Vesely (2009) find that training on computing value seems enough to remove bubbles. Cheung et al. (2012) find that bubbles return when subjects are trained but do not know others were trained. So first-order beliefs (am I confused?) and [[second-order-beliefs|second-order beliefs]] (do I think others are confused?) both matter.

**Speculation is not the whole story (paper p.4).** Lei, Noussair and Plott (2001) forbid resale and bubbles survive, so confusion, not only speculation, matters.

**Momentum (p23).** In the Caginalp et al. (2000) model, value investors buy when price P is below value V and sell when above; momentum investors buy when the price is rising and sell when it is falling. This is [[extrapolation|extrapolation]] of past price changes, as in lecture 1. Setting the initial price near fundamentals dampens the bubble, because there is less early upward momentum to feed on. The implication for IPOs is that initial undervaluation can lead to a greater bubble.

**Experience and its limit (pp24-29; HPS p.14).** Taking part three times in the same experiment and group removes the bubble. Experience reduces confusion, and experiencing a crash reveals that others are rational. But Hussam, Porter & Smith show that this holds only in a stationary environment: with regrouped participants, more cash and fewer shares (liquidity), and a higher dividend variance (715 rising to 1,966, quoted as given), the bubble reignites even among experienced subjects. Real-world parallel: technology booms bring new yield uncertainty and new liquidity, as in the dot-com period.
:::

:::: worked {#wts-work src="exams/mock_exam.pdf:1; slides/ABF 4 - Financial Bubbles.pdf:19,20,21,22,23,24,26,27,29; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:1,14"}
**Mock exam Q4 (7 points).** "a) What is a financial bubble? Describe the shape of the possible price patterns. (2 points) b) Describe how financial bubbles can arise and burst, providing some examples from both old and recent history. (2 points) c) What types of uncertainty moderate bubble formation? (3 points)" Parts a) and b) are answered in the lesson on what a bubble is, so here a) and b) are short and c) is the focus.

No official answers exist, so these are model answers built from the slides and the Hussam, Porter & Smith paper.

**a)** A bubble is a prolonged rise of price above fundamental value followed by a sharp fall (slide 2); in the lab the price peaks well above the declining fundamental value, then collapses (slides 14-17).

**b)** They arise from demand plus resale speculation (tulips), exaggerated profit expectations (South Sea) and, in the dot-com period, new liquidity and valuation uncertainty (slides 3-8, 20, 29). They burst when the resale option loses value as the horizon shrinks (slide 21) or when sophisticated investors sell.

**c)** The word "moderate" can mean "make more likely" or "reduce"; the answer covers both. The slides name two kinds of uncertainty behind speculation (slide 20). *Uncertainty about other investors' behaviour* (will others be irrational buyers I can resell to; do others understand value?) raises bubbles through the greater-fool resale option, and through second-order beliefs: Cheung et al. (2012) find that training subjects removes bubbles only when they know others were trained too. *Uncertainty about fundamentals* (subjects cannot compute the value; valuations are uncertain) makes bubbles arise more easily, since there is less to anchor on; training on computing value seems enough to remove them (Lei & Vesely 2009). Both are strongest when dividends are uncertain and liquidity is high: in Hussam, Porter & Smith a larger dividend variance together with more cash and fewer shares rekindled a bubble among experienced subjects, and amplitude was "more a function of the environment than the shock itself" (HPS p.14). What reduces bubbles: experience in a stable environment (three sessions with the same group), which cuts confusion and reveals others' rationality; low liquidity (little cash, deferred dividends) and revealing the bid-ask book (Caginalp, Porter & Smith 2001); common knowledge of rationality; and an initial price near fundamentals, which gives momentum traders less to feed on.

::: why Why does experience not eliminate bubbles when the environment changes?
Learning is context dependent: what subjects learned about a stationary market does not carry over to a new dividend process and new liquidity, so confusion and doubts about others return (slides 27, 29).
:::
::::

::: connections {#wts-conn src="slides/ABF 4 - Financial Bubbles.pdf:18,28,29,37,50; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:5"}
The same logic returns in lecture 4's dot-com lesson (new technology brings new uncertainty and liquidity) and in the Griffin et al. evidence that rational speculators rode the bubble. Lecture 1's extrapolation and second-order beliefs are the building blocks. Common mistakes: saying bubbles need irrational traders only (they survive when resale is forbidden), and saying experience always removes bubbles (only in a stationary environment).
:::

:::: check {#wts-chk}
1. Why does the resale option lose value as the end of the experiment approaches?

::: answer
Fewer future periods, so fewer potential buyers to resell to, and the option is worth less.
:::

2. Perturbation: subjects who have taken part three times in the same stable market are given more cash, fewer shares and a wider spread of dividends. What do you expect, and why?

::: answer
A bubble can reignite, because the environment has changed and learning is context dependent (Hussam, Porter & Smith). Higher liquidity and dividend variance sustain amplitude despite experience.
:::
::::

::: exam {#wts-exam}
Mock exam Q4c (signal bf-s01, 3 points, exams/mock_exam.pdf p1): what types of uncertainty moderate bubble formation. Answer with uncertainty about other investors' behaviour and about fundamentals (slide 20), plus what dampens and rekindles bubbles. Slide prompts p20, p21, p23 and p27 ("why uncertain valuations?", "why jittery?", "why does an initial price near fundamentals dampen?", "why does experience not eliminate bubbles?") look like exam material. Separate first-order from second-order beliefs.
:::

::: summary {#wts-sum}
Traders speculate for two reasons: they hope to resell to a greater fool, and they are confused about fundamentals, including what others know. Both matter, since bubbles survive even when resale is forbidden. Momentum traders add price-chasing, which is why an initial price near fundamentals dampens the bubble.
:::
