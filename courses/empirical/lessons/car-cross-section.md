---
concept: emf:car-cross-section
title: "Cross-sectional CAR regressions and exposure sorts (ChatGPT and firm values)"
est_minutes: 5
---
:::: pretest {#ccs-pre}
An event leaves the average CAR at zero. Can the event still matter?

::: answer
Yes: some firms may gain and others lose by the same amount. The average hides that, and this lesson shows how to look for it.
:::
::::

::: intuition {#ccs-int src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:34,35,38,39,40,41"}
The [[caar|CAAR]] averages over all events and hides differences between them (p35). Each event has its own [[car|CAR]], so we can regress those CARs on characteristics, the [[car-regression|cross-sectional CAR regression]]: $CAR_i=\alpha+\beta_1 EventCharacteristic_i+\beta_2 FirmCharacteristic_i+\varepsilon_i$ (p34). It tests theories: do more severe events have larger effects, are some firms more exposed? Variation can come from firms hit by the same event (A) or from events that differ (B), and the regression can be informative even if the average effect is zero (p35).

**Example (real world, possibility A).** Eisfeldt, Schubert, Taska and Zhang (2023) use ChatGPT's release on 30 November 2022 as the event day (p38). Firms differ in exposure to generative AI through the tasks of their workforce: low for Starbucks, McDonald's and Walmart, high for IBM, Microsoft and PayPal (p40). Sorting firms into quintiles and forming a [[long-short-portfolio|long-short portfolio]] "Artificial Minus Human" (AMH) means going long the top quintile and short the bottom one. Net investment is zero and market moves largely cancel (p39). Over 1 to 14 December AMH rises from 1.00 to about 1.05, the high-exposure quintile to about 1.02 and the low-exposure one falls to about 0.975 (p41, read by eye). Sorting is a non-regression cousin of the CAR regression: both ask how the reaction varies with exposure.
:::

:::: worked {#ccs-work src="exams/exam_final.pdf:3; slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:34,35"}
**Worked example (past exam Q2.3, 3 points, no official answer).** "Why would one want to run a cross-sectional regression on a CAR estimated using a market model in the event window [-1,5]? (2-3 sentences max.)"

1. The market model gives each firm-event a CAR over days -1 to +5; the average of those CARs hides who reacted more.
2. Regress the CARs on event and firm characteristics to test theories.
3. **Conclusion (model answer):** The average CAR hides differences between events and firms. The regression relates each CAR to characteristics such as event severity or firm exposure, so it tests why reactions differ. It can be informative even if the average CAR is zero.
::::

:::: check {#ccs-chk}
1. In the ChatGPT study, why is the AMH portfolio long one group and short the other?

::: answer
Zero net investment, and market moves hit both groups and largely cancel, leaving the exposure difference.
:::
::::

::: exam {#ccs-exam}
Signal emf-s02: Assignment 1's data include three filing characteristics per 8-K (p44), exactly what a CAR regression uses. Past exam Q2.3 (3 points) asks why to run it.
:::

::: summary {#ccs-sum}
The CAAR hides differences, so regress CARs on event and firm characteristics. With one event, sorting firms by exposure (ChatGPT, AMH) does the same job.
:::
