---
concept: emf:bernstein-korteweg-laws-2017
title: "Bernstein, Korteweg & Laws (2017): Attracting early-stage investors"
est_minutes: 5
pending_sources:
  - "Bernstein, Korteweg & Laws (2017), Attracting Early-Stage Investors: Evidence from a Randomized Field Experiment"
---
:::: pretest {#bkl-pre}
Why can't we learn what investors value in a startup just by looking at which startups received funding?

::: answer
Real deals show only the startups that got funded, mixing what investors like with what happened to be on offer. The lesson shows how randomising the information removes this.
:::
::::

::: intuition {#bkl-int src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:36,37,38,39,41,42,43,44,45"}
Bernstein, Korteweg and Laws (2017), working with AngelList, a site that matches entrepreneurs with venture capital investors, ask which startup characteristics causally drive investors' initial interest: the founding team, traction (users, sales) or existing investors. Ordinary data only contain real deals, not potential deals, and the startups on offer are not random, so [[omitted-variable-bias|omitted variables]] could drive both what is shown and what is funded. The authors instead ran a [[field-experiment|field experiment]]: AngelList emails to investors randomly varied which of the three information types appeared, a clean case of [[random-assignment|random assignment]]. The outcome was a click on "View", a measure of interest. The slides give the sample as 17,000 emails to 4,500 investors (p.39 of the deck) and as 16,981 emails sent, with 2,925 active investors (p.42 of the deck). They do not reconcile these, so take the figures as stated. Of the 16,981 emails, 48.2% were opened, about 8,185.

The deck (p.41) gives a simple example for the startup Faraday Bicycles. Email 1, team plus investors, has a click rate of 17%. Email 2, team only, has 16%. Email 3, investors only, has 15%. The team effect is 17 − 15 = 2 percentage points (pp), the difference between two shares measured in per cent; the investors effect is 17 − 16 = 1 pp. Because the same startup appears in every email, only the information shown differs.

In the full results (p.44 of the deck), the base click rate is 16.5%. Showing the team raises it by 2.2 pp, about a 13.3% relative increase (2.2 / 16.5). Investors add 1.0 pp and traction 1.6 pp. Each effect has an error bar, the range of plausible values; hypothesis tests come in lecture 2. Only the team's range excludes zero, so only that effect is clearly distinguishable from no effect.

Why does the team matter? The slides offer two readings: operational capabilities (execution, adaptability) and credible signalling (commitment, outside options). Specialised investors, who know the sector, react equally strongly to team information. That suggests the effect is not just signalling to the uninformed but the genuine value of human capital.
:::

:::: check {#bkl-chk}
1. In the Faraday example, why is 17 − 15 the team effect?

::: answer
Both emails show the investors information, so the only difference is the team information: team plus investors minus investors only.
:::
::::

::: exam {#bkl-exam}
Expect to be asked what was randomised, why that gives a causal reading, and what the main result is. Each lecture ends by applying the method to a published paper (closed book, no calculators).
:::

::: summary {#bkl-sum}
AngelList emails randomly varied the team, traction and investors information, with clicks measuring interest. Team information raised clicks by 2.2 pp on a 16.5% base, and only its range excludes zero. Equal reactions from specialised investors point to the value of human capital.
:::
