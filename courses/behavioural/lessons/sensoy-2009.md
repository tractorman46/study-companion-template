---
concept: bf:sensoy-2009
title: "Sensoy (2009): mismatched self-designated benchmarks and mutual fund flows"
est_minutes: 12
pending_sources:
  - "Sensoy (2009), Performance evaluation and self-designated benchmark indexes in the mutual fund industry, JFE 92(1)"
revised: 2026-12-06
revision_note: "Rewrote the worked block as a mock-style a/b/c answer and added a bf-s01 exam note"
---
:::: pretest {#sen-pre}
A fund's prospectus shows its return next to a benchmark index that the fund itself chose. What would you expect to find about the benchmarks funds choose, and how would investors react to beating them?

::: answer
Funds may pick benchmarks that are easy to beat, and unsophisticated investors may reward beating them without noticing the mismatch. The paper tests both.
:::
::::

::: intuition {#sen-int src="slides/ABF 5 - Individual Investors.pdf:51,52,53,54,55"}
**Question.** Investors (principals) cannot observe a manager's effort or skill, so a benchmark is set to align incentives; mutual funds' principals are rather unsophisticated (p51). Two ideas explain why that is a problem. [[bounded-rationality|Bounded rationality]]: limited information and limited capacity to evaluate. Frame dependence: decisions depend on how a problem is posed, for example gain or loss coding in prospect theory (p52). Investors who cannot tell which benchmark is useful give funds a reason to influence which one is used, since flows respond to past relative performance: "the better I look, the more flows I get" (p53). The SEC requires the prospectus to show returns against a passive index, but funds choose the benchmark themselves (p54). Research questions: do funds choose mismatched benchmarks, does performance against them drive flows, and is this strategic or a genuine mistake (p55)?
:::

:::: formal {#sen-formal src="slides/ABF 5 - Individual Investors.pdf:54,57,59,60,61" source=general}
1. [definition] Fama-French sort stocks into six portfolios on size (median market cap) and book-to-market (30th and 70th percentiles): small or big, value, neutral or growth (p57).
2. [definition] $SMB = \frac{R_{SV}+R_{SN}+R_{SG}}{3} - \frac{R_{BV}+R_{BN}+R_{BG}}{3}$, the [[smb-factor|SMB factor]]; $HML = \frac{R_{SV}+R_{BV}}{2} - \frac{R_{SG}+R_{BG}}{2}$, the [[hml-factor|HML factor]]. On the slides both are positive on average and volatile (p57).
3. [definition] A fund is mismatched if an alternative S&P or Russell size and value/growth index, chosen from its Morningstar style box, fits better; that index is the "corrected" benchmark (p59-60).
4. [economics] A fund that loads more on small or value stocks than its benchmark gets SMB or HML on top of its benchmark return, so it beats the benchmark on average (p54).
5. [definition] Flows are regressed on performance relative to the benchmark, piecewise: separate slopes for returns above and below zero, for both the mismatched and the corrected benchmark. Controls: ln(TNA), age, expense ratio, year-by-style dummies (p61). A [[regression-coefficient|regression coefficient]] from [[ols-regression|OLS]] is the extra flow per extra percentage point.
::::

::: intuition {#sen-res src="slides/ABF 5 - Individual Investors.pdf:60,61,62,63,64"}
**Results.** About 31.2% of 1,815 funds have a mismatched benchmark, with an average R² gain of 0.12 from the corrected one; among S&P 500-benchmarked funds 40.7% are mismatched (p60). Beating the mismatched benchmark by 1 percentage point predicts at least 1.71 percentage points more flows next year (model 5, 3.13 in model 1). Below the mismatched benchmark there is no significant punishment after controls (p61). Against the corrected benchmark flows reward and punish, so some investors see through the mismatch; others react only to the mismatched benchmark, rewarding but never punishing (p62). Mismatches look strategic, not style drift: value funds mismatch more than growth funds, small-cap more than large-cap, and high-fee, large funds and some fund families more often (p63).
:::

:::: worked {#sen-work src="slides/ABF 5 - Individual Investors.pdf:54,57,59,60,61,62,63"}
**Mock-style practice question (written for this app, not from a real exam).** "Self-designated benchmarks. a) Do mutual funds choose mismatched benchmarks, and do investors' flows respond to performance against them (Sensoy 2009)? (2 points) b) Why can a mismatched benchmark make a fund look good, and what evidence do the slides give? (4 points) c) Are the mismatches strategic or genuine mistakes, and what does this say about investor sophistication? (2 points)"

**a)** Yes. About 31.2% of 1,815 funds have a mismatched benchmark (40.7% among S&P 500-benchmarked funds). Flows respond: beating the mismatched benchmark by 1 percentage point predicts at least 1.71 pp more flows next year (3.13 in model 1), with no significant punishment below it after controls.

**b)** A fund that loads more on small or value stocks than its benchmark earns SMB or HML on top of the benchmark return. Both factors are positive on average, so such a fund beats a large-cap index without skill. Example (fictional): a small-cap value fund returns 12% against 10% for the S&P 500 and 13% for the Russell 2000 Value. It wins by 2 pp against its own benchmark, but trails the corrected benchmark by 1 pp. Evidence: a fund is mismatched if a Morningstar-style-box S&P or Russell index fits better (average R-squared gain 0.12). Flows are regressed piecewise on relative performance, with controls for size, age, fees and style-year dummies. Against the corrected benchmark flows reward and punish, but against the mismatched one they only reward, so naive investors react to the benchmark shown.

**c)** The slides argue it is strategic, not style drift or error. Value funds mismatch more than growth funds, small-cap more than large-cap, and high-fee and large funds and some fund families more often, which fits funds seeking flows and fee income. Some investors see through the mismatch (flows respond to the corrected benchmark), but others are unsophisticated: they reward an easy win and never punish, a sign of bounded rationality. The slides do not prove intent; this is an indirect argument.
::::

::: breaks {#sen-breaks src="slides/ABF 5 - Individual Investors.pdf:53,54,61,62,63"}
**Mechanism.** Naive investors reward beating an easy benchmark; funds know it and pick benchmarks strategically, because flows raise fee income (p53, p62, p63).

**Critique (our reading of the slides).**
- **Choosing the "corrected" benchmark.** It is a Morningstar-style-box index chosen by the researcher (p60); a different yardstick could change which funds count as mismatched.
- **Style drift.** The slides rule it out from the pattern of who mismatches (p63), an indirect argument.
- **Causality of flows.** Regressions show that flows follow relative returns, controlling for fund size, age, fees and style-year (p61). Other drivers of flows may remain.
- **Regulation.** The SEC leaves the choice to funds (p54), so the results point at that rule; whether a fix would help is not shown on the slides.
:::

::: connections {#sen-conn src="slides/ABF 5 - Individual Investors.pdf:37,42,44,66"}
Links: [[performance-flow-relation|flows chase returns]] and [[dumb-money|dumb money]] (previous lesson); managers' incentives to game benchmarks are the incentive on p42. [[bounded-rationality|Bounded rationality]] and prospect-theory framing explain why investors accept the shown benchmark. Chang-Solomon-Westerfield is the other indirect-investment paper. Common mistakes: saying funds "beat the market" without naming the benchmark, and treating factor premia as skill.
:::

:::: check {#sen-chk}
1. What is a mismatched benchmark, and what share of funds have one?

::: answer
A self-designated benchmark that fits worse than a Morningstar-style-box-based S&P or Russell index: 31.2% of 1,815 funds (p60).
:::

2. What is the flow response above and below the mismatched benchmark, and what does it say about investors?

::: answer
About +1.71 pp per +1 pp above it, no significant punishment below it after controls: naive investors only reward (p61-62).
:::

3. Perturbation: the same fund as in the worked example, but its true benchmark return is 14% and the S&P 500 10%. What changes?

::: answer
It still beats its stated benchmark and attracts flows from naive investors, but now trails the corrected benchmark by 2 pp, a bigger gap that sophisticated investors punish.
:::
::::

::: exam {#sen-exam}
Signal bf-s01: the mock exam asks one three-part question per lecture, mostly on a paper. Lecture 5 had none (the lecture 6 question was on Fang et al.), so any required paper can be the one asked. Know the main numbers (31.2%, 1.71), the SMB/HML logic and the strategic patterns.
:::

::: summary {#sen-sum}
About 31.2% of funds name a mismatched benchmark, and beating it by 1 pp predicts at least 1.71 pp more flows with no clear punishment below it. Factor exposure (SMB, HML) lets small and value funds win cheaply. Mismatches are strategic: small, value, high-fee and large funds do it most.
:::
