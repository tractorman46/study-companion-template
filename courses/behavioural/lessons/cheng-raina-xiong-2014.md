---
concept: bf:cheng-raina-xiong-2014
title: "Cheng, Raina & Xiong (2014): did Wall Street see the housing bubble? Evidence from employees' own homes"
est_minutes: 12
revised: 2026-12-06
revision_note: "Worked example is now a mock-style (a)/(b)/(c) question with model answers; exam block cites the mock."
---
:::: pretest {#crx-pre}
Suppose people who packaged mortgages into securities saw the housing [[bubble|bubble]] coming. What would they have done with their own houses in 2004-2006, and what would you conclude if they did the opposite?

::: answer
If they saw it, they should have bought less housing, divested, and avoided second homes. If they instead bought more, either they did not see it or other motives were at work. The paper finds they bought more.
:::
::::

::: intuition {#crx-int src="slides/ABF 4 - Financial Bubbles.pdf:52,53,54,55,64; readings/S4-3 Cheng, Raina & Xiong (2014) - Wall Street and the housing bubble.pdf:1,2"}
**Question.** Real US house prices were flat until the bubble, and the bubble looked similar across metropolitan areas (slides 52-53). Should Wall Street have seen it? If it did, the securitization of dubious loans was done in bad faith, a severe agency problem that would justify public outrage. The Financial Crisis Inquiry Commission wrote that "alarm bells were clanging inside financial institutions" (paper p.1). If it did not, the issue is naivety: how do Wall Street employees process information and form beliefs (slide 54)?

**Why homes.** A home exposes the owner to large house-price risk, so personal housing decisions come with strong incentives and reveal actual beliefs, free of job incentives (slide 55, paper p.2).

**Implication.** Slide 64 concludes that the evidence shows little awareness, so the problem may be how job environments shape beliefs, and changing pay contracts alone may not be enough.
:::

:::: formal {#crx-formal src="slides/ABF 4 - Financial Bubbles.pdf:56,58; readings/S4-3 Cheng, Raina & Xiong (2014) - Wall Street and the housing bubble.pdf:2,3,5"}
1. [definition] Treated group: mid-level securitization employees (VPs, SVPs, managing directors), identified from attendees of the 2006 American Securitization Forum; their home transactions come from LexisNexis public records (paper p.3, slide 56).
2. [definition] Controls, who should be relatively uninformed about housing: S&P 500 equity analysts who do not cover homebuilders, and lawyers outside real estate. They share career risk, risk aversion, life-cycle stage and boom-time income shocks (slide 56, paper p.3).
3. [definition] The bubble period is 2004-2006. Case-Shiller data: Los Angeles +170% in 2000-2006 then -40%; composite-20 +100% then -30% (paper p.5).
4. [assumption] The [[full-awareness-hypothesis|full awareness hypothesis]] predicts (slide 58): (1) market timing, meaning less housing exposure in the run-up and fewer second homes; (2) better housing portfolio performance; (3) conservative consumption, meaning a lower value-to-income ratio at purchase.
5. [economics] Paper p.3 separates a strong "market timing" form (divest before 2007-09) from a weaker "cautious" form (do not increase exposure in 2004-06). The test uses [[ols-regression|regression]] with adjusted differences between groups.
::::

::: intuition {#crx-res src="slides/ABF 4 - Financial Bubbles.pdf:59,60,61,62,63; readings/S4-3 Cheng, Raina & Xiong (2014) - Wall Street and the housing bubble.pdf:3"}
**Exposure rose.** Second-home or swap-up purchases per person in 2005: securitization 0.121, equity analysts 0.070, lawyers 0.082, an adjusted difference of 0.068 against analysts (three stars, so highly significant; slide 60). In 2002 it was also higher, and in 2006 the three groups were close (0.073, 0.065, 0.062). Securitization agents increased exposure before and during the bubble. In 2007-09 they divested more than the controls, which is poor timing, not good timing (slide 59, paper p.4).

**Performance was worse.** Over 2000-2010 the group's return was 4.5% lower than analysts (-0.045, t -2.63; slide 62). Separate estimates: buy-and-hold -1.7% (t -1.72) and net trading -2.7% (t -2.19); they should not be added to reach 4.5%. Against lawyers the gap is -0.027, not significant. Each group has 400 observations.

**No conservatism.** Value-to-income at purchase did not differ significantly from controls (slide 63).

**Robustness (slide 61).** Same-firm comparisons remove firm effects, location-specific samples remove location effects, financing terms were similar, and purchases in [[non-recourse-mortgage|non-recourse]] states, where the lender can only recover the collateral, were similar, so the buying was not regulatory arbitrage (buying because walking away from the loan would be cheap).
:::

:::: worked {#crx-work src="slides/ABF 4 - Financial Bubbles.pdf:54,58,60,62"}
**Mock-style practice question (written for this app, not from a real exam).** "Wall Street and the housing bubble (Cheng, Raina & Xiong 2014). a) What do the authors conclude about whether securitization employees saw the bubble? (2 points) b) State the full awareness hypothesis and its predictions, describe the comparison groups, and give the evidence and one weakness. (4 points) c) Why do personal home purchases reveal beliefs, and why does the evidence point to naivety and not bad faith? (2 points)"

**a)** There is little evidence of awareness. In 2004-2006 mid-level securitization employees increased their housing exposure and later earned worse returns than controls, which points to over-optimism shaped by the job environment, not bad faith.

**b)** Full awareness predicts (1) market timing: less housing exposure, divestment and fewer second homes in the run-up; (2) better housing portfolio performance; (3) conservative consumption: a lower value-to-income ratio at purchase. The treated group is mid-level securitization employees (2006 American Securitization Forum attendees, LexisNexis home records); controls are S&P 500 equity analysts not covering homebuilders and lawyers outside real estate, who share career risk, risk aversion and boom income shocks but are less informed about housing. Evidence: 2005 second-home or swap-up purchases 0.121 against 0.070 for analysts (adjusted difference 0.068, highly significant); more divestment in 2007-09, so poor timing; a 2000-2010 return 4.5% below analysts (t -2.63, but -0.027 and insignificant against lawyers); no difference in value-to-income. Weakness: homes are only part of the balance sheet (positions such as shorting housing stocks are invisible), and second homes may be status goods.

**c)** A home carries large house-price risk, so the owner has strong incentives and the choice reveals actual beliefs, free of job incentives. Bad faith requires knowing the bubble; people who knew would have cut exposure, yet these employees raised it. This is not proof of innocence: even rational processing might not have revealed the bubble, and beliefs and incentives are not mutually exclusive.
::::

::: breaks {#crx-breaks src="slides/ABF 4 - Financial Bubbles.pdf:61,62,64; readings/S4-3 Cheng, Raina & Xiong (2014) - Wall Street and the housing bubble.pdf:1,3,4"}
**Mechanism.** The authors propose over-optimism shaped by the job environment, with theories of neglected risk, groupthink and cognitive dissonance (paper pp.2, 4). Aggressive sales of 2004-06 homes in 2007-09 suggest they overestimated how persistent their incomes were (paper p.4).

**Critique.**
- **Hidden positions.** Homes are only part of the balance sheet. The authors cannot see, for example, shorting of housing stocks (paper p.4), so awareness could be hedged elsewhere.
- **Awareness was hard.** Even rational processing might not have revealed the bubble, and beliefs and incentives overlap (paper p.4).
- **Homes as status goods.** Second homes may be Veblen goods (paper p.4).
- **Noisy income data.** "No difference" in value-to-income is weak evidence (paper p.4).
- **External validity.** One boom, one country, one conference list (paper p.3).
:::

::: connections {#crx-conn src="slides/ABF 4 - Financial Bubbles.pdf:54,64,73; readings/S4-3 Cheng, Raina & Xiong (2014) - Wall Street and the housing bubble.pdf:2"}
It extends the question of the previous paper (did professionals see and trade against overpricing?) to housing, and uses [[overconfidence|overconfidence]] and [[confirmation-bias|confirmation bias]] style explanations. Common mistakes: adding the 1.7% and 2.7% to get 4.5%, and reading the lawyers' insignificant gap as a result.
:::

:::: check {#crx-chk}
1. What are the two control groups, and what does each control for?

::: answer
S&P 500 equity analysts who do not cover homebuilders (similar career risks, risk aversion and income shocks) and lawyers outside real estate (a benchmark for awareness among wealthy, high-income people in general).
:::

2. Suppose the securitizers had cut second-home purchases in 2005. Which hypothesis would that support, and why is the real result evidence against it?

::: answer
It would support full awareness (market timing). The actual 2005 rate was 0.121 against 0.070 for analysts, higher exposure, which contradicts it.
:::
::::

::: exam {#crx-exam src="slides/ABF 4 - Financial Bubbles.pdf:54"}
The mock exam (signal bf-s01) asks one three-part question per lecture; for lecture 4 it asked about bubbles in general (definition and price patterns; how bubbles arise and burst with examples; which types of uncertainty moderate them). This paper is evidence for that question and a possible paper question in its own right.
:::

::: summary {#crx-sum}
Using their own home transactions, mid-level securitization employees increased housing exposure in 2004-2006 and earned worse returns than equity analysts, so there is little evidence they saw the bubble. This points to naive beliefs shaped by the job environment, not bad faith. Limits include hidden positions, status-good homes and beliefs mixed with incentives.
:::
