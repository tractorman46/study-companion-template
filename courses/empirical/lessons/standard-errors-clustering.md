---
concept: emf:standard-errors-clustering
title: "Robust and clustered standard errors: cluster at the level of the variation"
est_minutes: 5
---
:::: pretest {#sec-pre}
A law changes in one state and you observe 50 firms there. Do you have 50 independent pieces of evidence about the law?

::: answer
No. All 50 firms get the same shock, so they carry far less independent information than 50 separate observations. Clustering handles this.
:::
::::

::: intuition {#sec-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:51" source=general}
The slide's advice (p51): always run regressions with at least [[robust-standard-errors|robust standard errors]]. Observations are often not independent, so [[clustered-standard-errors|cluster]] the [[standard-error|standard errors]] by group, which allows correlation across units or over time. The rule is to cluster at the level of the source of variation: if a law changes at the state level, cluster by state. Always report how the standard errors were computed.

Why it matters (general reasoning, not on the slide). The [[z-statistic|z-statistic]] divides a coefficient by its standard error. Ordinary standard errors treat every observation as independent news. Suppose 50 firms in one state all receive the same shock: they move together, so you have much less independent information than 50 observations. Ordinary standard errors are then too small, the z-statistic too big, and you reject the [[null-hypothesis|null hypothesis]] too often. Clustering by state lets the observations inside a state be related and widens the standard error accordingly.

**Example (fictional).** A state raises a tax and 50 firms in that state respond over 5 years, giving 250 firm-year rows. The policy varies only by state, so the number of really separate experiments is the number of states, not 250. Clustering by state reflects that.

Clustering is not fixed effects. Fixed effects change the comparison and therefore the coefficient; clustering leaves the coefficient unchanged and changes only the standard error. Last year's Q1e uses this as a distractor. The slide also cites ongoing research (Wooldridge 2023; Abadie et al. 2023), which is background only.
:::

:::: check {#sec-chk}
1. At what level should you cluster if a regulation changes at the country level?

::: answer
By country, the level of the source of variation.
:::

2. What happens to the coefficient if you switch from ordinary to clustered standard errors, and to the z-statistic? Why?

::: answer
The coefficient is unchanged, since clustering only affects the standard error. With correlated observations the clustered standard error is typically larger, so the z-statistic falls.
:::
::::

::: exam {#sec-exam}
Last year's Q1e lists "allow correlations in SEs across units" and "replace clustering" as wrong options for unit fixed effects. Know that clustering and fixed effects are different tools. Expect to name the clustering level in an assignment.
:::

::: summary {#sec-sum}
Use at least robust standard errors, and cluster at the level of the source of variation, for example by state for a state law. Observations within a group are not independent, so ordinary standard errors are too small. Clustering changes only the standard error, never the coefficient. Always report how standard errors are computed.
:::
