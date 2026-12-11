---
concept: bf:malmendier-tate-2005
title: "Malmendier & Tate (2005): CEO overconfidence and investment-cash flow sensitivity"
est_minutes: 12
revised: 2026-12-11
revision_note: "New: mock-style (a)/(b)/(c) practice question with a model answer; exam block now cites the mock pattern."
---
:::: pretest {#mt-pre}
Suppose some CEOs are overconfident about their own firm. Would you expect them to invest more, or less, than a rational CEO? And does the answer depend on how much cash the firm has?

::: answer
Overconfident CEOs overestimate returns and think the market undervalues their stock. They overinvest when cash is plentiful and cut back when they would need to issue equity. So investment depends on cash flow more than it should. The paper tests exactly this.
:::
::::

::: intuition {#mt-int src="slides/ABF 3 - CEO Overconfidence.pdf:32,33; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:1,2,3"}
**Question.** Investment is known to respond to internal cash flow. The standard stories are agency (managers overinvest to build empires when cash is free; the [[free-cash-flow-problem|free-cash-flow problem]]) and asymmetric information (when insiders know the stock is undervalued, they restrict external financing, and cash flow reduces the distortion). MT add a third: the CEO is [[overconfidence|overconfident]] (paper pp.1-2, slide p32).

**Mechanism.** A CEO with the [[better-than-average-effect|better-than-average]] bias overestimates the returns of the firm's projects. She also thinks the market undervalues her firm, so external equity looks too expensive. She overinvests when internal funds suffice, and underinvests when she would need new equity. The sign of the distortion is unclear, but the link between investment and cash flow is positive (slide p33). It should be strongest in [[equity-dependent-firm|equity-dependent firms]], those without spare debt capacity (slide p33).

**Evidence base.** 477 large US firms, 1980-1994, with CEOs classified from their option and stock behaviour; late exercisers do not earn abnormal returns (paper p.3). The measures are described in the measures lesson.
:::

:::: formal {#mt-formal src="readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:5,6,19" examined=no}
For understanding, not reproduction. Course exam questions are short open questions.

1. [definition] Assets $A$, cash flow $C$, riskless debt capacity $D < A$, investment $I$, expected return $R(I)$ with $R'>0$, $R''<0$.
2. [assumption] The overconfident CEO perceives the return as $R(I)(1+\Delta)$, with $\Delta=0$ for a rational CEO. Equity is the only security on whose price they disagree.
3. [definition] [[first-best-investment|First-best]] $I_{FB}$ solves $R'(I_{FB})=1$. The overconfident target $\hat I$ solves $R'(\hat I)=1/(1+\Delta)$, so $\hat I > I_{FB}$.
4. [economics] Lemma 1: a rational CEO invests $I_{FB}$. An overconfident one invests $\hat I$ if $C+D \ge \hat I$, and something between $I_{FB}$ and $\hat I$ if $C+D<\hat I$.
5. [economics] Proposition 1: rational investment does not depend on $C$; overconfident investment strictly increases in $C$ when $C+D<\hat I$.
6. [definition] Test, regression (5): $I_{it}=\beta_1+\beta_2 Q_{it-1}+\beta_3 C_{it}+X'_{it}B_4+\beta_5\Delta_{it}+\beta_6 C_{it}Q_{it-1}+C_{it}X'_{it}B_7+\beta_8 C_{it}\Delta_{it}+\varepsilon_{it}$. The key coefficient is $\beta_8>0$ on cash flow times the overconfidence measure.
::::

:::: worked {#mt-work src="readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:5,6; slides/ABF 3 - CEO Overconfidence.pdf:33"}
**Worked example (fictional numbers).** $R(I)=20\sqrt I$ (USD m), so $R'(I)=10/\sqrt I$. Rational: $10/\sqrt I=1$ gives $I_{FB}=100$. With $\Delta=0.2$: $10/\sqrt I=1/1.2$ gives $\hat I=(10\times1.2)^2=144$.

1. If $C+D\ge144$, the overconfident CEO invests 144 whatever $C$ is: overinvestment of 44.
2. If $C+D=120<144$, she invests between 100 and 144, and more as $C$ rises (Lemma 1, Proposition 1). She sees new equity as underpriced, so only cash and safe debt are "fair" funds.
3. A rational CEO invests 100 whatever $C$ is.
4. **Conclusion:** only the overconfident CEO's investment responds to cash flow, and only when constrained.

::: why Why does the pecking order matter here (slide p33)?
Equity-dependent means no spare debt capacity, so internal cash is the only fairly priced source left. That is why the cash-flow link bites hardest there.
:::
::::

:::: worked {#mt-mock src="slides/ABF 3 - CEO Overconfidence.pdf:33,40,41; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:3,4,19"}
**Mock-style practice question (written for this app, not from a real exam).** "CEO overconfidence and investment. a) What do Malmendier and Tate (2005) find about overconfident CEOs and investment? (3 points) b) Describe and critically evaluate their empirical setup. (4 points) c) Why is the effect strongest in equity-dependent firms? (2 points)"

**a)** Investment of firms with overconfident CEOs is more sensitive to cash flow than that of other firms. The interaction is significant (for example Holder 67 times cash flow is 0.2339, t 4.70, with firm fixed effects and controls), and it is concentrated in equity-dependent firms: Longholder times cash flow is 0.4990 (t 3.52) in the most constrained quintile, with the other quintiles insignificant.

**b)** Setup: 477 large US firms, 1980-1994; CEOs are classified as overconfident from their option and stock behaviour (for example Longholder, Holder 67), and capex over assets is regressed on cash flow interacted with the measure, so the key coefficient is $\beta_8 > 0$. Critique: the measure may reflect something other than overconfidence (inside information, risk tolerance, taxes), though the alternatives mostly fail, for example risk tolerance predicts lower sensitivity; boards may select or reward overconfident CEOs (endogeneity, flagged by the authors); the sample is large US firms only; and agency and asymmetric information also predict a positive cash-flow link, so the CEO-level measure is what separates the stories.

**c)** An overconfident CEO overestimates returns and thinks the market undervalues the firm, so outside equity looks too costly. Equity-dependent firms have no spare debt capacity, so internal cash is the only fairly priced source and investment tracks it closely.

::: why Why does a positive investment-cash flow link not by itself show overconfidence?
Agency (empire building with free cash) and asymmetric information also predict it. The paper's separating evidence is that the sensitivity is higher for CEOs with the overconfidence measure, and that it is concentrated in equity-dependent firms.
:::
::::


::: intuition {#mt-res src="slides/ABF 3 - CEO Overconfidence.pdf:40,41,43; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:1,3"}
**Results.** The dependent variable is capex over total assets. Holder 67 times cash flow is 0.1648 (t 3.39) in one specification and 0.2339 (t 4.70) with firm fixed effects and controls (slide p40). Longholder and Net buyer give similar results. Splitting by the [[kaplan-zingales-index|Kaplan-Zingales index]] of equity dependence, the effect is significant only in the most constrained quintile: Longholder times cash flow is 0.4990 (t 3.52), while quintiles 2-5 are insignificant (slide p41). It also appears among the youngest, smallest, lowest-dividend and low-credit-rating firms. These firms have the least debt capacity, so they are the equity-dependent ones. CEOs with finance education show lower sensitivity (paper p.3; slide p43).
:::

::: breaks {#mt-breaks src="readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:3,4,19,35; slides/ABF 3 - CEO Overconfidence.pdf:42"}
**Mechanism.** Overconfidence raises perceived returns and the perceived cost of outside equity, so cash flow becomes a binding constraint only when debt capacity is used up. Predictions: higher sensitivity for overconfident CEOs (1), and stronger in equity-dependent firms (2).

**Critique.**
- **Endogeneity.** Boards may select or reward overconfident CEOs, so the measure may proxy for something about the firm. The authors flag this (p.4). The Longholder result survives their other controls (p.35).
- **Measure validity.** Holding options may reflect something other than overconfidence. Alternatives (inside information, signalling, risk tolerance, taxes, procrastination) are discussed in the measures lesson and mostly fail: for example, risk tolerance predicts lower, not higher, sensitivity (p.19).
- **Sample.** 477 large US firms, 1980-1994; Holder 67 observations fall to 1,058. External validity to smaller or later firms is open.
- **Observationally similar.** Agency and asymmetric information also predict positive cash-flow sensitivity, so the paper's separating evidence is the CEO-level measure, not the sign alone (pp.1-2).
:::

::: connections {#mt-conn src="slides/ABF 3 - CEO Overconfidence.pdf:43,44,45; readings/S3-2 Malmendier & Tate (2005) - CEO overconfidence and corporate investment.pdf:4"}
The same Longholder measure is used in the dark-side evidence on mergers (Malmendier and Tate 2008, slides p44-45), and the paper's policy point is that high-powered incentives or disclosure may not suffice, so an active board or limits on internal funds are needed (p.4). Typical mistakes: saying overconfident CEOs always overinvest (the sign is unclear), and ignoring the equity-dependence split.
:::

:::: check {#mt-chk}
1. What does coefficient $\beta_8$ capture and what sign is predicted?

::: answer
Cash flow times the overconfidence measure; positive, meaning overconfident CEOs' investment responds more to cash flow.
:::

2. In the worked example, suppose $\Delta$ rises from 0.2 to 0.5. What happens to the overconfident target investment, and why?

::: answer
$\hat I=(10\times1.5)^2=225$. A larger bias raises the perceived return, so the unconstrained target rises well above 144.
:::
::::

::: exam {#mt-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; for lecture 3 it chose Q3 on Ben-David et al., but any required paper can be the one asked, so be ready to do the same for this one. Prepare (a) the main finding (cash-flow sensitivity, concentrated in equity-dependent firms), (b) the setup (477 firms, option-based measure) with the critique of the measure and of CEO selection, (c) why equity dependence matters (pecking order, p33). Other prompts: why young, small and low-dividend firms (p41). Closed book (lecture 1 p5).
:::

::: summary {#mt-sum}
MT (2005) argue that overconfident CEOs overestimate returns and see outside equity as too costly. Their investment is therefore more sensitive to cash flow, mainly in equity-dependent firms. The evidence uses 477 large US firms from 1980 to 1994 and option-based measures. The main concern is that the measure and the CEO selection may not be exogenous.
:::
