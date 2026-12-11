---
concept: emf:iv-idea
title: "Instrumental variables: using only the as-good-as-random part of the variation"
est_minutes: 12
revised: 2026-12-06
revision_note: "Now built on lecture 4's running example (military service and earnings, the 1969 draft lottery) with the slides' notation D, Y, Z, X, U."
---
:::: pretest {#ivi-pre}
You want the effect of military service on later earnings, but men with poor outside options are more likely to enlist and also earn less. Controlling for what you can observe will not remove that. What else could you look for?

::: answer
Something that pushes service around for reasons unrelated to outside options, like a coin flip would. Using only that push is the idea of an instrument.
:::
::::

::: intuition {#ivi-int src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:4,5,6,8,9,10; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:1,2,3,4,5; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:1,4,5,8"}
Lecture 4 asks whether military service lowers future earnings. Call earnings the outcome Y and service the treatment D. A plain regression of Y on D fails because of [[omitted-variable-bias|omitted variable bias]] (slide p.6): men self-select into the military, and those with poor outside options are more likely to join. Poor outside options also lower earnings, so they are an unobserved confounder U that moves both D and Y. We cannot measure U, so OLS wrongly credits the treatment with differences that U caused. D is [[endogenous|endogenous]].

Huntington-Klein (p.1-2) offers two ways to build a statue. You can chip marble: close every back door with controls until only the effect remains. Or you can pour material into a mold. Controlling is chipping; an [[instrumental-variable|instrumental variable]] Z is the mold. It mimics a randomised experiment "using statistics and opportune settings" (p.2). Notation warning: The Effect calls the treatment X and the controls W. The slides use X for controls, so this course writes D for the treatment.

The trick is to find a Z that moves D but has nothing to do with U, and keep only the part of D that Z explains. Throw the rest away, because U hides there. This is "the opposite of controlling for a variable" (p.4): controlling removes the explained part, IV keeps it. The book's five steps (p.3-4): explain D with Z; remove the part of D that Z does not explain; explain Y with Z; remove the part of Y that Z does not explain; relate the two Z-explained parts. The requirement to close back doors is not removed, only moved to Z (p.3).

**Example 1 (numeric, fictional).** Suppose a raw regression of wages on years of education gives a slope of +4, inflated by ability. A lottery Z gives some people a scholarship. Winners average 14 years of education and a wage of 58; non-winners average 12 years and a wage of 52. Replace each person by their group average (the book's Figure 19.2, p.4-5) and two points remain. The slope through them is (58 - 52) / (14 - 12) = 3. Why trust 3 over 4? The lottery is random, so the gap comes only from the 2 extra years it caused.

**Example 2 (real world).** On 1 December 1969 a televised lottery drew 150 of the 366 birth dates for men born in 1950; men born on a drawn date were called up (slide p.8). The lottery was random, so being drawn (Z = 1) is unrelated to every trait, observed or not, including outside options. Z raises the chance of serving, but not one-for-one: some drawn men got deferments or failed the medical exam, and some men not drawn volunteered. So we use only the variation in service that the lottery created (p.8-9). Angrist (1990) used this design (p.18).
:::

::: visual {#ivi-vis src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:6,10; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:2,3,8,9; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:8"}
The instrument Z reaches the outcome Y only through the treatment D. The hidden factor U is behind D and Y, but Z has no arrow from U (slide p.10).

```mermaid
flowchart LR
  Z["Instrument Z (drawn in the lottery)"] --> D["Treatment D (military service)"]
  D --> Y["Outcome Y (earnings)"]
  U["Hidden factor U (outside options)"] --> D
  U --> Y
```
:::

:::: worked {#ivi-work src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:8,9" source=general}
**Worked example (fictional numbers, not from a past exam).** In a fictional draft lottery, 50% of drawn men serve and their average yearly earnings are 27,000. Among men not drawn, 30% serve and earnings average 28,000. A researcher says: "just compare veterans with non-veterans". Explain the problem and give the IV slope.

1. Veterans differ from non-veterans in U: poor outside options push men into service and lower earnings, so the direct comparison mixes the two.
2. The draw is random, so the earnings gap between drawn and not-drawn men reflects only the extra service the draw caused. Between the groups, service differs by 0.50 - 0.30 = 0.20 and earnings by 27,000 - 28,000 = -1,000.
3. **Conclusion:** the slope is -1,000 / 0.20 = -5,000 per man who serves, using only lottery-driven variation.

::: why Why divide by 0.20 and not by 1?
Being drawn does not make every man serve: only 20 percentage points more serve, so the earnings gap is the effect of service on a fifth of the men and must be scaled up.
:::
::::

::: connections {#ivi-conn src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:3,10,11; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:3,4; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:1,8"}
The next lesson states the three conditions a good Z must meet. The lesson after turns the two-point slope into a formula (the Wald ratio and two-stage least squares), and later lessons cover weak instruments, whose effect IV measures, and the Farre-Mensa, Hegde and Ljungqvist patent paper, where patent examiners play the role of the lottery. Common mistakes: thinking IV removes the need to argue about back doors (it moves it to Z, Effect p.3), and thinking IV uses all the variation in D (it keeps only the Z-driven part).
:::

:::: check {#ivi-chk}
1. Which part of D does an instrument keep, and which does it throw away?

::: answer
It keeps the part explained by Z, which is as good as random, and discards the rest, where U sits (Effect p.3-4).
:::

2. In the draft lottery, what happens to the estimate if drawn men also got free job training, not only a call-up? Why?

::: answer
The earnings gap would include the training effect, so dividing it by the extra service would misstate the effect of service. Z must reach Y only through D.
:::
::::

::: exam {#ivi-exam}
Typical question: state the five steps of IV and say why it is "the opposite of controlling", or explain why OLS fails for service and earnings and what the lottery fixes. Assignment 2 is an IV study and the exam is linked closely to the group assignments (lecture 1 p.16). Closed book, no calculators, so numbers are simple (syllabus p2).
:::

::: summary {#ivi-sum}
When the treatment D is confounded by an unobserved U, an instrument Z isolates the part of D that moves for reasons unrelated to U, as in a mold rather than chipping. In the draft lottery the random draw does this for military service. With a binary instrument this means comparing group averages and taking the slope between them. The requirement to rule out back doors moves to the instrument.
:::
