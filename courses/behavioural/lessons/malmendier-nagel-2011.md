---
concept: bf:malmendier-nagel-2011
title: "Malmendier & Nagel (2011): Depression babies, experienced returns and risk taking"
est_minutes: 12
revised: 2026-12-11
revision_note: "Added a mock-style (a)/(b)/(c) worked question on experienced returns and risk taking; exam block cites the mock pattern."
---
:::: pretest {#mn-pre}
Two investors are 60 and 25 today. Both lived through the same stock market history since 1871 data began, but the 25-year-old has only seen the last few years. Should they, on average, have the same appetite for stocks?

::: answer
Standard models say yes if both use all the available history. This paper says no: people weigh their own lifetime experience, so cohorts with different histories take different risk.
:::
::::

::: intuition {#mn-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:60,61,62,63; readings/S1-3 Malmendier & Nagel (2011) - Depression babies.pdf:1,7,8"}
**Research question.** Do people who lived through better macroeconomic histories show higher risk tolerance (p.62)? Standard models assume stable risk preferences and agents who use all historical information; cognitive psychology says personal, especially recent, experiences weigh more (p.60). The paper is motivated by the "Depression babies", who lived through the Great Depression (paper p.1). Reinforcement-learning evidence on the slide: people repeat what paid off for them. Kaustia and Knüpfer (2008) find that returns an investor earned on past IPOs raise that investor's later IPO subscriptions. Choi, Laibson, Madrian and Metrick (2009) find that rewarding 401(k) experiences raise savings rates. Malmendier, Tate and Yan (2011) find that CEOs who grew up in the Great Depression are debt-averse and lean on internal finance (p.61).

**Data.** The paper uses the Survey of Consumer Finances (SCF), repeated household surveys, from 1960 to 2007, matched with US stock and bond returns going back to 1871 so that every household's returns since birth are known (paper p.1, 7, 8). Risk tolerance is measured three ways (p.63): the stated willingness to take financial risk, whether the household owns stocks (stock market participation), and whether it owns bonds; later the share of liquid assets in stocks.

**Idea and numeric example.** A household's [[experienced-returns|experienced return]] is a weighted average of the market returns it has lived through, so the same market history gives a 25-year-old and a 60-year-old different numbers. This resembles [[extrapolation|extrapolation]] from a small personal sample, in the spirit of [[representativeness|representativeness]].

**Example 1 (numeric, fictional).** Suppose a 25-year-old and a 60-year-old have both seen the same last five years of 15% returns, but the 60-year-old also lived through a long, weak period before that. The 25-year-old's weighted average is near 15%; the 60-year-old's is lower. The paper predicts the younger person is more willing to hold stocks.

**Example 2 (real world).** The slide's figure (p.62) plots, by survey year, the old minus young gap in log stock market participation against the gap in experienced stock returns; the two move together (1983 and 1986 are high on both).
:::

:::: formal {#mn-formal src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:64,65"}
1. [definition] For household $i$ in year $t$, $A_{it}(\lambda)=\sum_{k=1}^{age_{it}-1} w_{it}(k,\lambda)\,R_{t-k}$, where $R_{t-k}$ is the return $k$ years ago.
2. [definition] The weights are $w_{it}(k,\lambda)=\dfrac{(age_{it}-k)^{\lambda}}{\sum_{k=1}^{age_{it}-1}(age_{it}-k)^{\lambda}}$. They sum to one and depend on the household head's age, so recent years ($k$ small) get the largest weight when $\lambda>0$.
3. [economics] $\lambda=0$ gives equal weights; $\lambda=1$ weights falling linearly with the lag; $\lambda>1$ means weights concentrated on recent years (convex); $0<\lambda<1$ is concave.
4. [assumption] Risk taking is explained by $\beta A_{it}(\lambda)$ plus controls (income, liquid assets, household characteristics, age and year dummies).
5. [identity] $\beta$ and $\lambda$ must be estimated jointly, because the best $\beta$ changes with $\lambda$ (p.65). Notation clash: here $\lambda$ is the weighting parameter, whereas in prospect theory $\lambda$ is the loss aversion coefficient, and $\beta$ is also a curvature parameter there.
::::

::: intuition {#mn-res src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:67,68,69,70,71; readings/S1-3 Malmendier & Nagel (2011) - Depression babies.pdf:19,36,38"}
**Main results.** All effects are estimated with controls for age, year and household characteristics (p.68).

1. *Stated risk tolerance.* Going from the 10th to the 90th percentile of experienced stock returns implies a 10.3% lower probability of being in the lowest risk-tolerance category, against an unconditional probability of 41.3% for that category (slide p.67; paper p.19).
2. *Stock market participation.* The same move raises the probability of owning stocks by 10.2% (p.68). Experienced bond returns raise bond market participation in the same way (p.68).
3. *Allocation.* In the paper's conclusion, 5 percentage points more experienced real stock returns go with about 10 pp higher participation and, for participants, about 7 pp more liquid assets in stocks (paper p.38). Households raise stocks relative to bonds only if stocks beat bonds over their lifetime (slide p.69).
4. *Beliefs.* Higher experienced stock returns go with more optimistic beliefs about future stock returns, so experience works at least partly through beliefs, not only preferences (paper p.38).

**Recent returns weigh more.** The estimates of $\lambda$ are above 1 (for example 1.834 and 1.433, p.67), so recent returns weigh more, yet returns from many years ago still matter; the memory fades slowly (paper p.19).

**Aggregate check.** If experience matters, periods of high average experienced returns should coincide with high aggregate P/E ratios, and they do: the correlation is 0.60 (slide p.70). The paper stresses this is not mechanical, because $\lambda$ is estimated from household data, not chosen to fit the P/E series (paper p.36). The slide's inset shows the correlation peaks at about 0.65 for $\lambda$ around 2 to 3.
:::

:::: worked {#mn-work source=general}
**Worked example (exam-style, not a past exam; fictional numbers).** "A household head has lived 3 past years (age 4 in the formula), with real stock returns of 12% (last year), 0% (two years ago) and 6% (three years ago). Compute the experienced return for $\lambda=1$ and $\lambda=0$ and explain what a $\lambda$ above 1 estimate means."

1. With $\lambda=1$, the weights are proportional to $age-k=3,2,1$, so $1/2$, $1/3$, $1/6$ after dividing by 6.
2. $A=0.5(12)+0.333(0)+0.167(6)=7\%$. With $\lambda=0$ the weights are equal: $(12+0+6)/3=6\%$.
3. **Conclusion:** recent returns raise the experienced return when they get more weight (7% against 6%). An estimate $\lambda>1$ means weights fall off even faster than linearly with the lag, so people lean heavily on recent years while still giving some weight to older ones.
::::

:::: worked {#mn-mock src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:60,61,67,68,70; readings/S1-3 Malmendier & Nagel (2011) - Depression babies.pdf:9,19,35,36,38"}
**Mock-style practice question (written for this app, not from a real exam).** "Depression babies. a) What do Malmendier and Nagel (2011) find about experienced returns and risk taking? (3 points) b) Describe their data and how they measure experienced returns. Give one piece of evidence for the effect and one critique. (4 points) c) Why might lifetime experience shape risk taking? (2 points)"

**a)** Households that experienced higher stock returns in their lives take more financial risk. Moving from the 10th to the 90th percentile of experienced stock returns lowers the probability of being in the lowest risk-tolerance category by 10.3% (unconditional 41.3%) and raises stock market participation by 10.2%.

**b)** The data are the Survey of Consumer Finances (1960-2007) matched with US stock and bond returns back to 1871. The [[experienced-returns|experienced return]] is a weighted average of the returns since birth, $A_{it}(\lambda)=\sum_k w_{it}(k,\lambda)R_{t-k}$, with $eta$ and $\lambda$ estimated jointly and controls for age, year and household characteristics. Evidence: $\lambda$ is above 1 (for example 1.834 and 1.433), and aggregate experienced returns correlate 0.60 with P/E, which was not built into the estimation. Critique: experienced returns are tied to age and year, so they are hard to separate from age, year and cohort effects, and elicited risk tolerance mixes beliefs and preferences.

**c)** Experience changes beliefs: higher experienced stock returns go with more optimistic beliefs about future stock returns. It also fits reinforcement learning (people repeat what paid off for them), and recent years weigh most ($\lambda>1$) while old ones fade slowly.

::: why Why does the P/E correlation of 0.60 support the household-level result?
$\lambda$ is estimated from household data, not chosen to fit the P/E series, so the match is not mechanical (paper p.36). If experience drives risk taking, periods with high average experienced returns should have high aggregate prices relative to earnings, and they do.
:::
::::

::: connections {#mn-conn src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:60,61,70,71; slides/ABF 3 - CEO Overconfidence.pdf:64,65; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:4,35"}
This is the course's first example of a belief or preference shaped by personal experience (slide p.60-61), and it returns in the CEO papers: Malmendier-Tate-Yan is the Depression-baby CEO result above. Lecture 3 returns to it twice: personal experience as a channel that fuels overconfidence (slides p.64-65), and Malmendier & Tate (2005), who find that CEOs born in the 1930s, the Great Depression cohort, make investment depend more on internal cash (paper pp.4, 35). Common mistake: mixing up the two $\lambda$s, the weighting parameter here and loss aversion in prospect theory.

**Critique (not from the paper or slides; my own reading).** Experienced returns are tied to age and year, so they are hard to separate from age, year and cohort effects; the paper uses dummies for this (paper p.35). Elicited risk tolerance mixes beliefs and preferences, as the paper notes (paper p.9).
:::

:::: check {#mn-chk}
1. What does a $\lambda$ estimate above 1 imply for the weights on returns from 30 years ago versus last year?

::: answer
Recent returns weigh far more, but old returns still get a positive weight (slide p.67).
:::

2. What would the 0.60 P/E correlation tell us if $\lambda$ had been estimated at a negative value?

::: answer
Average experienced returns would track recent returns poorly, so the correlation with P/E would probably be low. Its high value is external support for the micro estimates (paper p.37).
:::
::::

::: exam {#mn-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; for lecture 1 it was Q1 on myopic loss aversion (Benartzi and Thaler 1995), so any lecture 1 paper, including this one, can be the one asked, in the pattern "what is X / how does it help us understand Y / is Z reliable". Be ready for (a) the main finding (the 10th to 90th percentile effects), (b) the data, the weighting parameter $\lambda$ and the P/E check, with one critique (age, year and cohort effects; beliefs against preferences), (c) why experience shapes risk taking. Closed book (lecture 1 p5).
:::

::: summary {#mn-sum}
Malmendier and Nagel show, with SCF household data from 1960 to 2007, that people who experienced higher stock returns in their lives take more financial risk: a 10th to 90th percentile move raises stock market participation by 10.2% and lowers the chance of the lowest risk tolerance by 10.3%. Recent returns weigh more ($\lambda>1$), old ones still matter, and aggregate experienced returns correlate 0.60 with P/E. Do not confuse their $\lambda$ with loss aversion.
:::
