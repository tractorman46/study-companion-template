---
concept: bf:hussam-porter-smith-2008
title: "Hussam, Porter & Smith (2008): can bubbles be rekindled with experienced subjects?"
est_minutes: 12
revised: 2026-12-06
revision_note: "Worked example is now a mock-style (a)/(b)/(c) question with model answers; exam block cites the mock."
---
:::: pretest {#hps-pre}
In a laboratory asset market, subjects who have traded twice in the same market no longer produce a [[bubble|bubble]]. Now the market changes: dividends become more uncertain and traders get more cash. Would you expect the bubble to return, and why?

::: answer
The paper says yes. Experience taught the subjects to trade one particular environment; when the environment changes, the lesson does not carry over fully. The lesson shows what comes back and what does not.
:::
::::

::: intuition {#hps-int src="slides/ABF 4 - Financial Bubbles.pdf:26,29; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:1,2,5"}
**Question and why it matters.** Earlier laboratory markets show that repeating the same market with the same traders removes bubbles; increased experience in the same environment is the only condition that reliably does so (paper p.2). Real markets, however, do not repeat. New technology brings new uncertainty about future yields and new liquidity, and learning is context dependent (p.5). So the authors ask whether the experience effect is robust to a change in the environment. The title answers it: yes, a bubble can be rekindled (p.1).

**Example 1 (numeric).** In the baseline market the dividend is uniform over 0, 8, 28 and 60 cents, so the expected dividend is 24 and the [[fundamental-value|fundamental value]] is 360 and falls by 24 each period (p.5). Traders who learned that path know what a share is worth. If dividends can suddenly be 98 with an average of 27, the old rule of thumb no longer fits cleanly.

**Example 2 (real world).** The slide's parallel is the dot-com boom: new yield uncertainty and new liquidity (slide 29).
:::

:::: formal {#hps-formal src="slides/ABF 4 - Financial Bubbles.pdf:26,28; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:1,5,6,9,13,14"}
1. [definition] Subjects trade a multi-period asset in a [[double-auction|double auction]], with an average portfolio of 4 shares and 720 cash (p.5).
2. [definition] Baseline: dividend over {0, 8, 28, 60}, expected value 24, variance 715; two baseline rounds are played in the classic setup (slide 26, p.5).
3. [assumption] Rekindle round: subjects are regrouped (mixed participants; 70 once-experienced subjects were regrouped for the third session, p.5), the dividend outcomes become (0, 1, 8, 28, 98) with expected value 27, and the variance rises from 715 to 1966 (p.6, slide 26). The expected dividend rises only slightly, but the spread rises a lot. The 1966 is quoted from the paper, not recomputed here.
4. [assumption] Rekindle also doubles cash and halves shares, so more liquidity chases fewer shares (p.6).
5. [definition] [[bubble-amplitude|Amplitude]] is the trough-to-peak change in price relative to fundamental value; [[bubble-duration|duration]] is the longest run of periods in which price minus fundamental value is rising; turnover is volume relative to shares outstanding (slide 28, p.9).
6. [economics] The authors add new sessions with the new parameters as controls (28 new sessions in all, with up to three experience levels, p.1), so the effect of the changed environment can be separated from the effect of the shock of changing groups (pp.13-14).
::::

::: intuition {#hps-res src="slides/ABF 4 - Financial Bubbles.pdf:27,29; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:10,11,13,14"}
**Results.** On the slide's figure, baseline groups that have traded twice stay near fundamental value, apart from one dip, while rekindle groups rise well above fundamental value in periods 2 to 6 before converging (slide 27). Experience reduces amplitude significantly, but the amplitude of rekindle groups is no different from inexperienced groups (Result 1, pp.10-11). Experience still shortens duration, also under rekindle (Result 2). Under the new parameters, experience fails to reduce amplitude even for twice-experienced subjects (Result 5), while duration falls (Result 6) and turnover falls (Result 7) (p.13).

**The slide's "why?"** What subjects learned was tied to one context. One interpretation: with more liquidity and a wider dividend spread, [[mispricing|mispricing]] is hard to judge, so [[greater-fool|greater-fool]] reasoning about others' [[second-order-beliefs|second-order beliefs]] and the [[resale-option|resale option]] can revive. Conclusion (p.14): experience shortens duration and cuts turnover, but amplitude is sustained by high liquidity and dividend spread.
:::

:::: worked {#hps-work src="slides/ABF 4 - Financial Bubbles.pdf:27,29; readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:13,14"}
**Mock-style practice question (written for this app, not from a real exam).** "Experience and bubbles in laboratory asset markets (Hussam, Porter & Smith 2008). a) What do the authors find about whether experience eliminates bubbles? (2 points) b) Describe their design and the evidence, and name one limitation. (4 points) c) Why can a bubble reappear among experienced traders, and which kinds of uncertainty sustain it? (2 points)"

**a)** Experience alone is not sufficient. It removes bubbles only in a stationary environment; when liquidity and dividend uncertainty rise, a bubble reignites even among subjects who had converged to fundamental value (pp.1, 14). Experience still shortens duration and cuts turnover, but amplitude stays high.

**b)** Design: two baseline rounds (dividend over 0, 8, 28, 60 cents, expected 24, variance 715, fundamental value 360 falling by 24 per period), then a rekindle round with regrouped subjects, dividends (0, 1, 8, 28, 98) with expected value 27 and variance 1966 (as quoted), double the cash and half the shares; 28 new sessions at up to three experience levels serve as controls. Evidence: twice-experienced baseline groups stay near fundamental value, while rekindle groups rise 200 to 320 above it in periods 2 to 6 (slide 27). Rekindle amplitude is no different from inexperienced groups (Result 1) and is not reduced even for twice-experienced subjects (Result 5), while duration and turnover fall (Results 6 and 7). Limitation: undergraduate subjects and only 3 sessions in some exact Wilcoxon tests, and the rekindle round changes regrouping, variance and liquidity together (partly handled by the new sessions).

**c)** Learning is context dependent: subjects learned to price one environment, not bubbles in general. More cash chasing fewer shares and a wider dividend spread make fundamental value harder to judge and keep resale speculation profitable, so both uncertainty about fundamentals and uncertainty about other investors' behaviour (slide 20) return. Amplitude is "more a function of the environment than the shock itself".
::::

::: breaks {#hps-breaks src="readings/S4-1 Hussam, Porter & Smith (2008) - Thar she blows.pdf:5,12,13,14"}
- **Mechanism.** Learning is context dependent (p.5): subjects adapt to the environment they traded in, not to bubbles as such.
- **Subjects and sample size.** Subjects are undergraduates at George Mason University (p.5), and the rekindle and new-replication comparisons rest on only 3 sessions each in exact Wilcoxon tests (pp.12-13), so significance is fragile.
- **External validity.** Real traders have longer horizons and professional incentives; the dot-com parallel is an analogy.
- **Confounded changes.** The rekindle round changes several things together: regrouping, dividend variance and liquidity. The paper itself reduces this problem with new sessions at the new parameters (pp.13-14), and concludes that the environment, not the shock, drives amplitude.
:::

::: connections {#hps-conn src="slides/ABF 4 - Financial Bubbles.pdf:27,29"}
This paper is the follow-on to the experimental asset markets lesson: the same design, with experience tested against a changed environment. It supports the lessons on why traders speculate: if confusion alone drove bubbles, experience should fully cure them; the rekindled bubble points to the environment and to the incentive to ride prices. It is the lab counterpart of Griffin et al. (2011), where professionals ride the dot-com bubble.
:::

:::: check {#hps-chk}
1. Name the three measures of mispricing and say which two fell with experience in the rekindle sessions.

::: answer
Amplitude, duration and turnover. Duration and turnover fell (Results 6 and 7); amplitude did not.
:::

2. Suppose the rekindle round changed only the group of subjects, with the dividend and cash unchanged. What would you expect, and why?

::: answer
Little bubble: the conclusion is that amplitude is driven by liquidity and dividend spread, not by the shock of regrouping. This is the reason the authors run new sessions at the new parameters.
:::
::::

::: exam {#hps-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture; for lecture 4 it asked about bubbles in general (definition and price patterns; how bubbles arise and burst with examples; which types of uncertainty moderate them). This paper is evidence for that question and a possible paper question in its own right.
:::

::: summary {#hps-sum}
Experience shortens bubbles and cuts turnover but does not remove them when the environment changes. High liquidity and a wide dividend spread sustain amplitude even for twice-experienced traders. Learning is context dependent, and the paper's own controls separate the environment from the shock. Lab evidence is suggestive for dot-com-style booms, not proof.
:::
