---
concept: bf:hirshleifer-low-teoh-2012
title: "Hirshleifer, Low & Teoh (2012): overconfident CEOs as better innovators (the bright side)"
est_minutes: 12
revised: 2026-12-11
revision_note: "New: mock-style (a)/(b)/(c) practice question with a model answer; exam block now cites the mock pattern."
---
:::: pretest {#hlt-pre}
Overconfident CEOs overestimate returns and underestimate risk. Would you expect firms run by them to do more or less innovation, and to be worth more or less?

::: answer
More innovation is plausible, since innovation is risky and its payoff is uncertain. Value is less clear: the paper tests it and finds a positive effect, but only in innovative industries.
:::
::::

::: intuition {#hlt-int src="slides/ABF 3 - CEO Overconfidence.pdf:49,50; readings/S3-3 Hirshleifer, Low & Teoh (2012) - Are overconfident CEOs better innovators.pdf:1,2,3"}
**The puzzle (slide p49, paper p3).** If [[overconfidence|overconfidence]] distorts decisions, why do firms employ overconfident managers and give them leeway? The paper's answer is that overconfidence may offset other undesired traits or agency problems, such as the manager's personal risk aversion. A manager who bears much of the risk of the firm may refuse risky projects that shareholders, who diversify, would want.

**Hypothesis (slide p50, paper pp.2-3).** Overconfident managers overestimate expected cash flow and underestimate risk, so they accept greater risk and invest more in innovative projects, and so achieve more innovation. Innovation suits them: it is risky, challenging and sensitive to the manager's vision, and feedback is ambiguous and deferred. The paper makes no prediction about whether this raises or lowers performance. A rational manager may prefer the reliable "D" in R&D, and a negative effect would mean projects with a poor risk-return trade-off. A positive effect would mean risky but good projects that rational managers avoid.

**Example 1 (real world).** The paper opens with Steve Jobs (p1). BusinessWeek ranked him in 2004 among the greatest innovators of the previous 75 years, and he was almost as famous for his self-confidence. Fortune wrote that "the same traits that make him a great CEO drive him to put his company, and his investors, at risk": the bright and dark side in one person.

**Example 2 (fictional).** A research project costs EUR 10 million and pays EUR 100 million with a true probability of 20%, so its expected payoff is EUR 20 million and its NPV is +EUR 10 million. Diversified shareholders want it. A risk-averse manager, whose job and wealth ride on the firm, shelves it because it fails four times out of five. An overconfident manager who believes the chance is 40% (perceived NPV +EUR 30 million) approves it, and shareholders gain the true +EUR 10 million. The same bias cuts the other way: if the true chance were 5% (NPV -EUR 5 million), the overconfident manager would still approve it. Which effect dominates is an empirical question.
:::

:::: formal {#hlt-formal src="slides/ABF 3 - CEO Overconfidence.pdf:51,52,56,57; readings/S3-3 Hirshleifer, Low & Teoh (2012) - Are overconfident CEOs better innovators.pdf:7,8,38" source=general}
1. [definition] Sample 1993-2003. Confident CEO (Options) equals 1 if the CEO postpones exercising vested options that are at least 67% in the money, and stays 1 afterwards (paper p7). Confident CEO (Press) equals 1 if cumulative "confident" articles exceed cumulative "cautious" ones in major business media (p8). The measures lesson gives details.
2. [definition] Innovation input is R&D divided by book assets. Output is the number of patents and the number of [[patent-citations|citations]] to them (slide p52). The paper adjusts citations for truncation (recent patents have had little time to be cited) and for technology class: Qcitation and TTcitation (p7).
3. [assumption] Causality, step one: firms with innovative opportunities might appoint overconfident CEOs. Overconfidence is persistent but growth opportunities vary over time. So the authors drop the years just after a CEO is appointed, which removes matching in high-growth years. The results hold for long-tenured CEOs (slide p56, paper p38).
4. [economics] Firm value: regressing value on overconfidence is problematic because both could respond to growth opportunities (high-growth firms may hire confident CEOs and also be worth more), so value and overconfidence would be linked even if overconfidence had no effect. An [[instrumental-variable|instrumental variable]] is a variable that captures the part we need (here growth opportunities the firm's own CEO did not create) and affects the outcome only through that channel. The industry price-to-earnings (P/E) ratio serves as this measure of exogenous expected growth, and Tobin's Q (market value over book value of assets) is the outcome (slide p57, paper p4).
5. [assumption] The test is the interaction Confident CEO times industry P/E: do overconfident CEOs turn growth opportunities into higher Q? This needs industry P/E to affect value only through growth opportunities.
::::

::: intuition {#hlt-res src="slides/ABF 3 - CEO Overconfidence.pdf:53,54,55,57,58"}
**Raw means (p53, options measure, before controls).** R&D/assets is 4.59% for confident CEOs against 2.86%, which is 60.5% higher. Patents are 31.98 against 23.43, 36.5% higher. Citations per patent are 2.88 against 2.75, not significant, but Qcitations per patent are 7.02 against 5.96, significant at the 1% level.

**Input (p54).** With controls, confident CEOs raise R&D/assets by 0.392 (t 1.71) and 0.770 (t 3.27) percentage points under the options measure, and by about 1.0 under the press measure (t about 2.5).

**Output (p55).** More citations per patent, but only in [[innovative-industry|innovative industries]]. For log(1+Qcitations per patent), the options coefficient is 0.130 in innovative industries and -0.050 in non-innovative ones. For press it is 0.190 and 0.079.

**Value (p57).** Confident CEO (Options) times industry P/E has a coefficient of 0.067 (t 2.68) on Tobin's Q in the full sample and 0.067 (t 2.23) in innovative industries, but 0.054 (t 1.25) in non-innovative industries. The press interaction is insignificant (0.147, t 1.06). The slide's summary (p58) is that confident CEOs are better innovators per unit of investment, only in innovative industries, and better convert growth opportunities into value.
:::

:::: worked {#hlt-mock src="slides/ABF 3 - CEO Overconfidence.pdf:50,51,53,55,57,58; readings/S3-3 Hirshleifer, Low & Teoh (2012) - Are overconfident CEOs better innovators.pdf:2,3,7,8"}
**Mock-style practice question (written for this app, not from a real exam).** "Overconfidence and innovation. a) What do Hirshleifer, Low and Teoh (2012) find about overconfident CEOs? (3 points) b) Describe how they measure overconfidence and test the effect on firm value, and evaluate the setup critically. (4 points) c) Why might overconfidence be good for innovation? (2 points)"

**a)** Confident CEOs invest more in R&D (R&D/assets of 4.59% against 2.86% in the raw means) and get more patents and more citations per patent, but only in innovative industries. They also turn growth opportunities into higher firm value: Confident CEO (Options) times industry P/E is 0.067 (t 2.68) on Tobin's Q.

**b)** Two measures: Options (a CEO who postpones exercising vested options at least 67% in the money) and Press (more "confident" than "cautious" articles). For value, regressing Q on overconfidence is problematic because growth opportunities may drive both, so they interact overconfidence with industry P/E as a measure of exogenous growth. Critique: the two measures disagree (61.08% of observations are overconfident under Options, 8.12% under Press); the press may favour positive stories (they control for total mentions, but a word count is a noisy proxy); the press interaction with P/E is insignificant; the result holds only in innovative industries; and the P/E instrument may carry information other than growth.

**c)** Innovation is risky and its payoff uncertain, so a risk-averse manager who bears much of the firm's risk may refuse projects that diversified shareholders want. An overconfident manager overestimates cash flow and underestimates risk, so she accepts them. The paper makes no prior prediction about value: a positive effect means good risky projects that rational managers avoid.

::: why Why does the result appear only in innovative industries?
Where innovation matters, risky projects are the ones with large payoffs, so willingness to bear risk pays. Elsewhere the same bias can lead to projects with a poor risk-return trade-off (the coefficient on citations is 0.130 in innovative industries and -0.050 in non-innovative ones).
:::
::::

::: breaks {#hlt-breaks src="slides/ABF 3 - CEO Overconfidence.pdf:51,57; readings/S3-3 Hirshleifer, Low & Teoh (2012) - Are overconfident CEOs better innovators.pdf:2,3,7,8,38"}
**Critique.**
- **Measures disagree (slide p51).** The options measure classifies 61.08% of observations as overconfident, the press measure only 8.12%. The slide raises the discrepancy without answering it. The options measure is also less precise than Malmendier and Tate's (paper p7).
- **Press bias (p8).** The press may favour positive stories, so heavily covered CEOs could look "confident" just from attention. The authors control for the total number of mentions (TotalMention); the press coefficient on R&D stays significant (about 1.0, t about 2.5) while TotalMention itself is insignificant (slide p54). A word count is still a noisy proxy for a belief.
- **Only innovative industries (p55, p57).** The result cannot be generalised to all firms. The press-times-P/E interaction is insignificant (p57).
- **Volatility confound (p38).** The authors address the worry that the results reflect risk-taking in general and not overconfidence.
- **Instrument validity.** Industry P/E may carry information other than growth opportunities.
:::

::: connections {#hlt-conn src="slides/ABF 3 - CEO Overconfidence.pdf:24,67; readings/S3-3 Hirshleifer, Low & Teoh (2012) - Are overconfident CEOs better innovators.pdf:38"}
**Dark versus bright side (p67).** Lecture 3 concludes with two opposite effects: investment distortions and value-destroying deals (dark), against counteracting risk aversion and more innovation and value (bright). The paper itself cites Malmendier and Tate's (2008) negative acquisition reactions as the dark side (p38). Slide p24 asked you to hold a thought about leverage and risk: the same willingness to bear risk that makes miscalibrated CFOs borrow more is what lets overconfident CEOs take on risky innovation. Common mistake: saying overconfidence is simply good or bad. The answer depends on the industry.
:::

:::: check {#hlt-chk}
1. Name the input and two output measures of innovation.

::: answer
Input: R&D/assets. Outputs: patent count and patent citations (slide p52).
:::

2. Why not simply regress firm value on CEO overconfidence?

::: answer
Growth opportunities may drive both, so the estimate would be biased. The paper uses industry P/E as an instrument for growth (p57).
:::

3. Suppose the effect were driven by firms appointing overconfident CEOs when growth is high. What would dropping early-tenure years do, and what do the authors find?

::: answer
It would remove the effect, since the matching happens at appointment. The results hold for long-tenured CEOs, consistent with a causal impact (p56).
:::
::::

::: exam {#hlt-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; for lecture 3 it chose Q3 on Ben-David et al., but any required paper can be the one asked, so be ready to do the same for this one. Prepare (a) the main finding (more innovation per unit of R&D, only in innovative industries, higher value from growth), (b) the measures and the P/E test with critique (slide p51's measure discrepancy is flagged as a prompt), (c) why overconfidence may help innovation, and the dark versus bright contrast (p67). Closed book (lecture 1 p5).
:::

::: summary {#hlt-sum}
Hirshleifer, Low and Teoh find that confident CEOs invest more in R&D and get more patents and citations per patent, but only in innovative industries. Using industry P/E as an instrument for growth opportunities, they find these CEOs turn growth into higher firm value. Critique centres on the two measures disagreeing (61.08% against 8.12%), press bias, and instrument validity.
:::
