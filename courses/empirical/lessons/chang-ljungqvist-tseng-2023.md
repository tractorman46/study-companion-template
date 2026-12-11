---
concept: emf:chang-ljungqvist-tseng-2023
title: "Chang, Ljungqvist & Tseng (2023): did EDGAR crowd out analysts? A stacked DiD"
est_minutes: 5
---
:::: pretest {#clt-pre}
Free, instant online access to company filings arrives. Would you expect fewer or more analysts to cover a firm, and why?

::: answer
Plausibly fewer: if investors can read filings themselves, analysts' work is worth less. The lesson shows how the paper tests this.
:::
::::

::: intuition {#clt-int src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:29"}
Chang, Ljungqvist and Tseng (2023, Review of Financial Studies) ask whether EDGAR, the SEC's free, universal and timely online access to filings, crowds out analysts (p29). It matters because analysts are information intermediaries: if cheap public information replaces them, who produces information in markets changes. The setting is a staggered rollout, so the natural tool is a [[staggered-did|staggered DiD]] with a [[stacked-did|stacked]] estimator.
:::

:::: worked {#clt-work src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:30,31,32"}
**The design in numbers.**

1. EDGAR was phased in over 10 waves in 1993-1996. Assignment to a wave was random conditional on firm size, and there was no anticipation of online access (p30), which supports [[parallel-trends|parallel trends]].
2. Only 4 waves are used: the last waves have no clean not-yet-treated [[control-group|control]] (p30), the same problem as the last adopter in a staggered design.
3. One dataset per wave, stacked. Treated from the EDGAR inclusion quarter (waves 1-4: from 17 Jan 1994). Each treated firm gets a nearest-neighbour propensity-score match among not-yet-treated firms (market cap, fiscal quarter, analyst coverage): 2,016 treated and 2,016 controls (p31).
4. Window: [[event-time|event time]] $k = -3,\dots,+4$ fiscal quarters. Outcome: analyst coverage from I/B/E/S (p31).
5. $Coverage_{iwt} = \sum_k \beta_k Treated_{iw} \times I(t - T_w = k) + \gamma X_{iwt-1} + c_{iw} + c_q + c_{if} + \varepsilon$, with firm-by-wave, calendar-quarter and firm-by-fiscal-quarter fixed effects, lagged log market cap, standard errors clustered by firm (p32).
::::

::: intuition {#clt-res src="slides/Lecture_Empirical_Methods_in_Finance_5-2.pdf:33"}
Before EDGAR, the estimates are small and statistically indistinguishable from zero: about -0.02, -0.04 and -0.05 analysts at $k = -3, -2, -1$ (a clean [[pre-trends|pre-trend]] check). After EDGAR, coverage falls and keeps falling: about -0.20 at $k = 0$, -0.21 at +1, -0.27 at +2 and +3, and -0.34 analysts at +4, all with intervals below zero (p33). The reading: online access reduces analyst coverage, increasingly over time.
:::

:::: check {#clt-chk}
1. Why are only 4 of the 10 waves used?

::: answer
The last waves have no clean not-yet-treated controls left (p30).
:::

2. Perturbation: what would it mean if the $k = -3, -2, -1$ coefficients were clearly negative?

::: answer
A pre-trend: treated firms' coverage was already falling, so the later drop could not be credited to EDGAR.
:::
::::

::: exam {#clt-exam}
The paper is part of lecture 5 on DiD; expect it as an example of stacked DiD (clean controls, event-time window, pre-trend check) rather than for exact coefficients.
:::

::: summary {#clt-sum}
Chang, Ljungqvist and Tseng use the random, size-conditional phase-in of EDGAR in 10 waves, 4 of them with clean controls, in a stacked DiD with matched controls. Coverage falls by about 0.2 analysts at adoption and about 0.34 four quarters later, with no pre-trend.
:::
