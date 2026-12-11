---
concept: bf:calvet-campbell-sodini-2009
title: "Calvet, Campbell & Sodini (2009): one index of financial sophistication explains three investment mistakes"
est_minutes: 12
---
:::: pretest {#ccs-pre}
Households make several investment mistakes: they diversify badly, rarely rebalance and sell winners too early. Would you expect the same households to make all three mistakes, and which household characteristic would you expect to reduce them most?

::: answer
The raw mistakes are only weakly correlated, but the part explained by household characteristics is highly correlated across mistakes. Financial wealth has the strongest effect. The lesson shows how the paper builds one index from this.
:::
::::

::: intuition {#ccs-int src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:44; readings/S7-2 Calvet, Campbell & Sodini (2009) - Measuring the financial sophistication of households.pdf:1,2"}
**Research question.** Earlier papers study investment mistakes one at a time. Calvet, Campbell and Sodini (CCS) study three together and define [[financial-sophistication|financial sophistication]] as "the ability of a household to avoid making such mistakes" (CCS p1). They then ask which households are sophisticated, to see who might need help.

**Data.** A Swedish population panel of about 4.8 million households, 1999-2002, with worldwide assets identified by ISIN. Statistics Sweden has the data because residents pay a wealth tax (CCS p1).

**The three mistakes** (CCS p2, slide 45):
1. *Underdiversification*, the [[sharpe-ratio-loss|relative Sharpe ratio loss]] $y_{h,t,1} = 1 - S_{h,t}/S_m$ against the unhedged MSCI World index. (Fictional numbers: a household with Sharpe ratio 0.20 against 0.40 for the index has a loss of 0.5.) This is the naive diversification of lecture 5.
2. *Inertia*, [[risky-share-inertia|risky share inertia]]: $y_{h,t,2} = |\ln w_{h,t} - \ln w_{h,t-1}|$, where $w$ is the [[risky-share|risky share]] (stocks and funds as a share of financial wealth). A household that never rebalances shows large drift. Logs avoid boundary effects.
3. *The disposition effect*, $y_{h,t,3} = PGR_{h,t} - PLR_{h,t}$ ([[pgr-plr|PGR and PLR]]): winners sold relative to losers sold. Winners and losers are defined relative to the world index, because purchase prices are unavailable (CCS p2). This is a departure from the usual definition and a source of critique.
:::

:::: formal {#ccs-formal src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:45,46,47; readings/S7-2 Calvet, Campbell & Sodini (2009) - Measuring the financial sophistication of households.pdf:3,5"}
1. [definition] Pooled regressions of each mistake on household characteristics: $y_{h,t,j} = \beta_j' x_{h,t} + \varepsilon_{h,t,j}$, demeaned by year, with characteristics measured at the end of year $t-1$ (CCS p3).
2. [economics] The raw mistakes are weakly correlated (15.5%, -10.7%, 5.1%), but the fitted values are much more strongly correlated (76.8%, 53.4%, 80.9%). Characteristics move the three mistakes together, which motivates a single index (CCS p3).
3. [definition] The index imposes the same $\beta$ on all three: $-y_{h,t,1} = \beta' x_{h,t} + \varepsilon$, $-y_{h,t,2} = \gamma_2 (\beta' x_{h,t}) + \varepsilon$, $-y_{h,t,3} = \gamma_3 (\beta' x_{h,t}) + \varepsilon$, estimated by nonlinear least squares with $\gamma_2, \gamma_3 > 0$ (CCS p3). The sign flip makes a higher index mean fewer mistakes.
4. [identity] Estimates: $\gamma_2 = 2.414$ (t 49.80) and $\gamma_3 = 1.397$ (t 39.20); adjusted R² 6.02%, 3.76% and 1.91% for underdiversification, inertia and disposition (CCS p5).
5. [economics] The restriction costs little for underdiversification and inertia but more for the disposition effect (CCS p3), which fits the weakest of the three.
::::

::: intuition {#ccs-res src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:46,47,48; readings/S7-2 Calvet, Campbell & Sodini (2009) - Measuring the financial sophistication of households.pdf:3,5"}
**Single regressions** (slide 46). "Financial wealth has a strikingly negative impact on all three mistakes" (CCS p3). The coefficients on log financial wealth are -3.814 (underdiversification), -11.510 (inertia) and -7.179 (disposition), with t-statistics around -44 to -60. Larger and more educated households make fewer mistakes, entrepreneurs more. Adjusted R² is 6.96%, 4.27% and 3.13%, so most of the variation is unexplained. N is 102,731.

**The index** (slide 47). The index rises strongly with log financial wealth (4.335, t 72.40, correlation with the index 0.923) and with household size (0.632), and less with education (high school 0.805, post-high school 0.327). It is lower for entrepreneurs (-2.865) and immigrant households (-1.751) (slide 47; CCS p5). The index correlates 0.35 with the risky share, so sophisticated households invest more aggressively and make smaller mistakes (CCS p3).

**Robustness** (CCS p4). Results hold with inertia in levels, with winners defined in absolute terms and in a subsample with both gains and losses. Slide 48: use the index to target public policy.
:::

:::: worked {#ccs-work src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:44,45,46,47,48; readings/S7-2 Calvet, Campbell & Sodini (2009) - Measuring the financial sophistication of households.pdf:2,3,5,6"}
**Mock-style practice question (written for this app, not from a real exam).** "Financial sophistication. a) What three mistakes do Calvet, Campbell and Sodini study, and what do they find? (3 points) b) How is the index built, and is it convincing that these are mistakes? (3 points) c) Who should policymakers target, and why? (2 points)"

**a)** Underdiversification (relative Sharpe ratio loss versus the MSCI World), inertia in the risky share and the disposition effect (PGR - PLR). Financial wealth has the strongest negative effect on all three (-3.814, -11.510, -7.179, all large t-statistics). Larger, more educated households err less and entrepreneurs more. The fitted mistakes are highly correlated even though the raw mistakes are not, which motivates one index.

**b)** The index fits a common linear combination $\beta' x$ of characteristics to all three mistakes by nonlinear least squares, with scale factors $\gamma_2 = 2.414$ and $\gamma_3 = 1.397$. Critique: (1) CCS say it is "difficult to unambiguously establish that any behavior is a mistake" (p5), since nonstandard preferences could rationalise some of it, although joint deviations by poorer, less educated, immigrant households make mistakes more plausible (p6). (2) The index is a statistical combination of characteristics, not a test of financial literacy; the direct test with cognitive ability is not done (p6). (3) Winners and losers are defined against the world index. (4) Explanatory power is low (adjusted R² 1.91% for the disposition effect, 6.02% for underdiversification), and the data are Swedish.

**c)** Households with low financial wealth, small size, self-employed and immigrant households have low sophistication, so a policymaker can target advice and defaults there (slide 48).

::: why Why are the fitted mistakes more strongly correlated than the raw ones?
The raw mistakes contain household-specific noise that is unrelated across mistakes. The fitted values keep only the part explained by common characteristics, so they share one common driver (sophistication), which pushes the correlation up to 76.8%, 53.4% and 80.9% (CCS p3).
:::
::::

::: breaks {#ccs-breaks src="readings/S7-2 Calvet, Campbell & Sodini (2009) - Measuring the financial sophistication of households.pdf:2,3,5,6; slides/ABF 7 - Genetics vs. Financial Literacy.pdf:46,47"}
**Mechanism.** Wealth, education and family size plausibly raise the benefit of learning about markets and lower its cost. The positive link between sophistication and the risky share fits households taking risk when they understand markets, with trust (Guiso, Sapienza and Zingales 2008) as a related driver (CCS p6).

**Critique.**
- *Are these mistakes?* Preferences could rationalise the behaviour (Bernheim and Rangel 2009, cited in CCS p6). The joint pattern helps, but the paper admits it is hard to be sure (p5).
- *The index is not literacy.* It is a combination of observables, and the correlation with log financial wealth is 0.923, so it is mostly a wealth index.
- *Measurement.* Winners and losers are against the world index, not purchase price (p2), and missing PGR or PLR are set to the cross-sectional mean (p3).
- *Low R².* Adjusted R² is 6.96%, 4.27% and 3.13% in the single regressions and 6.02%, 3.76% and 1.91% in the index; income and real-estate effects are unstable because of collinearity (p3).
- *External validity.* Swedish households only; elsewhere the share of funds proxies diversification (correlation 0.49 with the Sharpe ratio, p4).
:::

::: connections {#ccs-conn src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:44,48,61; readings/S7-2 Calvet, Campbell & Sodini (2009) - Measuring the financial sophistication of households.pdf:1,2"}
**Course links.** It joins [[naive-diversification|naive diversification]] and underdiversification (lecture 5) with the [[disposition-effect|disposition effect]] (lecture 5) in one empirical frame. Barnea et al. (2010) sit on the nature side, Calvet et al. on the environment and wealth side: slide 61 concludes that both genes and wealth, household size and experience matter.

**Common mistakes.** Saying the index measures education (wealth dominates). Saying the mistakes are proven (the paper says they are hard to establish). Mixing up the sign: the index is built from minus the mistakes, so higher means more sophisticated.
:::

:::: check {#ccs-chk}
1. Which characteristic has the strongest effect on all three mistakes, and in which direction?

::: answer
Financial wealth (log), negatively: -3.814, -11.510 and -7.179.
:::

2. Why do the authors build a single index instead of three regressions?

::: answer
The raw mistakes are weakly correlated (15.5%, -10.7%, 5.1%) but the fitted values are strongly correlated (76.8%, 53.4%, 80.9%), so one combination of characteristics explains the three.
:::

3. Suppose households with high wealth were also more risk tolerant by preference. What happens to the interpretation, and why?

::: answer
Lower diversification might then reflect preferences rather than mistakes, which is the paper's main caveat (p5-6). The joint pattern across poor and less educated groups weakens this explanation but does not remove it.
:::
::::

::: exam {#ccs-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; there is no past question on lecture 7. Be ready for (a) the three mistakes and findings, (b) the index and critique, (c) policy targeting.
:::

::: summary {#ccs-sum}
CCS measure underdiversification, inertia and the disposition effect for Swedish households and fit one index of characteristics to all three. Financial wealth, household size and education reduce the mistakes, and entrepreneurs and immigrants make more. The index is mostly a wealth index with low R², and it is hard to prove the behaviours are mistakes.
:::
