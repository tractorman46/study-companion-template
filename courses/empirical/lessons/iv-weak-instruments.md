---
concept: emf:iv-weak-instruments
title: "Weak instruments: why a weak first stage biases IV and how the first-stage F detects it"
est_minutes: 12
revised: 2026-12-06
revision_note: "Rebuilt on the lecture 4 slides: the strong versus weak simulation, the F rules (10 and 100), and a worked answer to exam Q4.5 (10 points) on statistical and economic relevance."
---
:::: pretest {#ivw-pre}
The instrument is statistically significant in the first stage. Are we safe?

::: answer
No. Significant only means the effect is not exactly zero; the danger is that it is small. The lesson shows why that matters and what to check.
:::
::::

::: intuition {#ivw-int src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:13,14,15,16,19; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:7,28,29; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:17,18,22,23,24"}
Relevance is the second IV condition: the instrument Z must strongly explain the treatment D. The [[wald-estimator|ratio]] behind IV is $\mathrm{Cov}(Y_i,Z_i)/\mathrm{Cov}(D_i,Z_i)$, so if Cov(D, Z) is 0 the estimate is undefined, and if it is small the ratio divides by a small, noisy number (slide p13). The Effect (p.7) gives the size of the swings: if the instrument-treatment covariance averages 1 and varies between .95 and 1.05, the estimate moves about 10%; if it varies between .01 and .11, it can move by as much as 1100%. A [[weak-instrument|weak instrument]] is one with a small [[first-stage|first stage]].

The weakness is also bias. In any finite sample Z has some chance correlation with the error term, and a weak first stage lets that chance dominate. On average across samples the 2SLS estimate is therefore pulled toward the biased OLS answer, and the usual confidence intervals are too narrow (slide p16). Many weak instruments make it worse: in the Remix's Angrist-Krueger example OLS was 0.063 while 2SLS was 0.142, 0.081 and 0.060 as the first-stage F fell from 13.5 to 4.8 to 1.6 (Tables 7.4-7.5).

To detect it, read the first-stage [[first-stage-f|F]]: the F-test of the joint significance of all instruments, reported by default in Python, R and Stata. The historical rule is F above 10 (Staiger and Stock 1997). The current advice is to aim for F above 100 (Lee et al. 2022); the higher the F, the smaller both problems. A fully robust alternative is Anderson-Rubin confidence intervals, which stay honest, possibly very wide, when the instrument is weak. Weak does not mean invalid: a valid instrument can still give a useless estimate.

**Example 1 (numeric, fictional).** With reduced form 1, a first stage of 0.2 gives 1 / 0.2 = 5, and 0.1 gives 10. A small error in the first stage doubles the answer.

**Example 2 (real world).** Slide p19 gives two warning signs in applied work: a weak first stage, and a second-stage coefficient much larger than the OLS one. The second can also come from a violated exclusion restriction or from a LATE for a different group. "Instruments" such as an industry average or a lagged variable are often both weak and not random.
:::

::: visual {#ivw-vis src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:14,15"}
The same data-generating process (true effect −3,000, yearly earnings in USD) simulated with a strong and a weak instrument:

| | first-stage F | OLS slope | IV slope | true effect |
|---|---|---|---|---|
| Strong (p14) | 133.4 | −4,876 | −2,231 | −3,000 |
| Weak (p15) | 1.2 | −5,598 | −11,028 | −3,000 |

With the weak instrument the Z = 0 and Z = 1 means almost coincide, so the line through them is steep and unstable. The weak IV estimate (−11,028) is further from the truth than OLS is, and not near OLS either. The pull toward OLS is an average over many samples; one weak-instrument sample is very noisy and can land anywhere.
:::

:::: worked {#ivw-work src="exams/exam_final.pdf:5,6; slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:13,16"}
**Worked example (past exam Q4.5, 10 points).** Setup: a board quota; D is the female board share, instrumented by Treated × Post. Table 1: first stage 0.320 (significant at 1%) (SE 0.006), F = 284, N = 15,150. "Discuss what relevance means in the context of the first stage in an instrumental variable regression. Is the instrument relevant? Discuss statistical and economic relevance."

1. Argument: relevance means the instrument strongly moves the endogenous variable. Without that, the IV ratio divides by a near-zero number.
2. Statistical: the coefficient 0.320 has SE 0.006, so t = 0.320 / 0.006 ≈ 53. The F of 284 is far above 10 (Staiger and Stock) and above 100 (Lee et al.). Not weak.
3. Economic: Treated × Post raises the female board share by 0.32, that is 32 percentage points. This is large relative to the 40% quota and fits a quota with a high penalty for non-compliance, so many treated firms comply.
4. **Conclusion:** the instrument is relevant, both statistically (F = 284, t ≈ 53) and economically (a 32 percentage point shift).

::: note A possible typo in the table
With one instrument, F should equal t², about 2,844, not 284. One number in the table is probably mistyped. The conclusion is unchanged, since either way F is above 100.
:::

::: why Why is statistical relevance alone not enough?
With N = 15,150 even a tiny first stage can have a small p-value. A significant but economically tiny shift would still leave few compliers and an imprecise ratio.
:::
::::

::: connections {#ivw-conn src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:16,19,33,39"}
Assignment 2 asks you to report the first-stage F (slide p39). In Farre-Mensa et al. the first stage is 0.670 (SE 0.017) with F = 1,504.1, far above 100 (slide p33). iv-late-compliers shows that a stronger first stage means more compliers. Common mistakes: "significant means strong", and "weak means invalid"; weakness hurts the estimate, not the exclusion restriction.
:::

:::: check {#ivw-chk}
1. Study A has F = 80 and study B has F = 2 with an estimate close to OLS. Which is more credible, and why?

::: answer
Study A. In B the weak first stage pulls the estimate toward OLS, so its closeness to OLS is what weakness predicts, and its standard error cannot be trusted.
:::

2. A weak-instrument study reports an IV estimate five times larger than OLS. Does that contradict "weak instruments pull IV toward OLS"? Why?

::: answer
No. The pull holds on average across samples; a single weak-instrument estimate is very noisy (slide p15: −11,028 against OLS −5,598). A much larger estimate is a warning sign (slide p19).
:::
::::

::: exam {#ivw-exam}
Past exam Q4.5 (10 points): discuss statistical and economic relevance of a first stage, using F, t and the size of the shift. Also be ready to say why a significant first stage is not enough. Assignment 2 reports the first-stage F, and the exam is linked closely to the assignments (signal emf-s02). Closed book, no calculators.
:::

::: summary {#ivw-sum}
A weak instrument makes the IV ratio divide by a small, noisy number, so estimates swing and, on average, are pulled toward OLS with intervals that are too narrow. The first-stage F on the instruments measures strength: above 10 is the old rule, aim for above 100. Judge relevance statistically (F, t) and economically (size of the shift). Weak does not mean invalid; Anderson-Rubin intervals stay honest.
:::
