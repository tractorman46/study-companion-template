---
concept: emf:farre-mensa-2020
title: "Farre-Mensa, Hegde & Ljungqvist (2020): what is a patent worth? An examiner-leniency IV"
est_minutes: 5
---
:::: pretest {#fm-pre}
A startup gets its first patent granted. What would you expect to find for its growth afterwards, and why?

::: answer
Plausibly faster growth, but a grant also signals a good invention, so the raw gap mixes the patent's value with the firm's quality. The lesson shows how the paper separates them.
:::
::::

::: intuition {#fm-int src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:26,27,28"}
Farre-Mensa, Hegde and Ljungqvist (2020, Journal of Finance) ask how valuable the patent right itself is for an early-stage firm, separate from the invention. It is hard because grant likelihood correlates with innovation quality: better firms are more likely to get grants, so comparing granted and rejected firms is biased. A grant could be valuable through financing (as collateral, or as a signal to investors) and by protecting against competitors.
:::

:::: formal {#fm-formal src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:29,30,31,32"}
1. [definition] An examiner reviews each application, and examiners differ in strictness. The instrument is the examiner's prior approval rate $ExaminerApprovalRate_{ja\tau}$ (examiner $j$, art unit $a$, year $\tau$): a judge IV or examiner design.
2. [assumption] Random assignment: firms cannot choose their examiner, conditional on art unit and year.
3. [assumption] Relevance: leniency strongly affects the grant decision.
4. [assumption] Exclusion: examiners affect startup success only through the patent decision.
5. [definition] Data: all first-time patent applications by US startups at the USPTO since 2001, 34,215 startups. Outcomes: employment, sales, follow-on patents, funding.
6. [definition] First stage: $FirstPatentGrant_i = \pi\, ExaminerApprovalRate_{ja\tau} + X_i'\gamma + v_i$, with art unit by year and HQ state fixed effects in $X_i$.
7. [definition] Second stage: $Y_i = \beta\, \widehat{FirstPatentGrant}_i + X_i'\delta + u_i$, outcomes up to five years later.
::::

::: intuition {#fm-res src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:33,34"}
The first stage is strong: the coefficient on the approval rate is 0.670 (standard error 0.017), R-squared is 0.26 and the first-stage F is 1,504.1 (p33; $t = 0.670/0.017 \approx 39$, so $t^2 \approx 1{,}550$, consistent up to rounding). A 10 percentage point more lenient examiner raises the grant probability by about $0.670 \times 0.10 = 0.067$, i.e. 6.7 points. With F far above 100, [[weak-instrument|weak instrument]] problems are not a worry. Second stage (p34): approved startups have about 55% higher employment growth five years later and about 80% higher sales growth, more follow-on innovation (more and higher-quality patents), and better access to financing (venture capital, bank loans, IPOs). The patent right itself has substantial causal economic value.
:::

::: breaks {#fm-breaks src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:29,30" source=general}
- **Exclusion could fail** (general critique, not from the slides). An examiner could affect a firm other than through the grant decision, for example through time to decision or by narrowing the claims of a granted patent.
- **LATE, not ATE.** The estimate is for startups whose grant depends on examiner leniency, the marginal applications, not clear-cut ones that any examiner would grant or reject.
:::

:::: check {#fm-chk}
1. A 10 percentage point more lenient examiner changes the grant probability by how much?

::: answer
About 6.7 percentage points ($0.670 \times 0.10$).
:::
::::

::: exam {#fm-exam}
No past exam question. Assignment 2 builds the same instrument from examiners' grant rates (signal emf-s02), so be ready to defend the instrument, discuss validity and say whose effect is estimated.
:::

::: summary {#fm-sum}
The paper uses examiner leniency as an instrument for a first patent grant among 34,215 US startups. The first stage is strong (0.670, F = 1,504.1). Granted startups grow much faster, but the estimate is a LATE for marginal applications and relies on exclusion.
:::
