---
concept: bf:barnea-cronqvist-siegel-2010
title: "Barnea, Cronqvist & Siegel (2010): about a third of investor behaviour is genetic, and the shared-family effect fades by age 30"
est_minutes: 12
pending_sources:
  - "Barnea, Cronqvist & Siegel (2010), Nature or nurture: What determines investor behavior?, JFE 98(3)"
---
:::: pretest {#bcs-pre}
Suppose you could compare how similar the stock portfolios of identical twins are with those of non-identical twins. What would you expect to find, and what share of the differences between investors would you guess is genetic?

::: answer
If genes matter, identical twins (100% shared genes) should behave more alike than fraternal twins (50%). The paper finds exactly this, with genes explaining about 30% of the variation. The lesson shows how that number is extracted and why the other 70% is not "shared upbringing".
:::
::::

::: intuition {#bcs-int src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:34,35"}
**Research question.** Investors differ a lot in whether they hold stocks, how much they put in equities and how risky their portfolios are. Barnea et al. ask where this heterogeneity comes from (slide 34). Two sources compete. **Nature** is genetic variation: investors may be born with persistent abilities and preferences. **Nurture** is the environment: parenting and individual-specific experiences. The distinction is the one in [[nature-nurture|nature vs nurture]].

**Why it matters.** Malmendier and Nagel (2011) explained investor differences by experience, a nurture story. If part of the difference is genetic, then education and policy can only change the non-genetic part (slide 43).

**The idea of the design.** You cannot randomise genes, but nature does something close: twins. Identical twins share 100% of their genes, fraternal twins 50% (slide 35). Both kinds usually grow up in the same household. If identical twins are more alike in their investing than fraternal twins, the extra similarity must come from the extra shared genes. The comparison of the two correlations is the whole intuition.
:::

:::: formal {#bcs-formal src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:35,37"}
1. [definition] Data: 37,504 Swedish twins, with financial asset holdings from the Swedish Tax Agency (slide 35). Outcomes: stock market participation, the percentage of the portfolio allocated to equities, and equity portfolio volatility.
2. [definition] The [[twin-design|twin design]] compares identical twins (100% shared genes) with fraternal twins (50%). Environment can be shared by both twins or specific to one of them.
3. [assumption] Each outcome is $y_{ij} = \beta_0 + \beta X_{ij} + a_{ij} + c_i + e_{ij}$, the [[ace-model|ACE model]] (slide 37). Here $i$ is the twin pair, $j = 1, 2$ is the twin, $y$ is investment behaviour and $X$ are observable covariates such as gender, age and wealth.
4. [definition] The three unobservable random effects are additive genetic effects $a_{ij}$ (the source of [[heritability|heritability]]), the [[shared-environment|shared environment]] $c_i$ (same for both twins in a pair) and the [[non-shared-environment|non-shared environment]] $e_{ij}$ (specific to one twin).
5. [assumption] Each effect is independent and normal with mean zero and its own variance $\sigma_a^2, \sigma_c^2, \sigma_e^2$ (slide 37).
6. [identity] Identification comes from the covariance structure. The covariance of the two twins' outcomes within a pair is $\sigma_a^2 + \sigma_c^2$ for identical twins (same genes, same family) and $\tfrac{1}{2}\sigma_a^2 + \sigma_c^2$ for fraternal twins (half the genes, same family). The gap between the two covariances identifies $\sigma_a^2$; the rest of the similarity identifies $\sigma_c^2$; what is left of the total variance is $\sigma_e^2$. This step is the standard ACE logic, not on the slides (general).
::::

::: intuition {#bcs-res src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:36,38,39,40,41,42"}
**Twin correlations** (slide 36). Identical twins correlate at about 0.30 (participation), 0.31 (share in equities) and 0.40 (volatility). Fraternal twins correlate at about 0.15, 0.15 and 0.18. Same-sex fraternal twins are more alike than opposite-sex ones, and random non-twin pairs of the same age correlate at only 0.01-0.04. Because identical-twin correlations are well below one, environment matters too.

**Variance shares** (slide 38). ACE models fit better than models without the genetic term (by AIC). In the ACE model the shares are A = 0.2866, C = 0.0000, E = 0.7134 for participation (N = 37,504); A = 0.2825, C = 0.0000, E = 0.7175 for the share in equities (N = 24,396); and A = 0.3696, C = 0.0000, E = 0.6304 for volatility (N = 10,830). So genes explain around 30% of the variation, the common environment explains nothing, and the non-shared environment contributes the rest.

**Robustness** (slide 39). The genetic component survives controls for gender, age, marital status, retirement, health, education, business ownership, wealth and home ownership. Risk preferences, IQ and trust have a substantial genetic component.

**Age** (slides 40-42). Identical twins are always more alike than fraternal twins, but both correlations fall with age. The genetic share of residual variance falls from 44.5% (under 30) to 16.2% (80 and older). The shared environment matters for twins under 30 (about 20% of variance, read off the figure) and disappears for older individuals. The non-shared environment grows with experience.
:::

:::: worked {#bcs-work src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:35,36,37,38,40,41,43"}
**Mock-style practice question (written for this app, not from a real exam).** "Genetics and investing. a) What do Barnea, Cronqvist and Siegel find about the determinants of investor behaviour? (3 points) b) Describe the twin design and critically evaluate whether it identifies the effect of genes. (3 points) c) What does the paper imply for financial literacy policy? (2 points)"

**a)** (1) Genes explain about 30% of the variation in participation (28.7%), the equity share (28.3%) and volatility (37.0%). (2) The shared environment (family upbringing) explains 0% in the full sample, so about 70% is non-shared environment (individual experience, shocks). (3) The genetic share falls with age, from 44.5% (under 30) to 16.2% (80 and older), while the shared environment matters only under 30.

**b)** The sample is 37,504 Swedish twins with tax-agency asset data. Identical twins share 100% of genes and fraternal twins 50%, and the ACE model splits variance into A, C and E using the twin covariances. Identical twins correlate at about 0.30 against 0.15 for fraternal twins (participation), so genes matter. The result survives controls for wealth, education and health. Critique (general reasoning, standard for twin studies): identification rests on the equal-environments assumption, that identical twins are not treated more alike than fraternal twins. If they are, genes are overstated. The model is additive, so gene-environment interaction is lumped into other terms. The sample is Swedish, so the 30% need not carry over to other countries or institutions.

**c)** Financial literacy education works only to the extent it has a non-genetic influence on participation. But even if participation were entirely genetic, policies that reduce entry barriers can raise average participation, because heritability describes differences between people, not how much a policy can move everyone.

::: why Why does "30% genetic" not mean investors cannot change their behaviour?
Heritability is the share of the variance across people that genetic differences explain. It says nothing about how responsive behaviour is to a change in the environment. The same genetic predisposition can lead to different behaviour under different rules or defaults (slide 43), and 70% of the variation is non-genetic.
:::
::::

::: breaks {#bcs-breaks src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:39,41,42" source=general}
**Mechanism.** Slide 39 says the channel runs through unobservables such as risk preferences, IQ and trust, which have a genetic component. Genes are therefore not a "stock-picking gene": they shape preferences and abilities that feed into portfolio choice. The paper itself is not uploaded, so its estimation details could not be checked.

**Critique (general reasoning, standard for twin designs, not from the slides).**
- *Equal-environments assumption:* if identical twins are treated more alike than fraternal twins, the genetic share is overstated.
- *Additive genetics only:* the ACE model has no gene-environment interaction, which is likely in finance (a genetic risk preference may only show once a person has wealth to invest).
- *External validity:* twins in one wealthy country with a wealth tax and rich asset data may not represent other populations; the heritable share of a behaviour depends on the environment's variance.
:::

::: connections {#bcs-conn src="slides/ABF 7 - Genetics vs. Financial Literacy.pdf:17,40,42,61"}
**Course links.** It is the genetic counterpart of the experience effects in Malmendier and Nagel (2011, lecture 1), which slide 17 explains through subconscious emotional memories ([[amygdala|amygdala]]). The growing non-shared environment with age fits that: lived experience increasingly shapes behaviour, and slide 40 says experiences around age 30 are particularly defining. The conclusion (slide 61) is "a bit of both". It also pairs with Calvet et al. (2009) in this lecture, which looks at the environment and wealth side.

**Common mistakes.** Saying genes explain 30% of an individual's behaviour (it is 30% of the variation across people). Saying the shared environment is large: C is 0 in the full sample. Forgetting that heritability falls with age.
:::

:::: check {#bcs-chk}
1. What are the A, C and E shares for stock market participation?

::: answer
A = 28.7%, C = 0%, E = 71.3% (slide 38).
:::

2. Why do identical twins' correlations fall with age?

::: answer
Both correlations fall with age as the non-shared environment (individual experience) accumulates. The genetic share of residual variance falls from 44.5% to 16.2%.
:::

3. Suppose identical twins were treated far more alike by their parents than fraternal twins. What would happen to the estimate of the genetic share, and why?

::: answer
It would be overstated, because the extra similarity of identical twins would come partly from environment, but the model would assign it to genes (equal-environments assumption, general reasoning).
:::
::::

::: exam {#bcs-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper, and there is no past question on lecture 7. Be ready for (a) the A/C/E findings, (b) the twin design with critique, (c) the policy implication or a mechanism.
:::

::: summary {#bcs-sum}
Using 37,504 Swedish twins, the paper finds that genes explain about 30% of the variation in participation, equity share and volatility, the shared environment 0% and the non-shared environment about 70%. The genetic share falls from 44.5% to 16.2% with age. Policy works only through the non-genetic part, but entry-barrier policies can raise participation either way.
:::
