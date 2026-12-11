---
concept: bf:pool-stoffman-yonker-2015
title: "Pool, Stoffman & Yonker (2015): neighbouring fund managers share ideas, and the shared trades earn returns"
est_minutes: 12
---
:::: pretest {#psy-pre}
Two mutual fund managers live a few minutes apart. Would you expect their portfolios to overlap more than those of two managers in the same city? Why, and what else could explain it?

::: answer
Plausibly yes, because neighbours may meet and talk. But similar tastes or shared local news could also explain it. The paper's job is to separate these.
:::
::::

::: intuition {#psy-int src="slides/ABF 6 - Institutional Investors.pdf:51,52; readings/S6-3 Pool, Stoffman & Yonker (2015) - The people in your neighborhood.pdf:1,2"}
**Research questions (slide 51).** Do neighbour networks influence holdings and trades? Do they carry value-relevant information? Are the results well identified?

**Three hypotheses (slide 52).** (1) *Social hypothesis*: information travels through informal person-to-person relationships, word of mouth. (2) *Community effects*: news travels through formal channels, such as the same local media, the same executives on road shows, or [[herding|herding]] among local managers because of a segmented local job market and [[career-concerns|career concerns]]. (3) *Similar preferences*: managers who choose the same residential areas may also like the same securities.

**Why it matters.** The [[social-network|social network]] lesson ended with a city result that cannot separate hypothesis 1 from 2. Neighbours are more likely to meet (park, school, train), and a longer stay gives more chances (PSY p2).
:::

:::: formal {#psy-formal src="slides/ABF 6 - Institutional Investors.pdf:53,54,55,58; readings/S6-3 Pool, Stoffman & Yonker (2015) - The people in your neighborhood.pdf:3,4,6,8"}
1. [definition] Data: 1996-2010, 2,558 funds and 4,622 managers, with residential address histories from public records (PSY p3, p6).
2. [definition] Normalised driving distance: $NDD_{i,j} = DrivingDistance_{i,j} \times \frac{\max(hhdens_i, hhdens_j)}{median(hhdens)}$. We scale by household density because one mile in a dense city holds far more households than one mile in a suburb, so the same chance of meeting needs a longer raw distance where density is low (slide 53).
3. [definition] $Neighbors = 1$ if $NDD$ is within 2.6 normalised miles ("a reasonable chance to meet at some point"). DistBtwnHms1Mile = 1 if within one non-normalised mile (slide 53; PSY p8).
4. [definition] For each pair of funds and quarter, regress [[portfolio-overlap|portfolio overlap]] on Neighbors plus SameMFCity, SameMediaMkt, same fund family, managing another fund together, a common manager and style controls (slides 54-55). The key idea is that the Neighbors coefficient compares neighbours with managers in the same city and the same media market. Community effects such as shared local media or road shows are then held fixed, so what is left is the extra overlap of close neighbours.
5. [assumption] Residence is not random (Manski 1993): managers sort into areas, which is the preferences problem (PSY p3).
6. [economics] Tests against preferences (PSY p4; slide 58). First, managers who later become neighbours show no correlated trading before (figure: about -0.3, insignificant, in years -4 to 0). Preferences predict constant overlap over time, while social interaction predicts overlap that grows as trust builds (about 1.0 at 3-6 years, 1.8-1.9 at 6-9 years). Second, controls for age, wealth proxies and neighbourhood culture barely change estimates.
7. [economics] Third, an instrument from "intransitive triads": take two managers who are not neighbours of each other, but each is a neighbour of a different co-manager of the same other fund. They are linked through that network without sharing a neighbourhood, so neighbourhood choice (and the tastes behind it) cannot explain their overlap. Using these indirect links as an instrument gives similar estimates (PSY p4).
8. [definition] Performance tests: returns in excess of a benchmark portfolio of stocks with similar size, book-to-market and momentum (DGTW-adjusted), for stocks neighbours buy together and sell together (slide 60).
::::

::: intuition {#psy-res src="slides/ABF 6 - Institutional Investors.pdf:54,55,56,57,58,60,61; readings/S6-3 Pool, Stoffman & Yonker (2015) - The people in your neighborhood.pdf:3,5,39"}
**Holdings (slides 54-55).** With about 4.09 million pair-quarters, column 5 gives Neighbors 0.99, SameMFCity 0.19 and SameMediaMkt 0.39. Two funds in the same city with at least one neighbouring manager pair have 157 bps greater overlap. In relative terms, overlap is 12% higher than for same-city non-neighbours (28% for single-manager funds), 2.5 times the media-market effect and 5 times the city effect (PSY p3).

**Trades (slide 56).** Neighbour pairs have 116 bps more purchase overlap than pairs in the same media market. The effect on sales is smaller and sits at the extensive margin, because of short-sale restrictions: managers can sell only what they hold.

**Characteristics (slide 57).** Overlap is larger for neighbours in the same fund family, of similar age, same ethnic background, both experienced or from the same college.

**Performance (slides 60-61).** Buying what neighbours buy together and selling what they sell together earns 47 bps a month, significant only at the 10% level, which is about 5.6% a year (PSY p39). Excluding the financial crisis it is 58 bps. Non-neighbour portfolios show none. Gains are larger in opaque stocks (low advertising, low analyst coverage), and successful past coordination predicts future coordination.
:::

:::: worked {#psy-work src="slides/ABF 6 - Institutional Investors.pdf:52,55,58,60; readings/S6-3 Pool, Stoffman & Yonker (2015) - The people in your neighborhood.pdf:4"}
**Mock-style practice question (written for this app, not from a real exam).** "Social interactions. a) How do social interactions affect mutual fund holdings and trades according to Pool et al. (2015)? (2 points) b) Explain the three hypotheses they must distinguish and the evidence they use to tell them apart. (4 points) c) Do neighbour trades create value? Why would a manager share ideas with a competitor? (2 points)"

**a)** Neighbouring managers hold more similar portfolios and make more similar buys than managers in the same city or media market (157 bps more overlap, 116 bps more purchase overlap). Effects on sales are weaker, because of short-sale restrictions.

**b)** The social hypothesis says information passes by word of mouth. Community effects say shared local media, road shows or local herding explain it. The similar-preference hypothesis says people who choose the same area like the same stocks. Comparing neighbours with managers in the same city and media market holds community effects fixed. Overlap that is absent before becoming neighbours and grows with years of proximity contradicts constant preferences, and an instrument from indirect neighbours gives similar estimates.

**c)** Yes: a long-short portfolio of stocks neighbours buy minus sell earns 47 bps a month (about 5.6% a year), significant at 10%, and more in opaque stocks. Sharing is cheap for diversified funds with position limits, helps get information into prices, and may be repaid by a quid pro quo.

::::

::: breaks {#psy-breaks src="slides/ABF 6 - Institutional Investors.pdf:59,60,62; readings/S6-3 Pool, Stoffman & Yonker (2015) - The people in your neighborhood.pdf:3,5"}
**Mechanism.** Word of mouth transmits value-relevant information. Why share with competitors (slide 59; PSY p5)? Funds hold diversified portfolios and face position limits, so sharing a few picks is cheap, especially across styles. Informed traders gain by getting information into prices faster, and expect a quid pro quo. A sentiment-only story, where neighbours share only biases, predicts no returns, but neighbour portfolios earn positive returns.

**Limits.**
- *Noisy proxy.* Living nearby is a noisy proxy for actually talking, but PSY p3 argues this biases estimates downward.
- *Endogeneity only partly addressed.* Residence choice is not random, and the tests reduce but cannot remove the preferences concern.
- *Weak significance.* 47 bps a month is significant only at 10%, and the 6-7% a year in PSY p5 comes from other specifications.
- *Small whole-fund effect.* The effect on overall fund performance is much smaller than on the long-short strategy (PSY p5).
- *External validity and unobserved talk.* US mutual funds 1996-2010; actual conversations are not observed.
:::

::: connections {#psy-conn src="slides/ABF 6 - Institutional Investors.pdf:11,52,59,64; readings/S6-3 Pool, Stoffman & Yonker (2015) - The people in your neighborhood.pdf:2,3"}
**Course links.** It builds on the social networks lesson. In the same lecture, Fang et al. find that media-driven trades destroy value, while social trades create value (slide 64). The open question is liking and familiarity versus a rational quid pro quo. The sell side links to [[short-sales-constraints|short-sale constraints]] and limits to arbitrage from lecture 1. [[herding|Herding]] and career concerns (slide 11) are the community-effect alternative.

**Common mistakes.** Saying that neighbours simply herd. Treating city co-location as social interaction, which is exactly the confound the paper controls for.
:::

:::: check {#psy-chk}
1. What do Neighbors, SameMFCity and SameMediaMkt capture in the overlap regression?

::: answer
Close personal proximity (within 2.6 normalised miles), same city, and same local media market. The last two hold community effects fixed.
:::

2. Why normalise driving distance by household density?

::: answer
Because the same distance in a dense area covers more households, so it gives a different chance of meeting.
:::

3. If overlap were the same before and after managers became neighbours, which hypothesis would that support?

::: answer
Similar preferences: constant overlap suggests managers sorted by taste. The paper finds the opposite, with overlap growing over time.
:::
::::

::: exam {#psy-exam}
Signal bf-s01: the mock exam asks one three-part question per lecture, mostly on a paper; for lecture 6 it chose Fang et al. (Q5), but any required paper can be the one asked. Expect (a) main finding, (b) hypotheses with evidence, (c) a why-mechanism question.
:::

::: summary {#psy-sum}
Neighbouring fund managers have significantly higher holdings and purchase overlap than managers in the same city or media market. Timing, controls and an instrument argue that social interaction, not preferences or community effects, drives this. Stocks neighbours buy together earn more than those they sell, 47 bps a month at the 10% level, and more in opaque stocks.
:::
