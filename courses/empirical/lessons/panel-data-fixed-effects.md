---
concept: emf:panel-data-fixed-effects
title: "Data structures and fixed effects: cross-section, time series and panel data; unit and time fixed effects as within comparisons"
est_minutes: 12
---
:::: pretest {#pfe-pre}
A dataset lists the leverage ratio of 3,000 firms for each of the years 2004, 2005 and 2006. Is that a cross-section, a time series or something else?

::: answer
Something else: a panel. It has many units and many periods. The lesson shows what that structure lets you do (compare a firm with itself) that the other two cannot.
:::
::::

::: intuition {#pfe-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:29,30,31,48,49,50"}
Data come in three shapes (slides p29-31). **Cross-sectional** data have many units, each observed once: the exam data (each student at the first attempt), or IPO data, where each firm goes public exactly once. **Time series** data follow one unit over time, such as daily AEX returns. For causal questions a single series is hard to use: there is no comparison group, so any other change in the same period can explain the effect. **Panel** data have many units $i$ over many periods $t$, such as firm leverage by firm-year. A panel is balanced if every unit appears in every period and, usually, unbalanced. It is the data structure you will use most.

Panels matter because they allow [[fixed-effects|fixed effects]]. Units often differ in stable ways we cannot observe, and these differences can bias a comparison (an [[omitted-variable-bias|omitted variable]] problem). A fixed effect removes them. The recipe (p48): compute the mean of each variable by group, subtract it, and rerun [[ols-regression|OLS]]. This is the same as including one [[dummy-variable|dummy]] per group.

**Example 1 (numeric, fictional).** Two firms report leverage (%) in three years. Firm A: 10, 12, 14. Firm B: 40, 42, 44. Firm B's average is 42 and firm A's is 12, a gap of 30 points that may reflect, say, management culture, which we do not observe. Subtract each firm's own mean: A becomes -2, 0, +2 and B becomes -2, 0, +2. The 30-point gap is gone, and what remains is the change within each firm (+2 per year). With unit fixed effects, the regression compares a firm only with itself (p50). Whatever stays constant over time for a firm, observed or not, cannot drive the result.

**Example 2 (real data, slides).** The exam data have a major for each student. Some majors admit students more selectively, so the GPA coefficient partly reflects differences between majors (p48). Without fixed effects the GPA coefficient is -8.10. With major fixed effects, comparing only students within the same major, it is -6.98 (p49). The coefficient changes because part of the original estimate came from comparing across majors.

**Time fixed effects** work the same way on the other dimension: subtracting each period's average removes common shocks that hit all units at once. With both, identification comes from deviations from unit and time means (p50).
:::

::: visual {#pfe-vis src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:29,30,31,49"}
| Structure | Units | Periods | Slides' example | Catch |
|---|---|---|---|---|
| Cross-section | many | one each | exam data; IPOs (each firm lists once) | no variation over time within a unit |
| Time series | one | many | daily AEX returns | no comparison group |
| Panel | many | many | firm leverage, firm-year | usually unbalanced |

Major fixed effects in the exam data (p49):

| | (1) no FE | (2) major FE |
|---|---|---|
| German | 3.12 | 3.62 |
| High school GPA | -8.10 | -6.98 |
| R² | 0.29 | 0.33 |

No constant is shown in column (2) because the fixed effects absorb it.
:::

:::: worked {#pfe-work src="exams/exam_final.pdf:1,2"}
**Worked example (past exam Q1b and Q1e, 2 points each).** Q1b: "Which of the following correctly describes panel data?" Q1e: "What is the main purpose of including unit fixed effects in panel-data regressions?"

1. **Q1b.** Panel data need the same units followed over several periods. Option 3, leverage ratios of Russell 3000 firms 2004-2006, is exactly that. The others fail: household survey waves 2009/2013/2018 with non-overlapping households are repeated cross-sections, since no household is followed; a list of IPOs 1980-2024 is a cross-section because each firm goes public once (p29); the S&P 500 return is one unit over time, a time series (p30); "repeated observations only for the outcome" is not the definition, since a panel observes all variables repeatedly.
2. **Q1e.** Unit fixed effects remove each unit's average level, so they absorb time-invariant unobserved characteristics (p50), option 3. Option 1 and option 5 describe clustering, which changes only the standard errors and does not replace fixed effects. Option 2 is wrong because unit effects do not remove time-varying shocks; time fixed effects remove shocks common to all units, not shocks that hit units differently. Option 4 is wrong because fixed effects do not require or create a causal design.
3. **Conclusion:** Q1b is option 3, Q1e is option 3.

::: why Why can unit fixed effects not handle a shock that hits firms differently each year?
That shock changes within a firm over time, so it survives demeaning. Only things constant within a firm are subtracted away.
:::
::::

::: connections {#pfe-conn src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:50,51"}
Lecture 5 uses both kinds of fixed effects in the difference-in-differences regression with many units and periods (did-2x2 and the two-way fixed effects lesson). The next lesson separates fixed effects from clustering. Common mistakes: calling a list of IPOs a panel, and saying fixed effects remove all unobserved factors (only time-invariant ones, for unit effects).
:::

:::: check {#pfe-chk}
1. In the fictional leverage example, what are firm B's demeaned values and what do they show?

::: answer
-2, 0, +2. Its high average level (42) is subtracted away, leaving only its change over time within the firm.
:::

2. What happens to the estimate if an unobserved trait (e.g. management culture) is constant for each firm, and we add unit fixed effects? Why?

::: answer
The trait cannot bias the estimate any more: it is a constant per firm, so subtracting each firm's mean removes it. A trait that changes over time would remain.
:::
::::

::: exam {#pfe-exam}
Last year's exam Q1b (panel data) and Q1e (purpose of unit fixed effects) are both on this lesson, 2 points each, with distractors from clustering and time-varying shocks. Expect to classify a dataset and to say what fixed effects absorb.
:::

::: summary {#pfe-sum}
Cross-sections observe many units once, time series one unit over time, and panels many units over time. Fixed effects subtract group means: unit effects absorb time-invariant unobserved traits, time effects absorb common shocks. In the exam data, major fixed effects move the GPA coefficient from -8.10 to -6.98. Fixed effects change what is compared; they are not a standard error fix.
:::
