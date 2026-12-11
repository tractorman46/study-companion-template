---
concept: bf:plan-sponsor-delegation
title: "The chain of delegation in retirement investing: plan sponsors, consultants, and why sponsors delegate and prefer active managers (Lakonishok, Shleifer & Vishny 1992)"
est_minutes: 5
---
:::: pretest {#psd-pre}
Pension executives are trained professionals. Would you expect them to choose investments rationally? Why might they not?

::: answer
One would expect so, but the slides warn that this is not always the case. Their incentives (blame, job security) can distort choices, as the lesson shows.
:::
::::

::: intuition {#psd-int src="slides/ABF 6 - Institutional Investors.pdf:14,15,16,17,18; readings/S6-1 Goyal & Wahal (2008) - Selection and termination of investment management firms.pdf:2,5"}
**Expectation.** Institutions are seen as sophisticated: trained in portfolio analysis, with more time and skill, so we expect competent, rational trading (slide 14).

**The chain** (slide 15). Retirement money passes through five links, and each handover can add an agency problem:

```mermaid
flowchart LR
  A[Beneficiaries] --> B[Plan sponsor]
  B --> C[Consultants]
  C --> D[Asset management firms]
  D --> E[Asset managers]
```

The plan sponsor is usually the employer. It selects investment options, handles administration and ensures legal compliance (slide 16). Pension funds are among the largest investors: ABP manages EUR 465 billion for 2.80 million participants (slide 17).

**Why delegate? (LSV 1992, slide 18).** Corporate sponsors prefer outside managers to internal management because outside firms become scapegoats for poor performance. They hire consultants to share responsibility. They also prefer active over passive management. Why? Indexing would leave internal staff and consultants little to do, so their jobs depend on active management. This is an agency problem: the executives' interest (keeping their jobs) differs from the beneficiaries' (returns net of costs).

**The result.** The executives' main job becomes hiring and firing asset management firms. These decisions are distorted by agency conflicts and biases such as performance chasing, the same tendency seen in fund flows ([[performance-flow-relation|performance-flow relation]], lecture 5). Goyal and Wahal test whether this hiring and firing adds value.
:::

:::: check {#psd-chk}
1. Name the five links in the chain of delegation.

::: answer
Beneficiaries, plan sponsor, consultants, asset management firms, asset managers.
:::

2. Suppose a sponsor switched fully to index funds. Why would that threaten internal staff and consultants?

::: answer
Indexing needs no manager selection or advice, so their work and jobs would shrink. This is why they favour active management.
:::
::::

::: exam {#psd-exam}
Likely as context for a question on Goyal and Wahal (part c: why do sponsors keep hiring and firing?). Know scapegoats, shared responsibility and job preservation.
:::

::: summary {#psd-sum}
Retirement savings pass from beneficiaries through sponsors, consultants and firms to managers. Sponsors delegate to shift blame and prefer active management because indexing would make their staff redundant. Their main job then becomes hiring and firing, which is distorted by agency conflicts and performance chasing.
:::
