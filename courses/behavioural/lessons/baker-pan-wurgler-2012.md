---
concept: bf:baker-pan-wurgler-2012
title: "Baker, Pan & Wurgler (2012): the 52-week high as an anchor in M&A offer prices"
est_minutes: 12
revised: 2026-12-11
revision_note: "Added a mock-style (a)/(b)/(c) worked question with model answer; exam block now follows the mock."
---
:::: pretest {#bpw-pre}
A target's share price was USD 100 six months ago and is USD 70 today. A bidder offers USD 85, a 21% premium on today's price. Should the target's board care that the price was once USD 100? Should the market care?

::: answer
Under efficient markets, no: today's price already contains all information, so an old peak tells us nothing. The paper shows that the old peak nevertheless shapes offers, acceptance and bidder returns. This is [[anchoring|anchoring]].
:::
::::

::: intuition {#bpw-int src="slides/ABF 2 - Corporate Finance - M&A.pdf:40,41,42,43,44; readings/S2-2 Baker, Pan & Wurgler (2012) - Reference point prices and M&A.pdf:1,2,3"}
**Question and challenge.** Textbooks say the offer price starts from the value of synergies and is split by bargaining power. In practice valuing a company is subjective, so the right price is only a broad range, and psychology can fill the gap (paper p.2). The authors propose that salient but largely irrelevant reference prices matter: the target's recent peaks, above all the [[fifty-two-week-high|52-week high]], which is routinely reported in the financial press. This challenges the efficient-market view that historical prices should be irrelevant (slide 41).

**Why both sides use it** (slide 42, paper pp.3-4). Target side: investors and boards consult recent peaks as a mental shortcut; managers use the peak to improve their negotiating position and to protect against lawsuits for accepting too little. Bidder side: it is a valuation input and a way to justify the price to their own shareholders and raise the chance of acceptance. Because the peak is common to all parties, unlike each shareholder's own purchase price, everyone can coordinate on it.

**Data and method.** The paper uses public offers (from Thomson) for listed targets, with the 52-week high measured over the year ending 30 days before the announcement (Fig. 2 caption, p.9). The first test looks at where offer prices fall relative to the high.

**Result 1: offers cluster at the peak.** The density of (offer minus 52-week high) has a sharp spike exactly at zero (slide 43). In frequency terms it rises to about 65 just below zero, then jumps to about 90-100 just above it (slide 44). The paper stresses that there is often no "adjustment" away from the anchor at all (p.2).

**Example 1 (numeric, fictional).** Target at USD 70 with a 52-week high of USD 100. A bidder with a synergy-based value of USD 85 could offer USD 85. The anchoring pattern predicts a pull toward USD 100: the bid is raised, because an offer below the peak is easy for the target's board to call too low, and an offer at or above it is easy to defend.

**Example 2 (real world).** In April 2010, the head of investment banking at JP Morgan said many S&P 500 companies were within 10% of their 52-week highs, so sellers believed they could get fair value while buyers did not have to pay large premiums (paper pp.6 and 20).
:::

::: visual {#bpw-vis src="slides/ABF 2 - Corporate Finance - M&A.pdf:45,46,47"}
Slide numbers (t-statistics in parentheses):

| Test | Result |
|---|---|
| Offer premium on 52-week high, linear | $b=0.096$ (5.81) |
| Piecewise: high up to 25% above price / 25-75% / above 75% | $b_1=0.329$ (7.19), $b_2=0.100$ (2.60), $b_3=0.071$ (2.25) |
| Probit of deal success, coefficient on the dummy for an offer above the 52-week high | 0.044 (t 2.82) in model 1 (N 6,210); 0.064 (t 3.68) in model 2, with controls (N 3,340) |
:::

:::: worked {#bpw-mock src="slides/ABF 2 - Corporate Finance - M&A.pdf:42,43,44,45,46,47,48; readings/S2-2 Baker, Pan & Wurgler (2012) - Reference point prices and M&A.pdf:2,3,4,14,16,17"}
**Mock-style practice question (written for this app, not from a real exam).** "Anchoring in M&A. a) What do Baker, Pan and Wurgler find about the role of the target's 52-week high in M&A? (3 points) b) Which evidence do they give that the 52-week high affects deal outcomes, and what is the main alternative explanation? (4 points) c) Why would both target and bidder use the 52-week high? (2 points)"

**a)** The 52-week high acts as an anchor. Offer prices cluster at the high (a sharp spike at zero in the density of offer minus high), a 10% higher high goes with a 3.3% higher premium, and deals succeed more often when the offer passes the high (4.4 to 6.4 percentage points). Bidders' announcement returns are 2.45% lower per 10% anchor-driven premium.

**b)** Deal success is 69.9% below the high and 78.3% above, and controlling for a quartic polynomial of the offer price leaves a discontinuous jump when the offer crosses the high. The alternative is that the high proxies for synergies the target could realise. This is rejected because the market index's 52-week high also raises offers, and a market peak cannot be recovered by better management of one target. A falsification test shows the high matters beyond the 90th-percentile price. A critique: without knowing fundamental value, the paper cannot say that an anchor-driven bid is overpayment (p.14).

**c)** Target side: shareholders and boards use the peak as a mental shortcut, and managers use it to negotiate and to protect themselves against lawsuits for accepting too little. Bidder side: it is a valuation input and a way to justify the price to their own shareholders and raise the chance of acceptance. The peak is common to all, so everyone can coordinate on it.

::: why Why does the discontinuity at the 52-week high suggest anchoring rather than fundamentals?
Nothing about fundamental value changes when an offer moves from just below the high to just above it, yet success jumps by 4.4 to 6.4 percentage points. A reference point that matters to the parties explains the jump.
:::
::::

::: breaks {#bpw-breaks src="slides/ABF 2 - Corporate Finance - M&A.pdf:45,46,47,48,49; readings/S2-2 Baker, Pan & Wurgler (2012) - Reference point prices and M&A.pdf:2,14,16,17,19"}
**Offer price (p.2).** A 10% higher 52-week high goes with a 3.3% higher offer premium, which is the piecewise slope $b_1=0.329$ for typical highs. The slope falls to 0.100 and 0.071 when the high is far above the current price, since a bid at a very distant peak is too expensive to match.

**Alternative explanation, rejected (p.2).** The high might proxy for an unobserved synergy ("the target could return to its peak with better management"). But the market index's 52-week high also raises offers, and a market peak cannot be recovered by changing management. A falsification test shows the 52-week high matters beyond the 90th-percentile price, which is highly correlated with it (p.14).

**Deal success (slides 46-47, paper p.17).** Success probability is 69.9% for offers below the high and 78.3% above (p.16). Controlling for a quartic polynomial of the offer price, the dummy $c$ gives a discontinuous rise of 4.4 to 6.4 percentage points when the offer just passes the high. This has real effects on which firms get bought, so capital is reallocated because of a reference point and not because of fundamentals.

**Bidder returns (slide 48, paper p.2).** Shareholders see the overpayment: the bidder's announcement return is 2.45% lower for each 10% increase in the part of the premium explained by the 52-week high.

**Size of the transfer (paper pp.14, 19).** Treating the anchor-driven part of the premium as arbitrary, the transfer is USD 116 billion across 4,853 completed deals, USD 24.0 million per deal, or 9.6% of total offer premiums. Using the bidder announcement returns instead gives USD 140.9 million per deal (USD 430.0 billion across 3,050 deals), 5.1 times as much. The slide's range of USD 24.0 to 140.9 million per deal is these two estimates. The paper notes both are subject to considerable error.

**Limits.** The paper cannot tell whether an anchor-driven bid is overpayment without knowing fundamental value (p.14). Offers are public first bids, after a possibly private auction (p.14 footnote).
:::

::: connections {#bpw-conn src="slides/ABF 2 - Corporate Finance - M&A.pdf:49,65; readings/S2-2 Baker, Pan & Wurgler (2012) - Reference point prices and M&A.pdf:2,20,22"}
**Merger waves.** The paper links its result to waves: when the market has risen, more targets trade near their peaks, so the anchor is cheaper for bidders to meet and easier for targets to accept. Its tests use quarterly merger counts from 1973 to 2007 and find that a market whose 52-week high is far above its current level has fewer mergers. A 10% increase in the market high goes with about five basis points lower merger probability, against an unconditional 77 (p.22). The authors call this link more speculative, because the time-series tests are less refined (pp.2, 22). Compare with the valuation story of the previous paper: a different driver of the same waves.

**Place in the course.** Slide 65 gives the practical lesson: to complete a merger, use the 52-week high to set the offer. Common mistakes: calling the anchor "irrational" without the alternative tests, and mixing the two million-per-deal figures.
:::

:::: check {#bpw-chk}
1. Name the three effects of the 52-week high that the slides report, with one number each.

::: answer
Offer premium: a 0.329 slope for typical highs. Deal success: +4.4 to 6.4 percentage points when the offer exceeds the high. Bidder return: -2.45% per 10% anchor-driven premium.
:::

2. Suppose the 52-week high only reflected synergies the target could realise. What would the market index's 52-week high do to offers, and what does the paper find?

::: answer
Nothing: the market's peak is unrelated to a single target's management. The paper finds it still raises offers, which counts against the synergy explanation.
:::
::::

::: exam {#bpw-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; lecture 2's mock question was Q2 on Rhodes-Kropf et al., so this paper is more likely to appear as a part of a question or as a slide topic than as the whole question. Be ready for (a) the main finding (offers cluster at the 52-week high, and it raises premiums), (b) the success discontinuity and why the synergy explanation fails, (c) why target and bidder both use the high. Closed book: know the direction of each effect and the main numbers.
:::

::: summary {#bpw-sum}
The target's recent peak, especially the 52-week high, anchors offer prices: offers pile up at the peak, and the probability of success jumps by 4.4 to 6.4 percentage points when the offer passes it. Bidder shareholders see the overpayment, with a 2.45% lower announcement return for each 10% anchor-driven premium. Bidders find the peak easier to meet after market rises, which links anchoring to merger waves.
:::
