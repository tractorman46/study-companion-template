---
concept: bf:goyal-wahal-2008
title: "Goyal & Wahal (2008): plan sponsors hire past winners and fire for many reasons, and the switches add nothing"
est_minutes: 12
---
:::: pretest {#gw-pre}
Plan sponsors hire investment managers who did very well in the past. What would you expect their performance to be after hiring, and why?

::: answer
If past returns signalled skill, good performance would continue. The paper finds that post-hiring excess returns are statistically flat. The lesson shows why this suggests luck rather than skill.
:::
::::

::: intuition {#gw-int src="slides/ABF 6 - Institutional Investors.pdf:19,21; readings/S6-1 Goyal & Wahal (2008) - Selection and termination of investment management firms.pdf:1,2"}
**Research question.** US plan sponsors (corporate and public plans, endowments, foundations) hand money to outside investment management firms. The paper asks (slide 19): why do sponsors hire and fire, past performance or other reasons? And do these decisions create value?

**Why it matters.** Plan sponsors delegate about USD 6.3 trillion (GW p1-2). If their choices are driven by past returns and agency motives, a large amount of retirement money is exposed to costly, pointless switching. Slide 21 asks the key question: is hiring on past performance a good strategy, or is it luck being mistaken for skill?
:::

:::: formal {#gw-formal src="readings/S6-1 Goyal & Wahal (2008) - Selection and termination of investment management firms.pdf:3,4,5; slides/ABF 6 - Institutional Investors.pdf:19,26"}
1. [definition] Data: 8,755 hiring decisions by 3,417 plan sponsors (1994-2003), covering USD 627 billion of mandates, and 869 firing decisions by 482 sponsors (1996-2003) (GW p3).
2. [definition] The unit of analysis is the investment management firm, not the individual manager (GW p3, footnote 3).
3. [definition] Performance is measured as cumulative excess returns over the benchmark: the firm's return minus the return of a comparable benchmark index, added up over up to 3 years before and 3 years after the event (GW p3).
4. [definition] A round trip is a sponsor firing one firm and hiring another. The authors built 412 round trips by hand (GW p4), because sponsors coordinate firing and hiring in many complicated ways, so the pairs cannot be matched mechanically.
5. [economics] A round trip compares the firm the sponsor chose with the firm it gave up, over the same period, so it directly tests whether the sponsor's switch was a good one (slide 26).
6. [assumption] The firing sample is representative, although firings are underreported because the data sources serve managers seeking business and sponsors are reluctant to report firings (GW p3).
::::

::: intuition {#gw-res src="slides/ABF 6 - Institutional Investors.pdf:22,23,24,25,26,27"}
**Hiring** (slide 22). Before hiring (years -3 to 0) the excess return is 10.39% (SE 1.87). After hiring it is 0.42 (0.61) over 0-1 years and 1.88 (1.11) over 0-3 years: statistically flat. Domestic equity: 12.54 before, 0.77 after (0-3). International equity is the exception, 9.00 after, mostly from the older part of the sample.

**Post-hiring regression** (slide 23). The coefficient on the pre-hiring return is -0.17, so past winners do not do better ("no skill signal"). Log plan size is +0.61, so bigger plans select better. The expected value of using a consultant is +2.02, but consultant x plan size is -0.64, so consultants help only smaller sponsors. Consultant use is 73% for headline-risk-sensitive sponsors, 58% neutral and 49% resistant (slide 20).

**Firing** (slides 24-25). Managers are fired for many reasons, not only poor performance. Pre-firing returns (-3 to 0): all firings 0.33, performance-related -4.14 (1.26), regulatory action -2.98, merger +6.86. Only poor performance and regulatory actions have negative returns.

**Round trips** (slide 26). Before the switch, hired minus fired is 9.52 (SE 2.47). After it, the difference is -0.48 (0.78) over 0-1 years and -1.03 (1.14) over 0-3 years: not significant, so the fired firms do just as well as the new ones.

**Costs** (slide 27). Switching costs are up to 2% of the mandate; GW p5 reports practitioner estimates of 2-5% of the portfolio and a large transition manager's private estimate of 1-2%. Transition managers handle about USD 2 trillion a year, so they and consultants profit.
:::

:::: worked {#gw-work src="slides/ABF 6 - Institutional Investors.pdf:22,26,28; readings/S6-1 Goyal & Wahal (2008) - Selection and termination of investment management firms.pdf:5"}
**Mock-style practice question (written for this app, not from a real exam).** "Plan sponsors. a) What do Goyal and Wahal find about returns before and after plan sponsors hire managers? (2 points) b) Describe the round-trip test and what it shows. Why is it a better test of sponsors' decisions than post-hiring returns alone? (4 points) c) Why do plan sponsors keep making these costly switches? (2 points)"

**a)** Managers are hired after very high excess returns (10.39% over the previous 3 years). Afterwards, excess returns are statistically indistinguishable from zero (1.88%, SE 1.11, over 3 years). Sponsors chase past returns, which do not predict future ones.

**b)** A round trip is a sponsor firing one firm and hiring another (412 of them). Before the switch, the hired firm beat the fired one by 9.52% (SE 2.47). After the switch, the difference is -0.48 (0-1 yrs) and -1.03 (0-3 yrs), both insignificant, so the fired firms would have done just as well. It is better than post-hiring returns alone because zero excess return after hiring does not say whether the switch was worthwhile. The alternative the sponsor gave up is the right comparison, and the switch also costs money (up to 2% of the mandate).

**c)** Slide 28 gives three explanations. Overconfidence: sponsors believe they can time hiring and firing. Job preservation: executives must show they are doing something (an agency problem). Long-run value: the switches may pay off beyond the sample window, which would be rational.

::: why Why does a zero post-hiring return not prove the hiring was irrational?
Some persistence in performance exists (GW p5), so hiring on past returns can be justified ex ante. Zero excess return after hiring shows that, on average, sponsors have no timing ability (GW p5), not that their rule was unreasonable when they applied it.
:::
::::

::: breaks {#gw-breaks src="slides/ABF 6 - Institutional Investors.pdf:28; readings/S6-1 Goyal & Wahal (2008) - Selection and termination of investment management firms.pdf:5,39"}
**Mechanism.** The three explanations on slide 28: overconfidence (a behavioural bias), job preservation (agency), and a rational long-run payoff. The paper cannot tell them apart: the evidence fits the first two, and it cannot rule out the third, because returns are tracked for only 3 years.

**Critique.**
- *Hiring on past returns is "not necessarily irrational"* (GW p5): some persistence exists, so the sponsor's rule has an ex ante justification. Slide 22 says flat returns "support" overconfidence; the paper is more careful.
- *Terminations may discipline incumbents* (GW p39): the threat of firing may keep managers competitive, a benefit the paper does not measure.
- *Transition costs are not observed directly:* only estimates exist (up to 2% on slide 27; 2-5% from practitioners and 1-2% from one transition manager in GW p5).
- *Selection of reported terminations:* firings are underreported (GW p3), so the sample may not be representative.
- *Benchmark choice:* excess returns depend on the benchmark, so the result is a joint test of the benchmark and the claim ([[joint-hypothesis-problem|joint hypothesis problem]]).
- *3-year horizon:* long-run value beyond three years is not tested.
:::

::: connections {#gw-conn src="slides/ABF 6 - Institutional Investors.pdf:21,28,64; readings/S6-1 Goyal & Wahal (2008) - Selection and termination of investment management firms.pdf:4,5"}
**Course links.** It is the same behaviour as fund flows chasing returns (lecture 5, [[performance-flow-relation|performance-flow relation]]), now by professionals. It relates to skill versus luck (slide 21), to [[overconfidence|overconfidence]] (lecture 3), and to the agency story of LSV 1992 ([[plan-sponsor|plan sponsors]] as scapegoat-seekers). GW footnote 4 notes the parallel with Odean (1998) for retail investors. The lecture conclusion (slide 64): past performance as an idea source destroys value, with no predictive ability.

**Common mistakes.** Saying fired managers do worse after firing (the paper finds they do about as well as the replacements). Reading the insignificant -1.03 as "hired firms do worse": it is statistically indistinguishable from zero.
:::

:::: check {#gw-chk}
1. What is the pre-hiring and post-hiring (0-3 years) excess return in the full sample?

::: answer
10.39% (SE 1.87) before and 1.88% (SE 1.11) after, which is statistically flat.
:::

2. What does the round-trip result (-1.03, SE 1.14) tell us?

::: answer
Newly hired firms did not beat the fired ones after the switch. The gap is not significant, so sponsors paid switching costs for nothing.
:::

3. Suppose the paper had found that firings only happen after poor performance. Which of the paper's claims would change?

::: answer
The claim that sponsors fire for many reasons. The pre-firing returns table (slide 25) shows mergers (+6.86) and reorganisations among the causes.
:::
::::

::: exam {#gw-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; for lecture 6 it chose Fang et al. (Q5), but any required paper can be the one asked. Be ready for (a) the main finding, (b) the round-trip evidence and critique, (c) why sponsors do it.
:::

::: summary {#gw-sum}
Sponsors hire after large excess returns (10.39%), but post-hiring returns are flat (1.88%, insignificant). They fire for many reasons, and round trips show fired firms do as well as the new ones, while switching costs up to 2% of the mandate. Overconfidence, job preservation or long-run value could explain it.
:::
