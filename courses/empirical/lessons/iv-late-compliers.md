---
concept: emf:iv-late-compliers
title: "Whose effect does IV measure? LATE, compliers and monotonicity"
est_minutes: 12
revised: 2026-12-06
revision_note: "Rebuilt around the draft lottery (compliers, monotonicity, ITT, LATE versus ATE) with a past-exam worked example (Q4.2-4.3); Oregon Medicaid cut."
---
:::: pretest {#ivl-pre}
An instrument moves some people's treatment but not others'. Whose effect can IV estimate?

::: answer
Only the people whose treatment the instrument moves. The lesson shows how the others drop out.
:::
::::

::: intuition {#ivl-int src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:21,22,24,25; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:12,13,23,24,25,26,27"}
Take the draft lottery. Dates of birth were drawn at random, and men born on a drawn date were called up ($Z_i = 1$). Not everyone called up served (deferments, failed medical exams), and some men not called up volunteered. 2SLS only uses people whose treatment status is shifted by the instrument. Write $D_i(z)$ for whether man $i$ serves if $Z_i = z$. The [[complier|compliers]] are the men with $D_i(1) > D_i(0)$: they serve because their date was drawn, and would not have served otherwise. [[always-never-taker|Always-takers]] serve either way and never-takers never serve, so the lottery changes nothing for them and they get no weight. [[monotonicity|Monotonicity]] says the instrument moves treatment in one direction only: nobody serves because their date was not drawn. Those hypothetical men are [[defier|defiers]]. Without the assumption, positive and negative responses could cancel and the ratio would not be a weighted average of effects.

So the 2SLS estimate is a [[late|local average treatment effect]] (LATE), the effect for compliers, not the population average treatment effect. That can be the group we care about (men who serve because a draft pushes them), or not (those who always volunteer). The stronger the instrument, the larger the complier group, and the more relevant the LATE. Nobody can be labelled a complier, because we never see one man both drawn and not drawn. The groups exist only in the averages.

The [[intent-to-treat|intent-to-treat]] (ITT) effect shows where the LATE comes from. Since $Z$ is random, regress $Y$ on $Z$ (the [[reduced-form|reduced form]]): $Y_i = \rho_0 + \rho Z_i + e_i$. Here $\rho$ is the effect of being draft-eligible, whether or not the man served. It is diluted, because many eligible men never served. The [[first-stage|first stage]] $\pi$ is the share moved into service, so $\beta = \rho/\pi$ rescales the ITT to the compliers. With made-up (fictional) numbers $\pi = 0.16$ and $\rho = -\text{USD } 480$ per year: $\beta = -480/0.16 = -\text{USD } 3{,}000$ per veteran who is a complier.

A second numeric example, from The Effect (p.23-24): ads encourage exercise. Jakeila exercises .50 more hours, with effect on blood pressure -2 per hour; Kyle .25 more, effect -8; Li 0 more, effect -10. The LATE is $(.5(-2)+.25(-8)+0(-10))/(.5+.25+0) = -4$. The average effect over all three is $-6.67$. They differ because Li never responds, so gets no weight, yet has the strongest effect. A different instrument would give different weights, so two valid instruments need not agree.
:::

::: visual {#ivl-vis src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:23"}
Four types, by $(D_i(1), D_i(0))$, treatment if the instrument is on and if it is off:

| Type | $(D_i(1), D_i(0))$ | Draft lottery | Moves with $Z$? |
|---|---|---|---|
| Complier | (1, 0) | serves if drawn, not otherwise | yes, the LATE group |
| Never-taker | (0, 0) | never serves | no |
| Always-taker | (1, 1) | serves either way | no |
| Defier | (0, 1) | serves only if not drawn | ruled out by monotonicity |
:::

:::: worked {#ivl-work src="exams/exam_final.pdf:5; slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:6,19,22,23,24"}
**Worked example (past exam Q4.2 and Q4.3, 5 points each).** A quota requires at least 40% women on boards, with a high penalty. $D$ is the female board share, instrumented by $Z = Treated \times Post$ (Treated: below 40% women before the reform); the first stage is 0.320 (Table 1, p6). Q4.2: "How should we think of compliers in this setting? Argue whether you think there is a large complier share in the sample." Q4.3: "Give an economically motivated reason why and in which direction the local average treatment coefficient might differ from the coefficient of an uninstrumented OLS regression."

**Q4.2.**

1. Compliers are the treated firms (below 40%) that raise their female share because of the quota. Firms already at 40% or more always have $Z = 0$ (they are not Treated), so the quota never pushes them and they do not identify the effect; they serve as the comparison firms.
2. With monitoring and a high penalty, nearly all treated firms must comply, and the first stage of 0.320 (32 percentage points) is large.
3. **Conclusion:** the complier share is large, so the LATE is informative for the treated firms.

**Q4.3.**

1. OLS compares firms with different female shares, but firms that appoint women voluntarily may differ in ways that also affect the outcome, for instance better governance or less empire building. That is selection (slide p6), so OLS is likely more negative than the causal effect.
2. The IV estimate is for firms forced by the quota. Directors appointed under compulsion may have less influence or experience, so the effect may be smaller in magnitude.
3. **Conclusion:** the IV coefficient is likely less negative than OLS, and describes a different group. A second stage much larger than OLS would be a warning sign (p19), possibly a LATE for a different group.

::: why Why does a large first stage help interpretation?
The compliers are then most of the relevant firms, so the LATE is close to the effect for the whole treated group.
:::

::: why What if the penalty were small?
Fewer firms would respond, so the first stage and complier share would shrink, and the LATE would describe a narrower group.
:::
::::

::: connections {#ivl-conn src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:38,39,40"}
Lecture 6 reuses this logic in the fuzzy regression discontinuity design: the cutoff is the instrument, the jump in the outcome divided by the jump in treatment gives the effect for compliers at the cutoff (slides p.38-40). Common mistake: reading the IV estimate as the effect for everyone.
:::

:::: check {#ivl-chk}
1. If the first-stage effect is 0.4 and the reduced-form effect is 2, what is the LATE, and for whom?

::: answer
$2/0.4=5$, the average effect for compliers, the people whose treatment the instrument changes.
:::

2. In the draft lottery, who is a never-taker, and why does that type get zero weight?

::: answer
A man who does not serve whether or not his date is drawn, $(0,0)$. The instrument does not change his treatment, so he adds nothing to the reduced form or the first stage.
:::

3. Perturbation: what if some men were defiers (serve only if NOT drawn)?

::: answer
Monotonicity fails. Their effects enter the reduced form with the opposite sign and can cancel compliers' effects, so $\rho/\pi$ is no longer a weighted average of effects.
:::
::::

::: exam {#ivl-exam}
Past exam Q4.2 (complier share) and Q4.3 (why LATE differs from OLS), 5 points each; see the worked example. Assignment 2 (IV): say whose effect your estimate describes. Expect also a weighted average from a small table like Jakeila, Kyle and Li, and why IV is not the ATE. Closed book, no calculators (syllabus, admin/syllabus_2026.pdf p.2).
:::

::: summary {#ivl-sum}
IV estimates the LATE: the average effect for compliers, whose treatment the instrument moves. Always- and never-takers get zero weight, and monotonicity rules out defiers. The LATE is the ITT divided by the first stage, so it exceeds the ITT in size. It is generally not the ATE.
:::
