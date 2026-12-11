---
concept: emf:fuzzy-rdd
title: "Sharp vs fuzzy RDD: the cutoff as an instrument"
est_minutes: 5
---
:::: pretest {#frd-pre}
A grade above 8.5 only recommends an honors program, and students can choose whether to join. Can you still compare students just above and just below 8.5?

::: answer
Yes, but the jump in the outcome must be divided by the jump in participation. The lesson shows why.
:::
::::

::: intuition {#frd-int src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:36,37,38,39,40"}
In a sharp design the [[running-variable|running variable]] fully determines treatment: 20 points pass, 19 fail (p.36). In a [[fuzzy-rdd|fuzzy RDD]] it only changes the probability of treatment. In the honors example (p.37), a sharp rule admits everyone above 8.5; in the fuzzy version above 8.5 is only recommended, and students between 8 and 8.5 can still join.

A fuzzy RDD is [[instrumental-variable|instrumental-variable estimation]] with the cutoff as the instrument (p.38-40). The [[first-stage|first stage]], $\pi$, is the jump in the share in the program at 8.5. The [[reduced-form|reduced form]], $\rho$, is the jump in the outcome at 8.5; it is the [[intent-to-treat|intent-to-treat]] effect, because it compares students by which side they fall on, not by what they did. The fuzzy estimate is $\beta = \rho / \pi$, the [[wald-estimator|Wald]] ratio, the effect for [[complier|compliers]] at the cutoff (p.40). In the exam example, a failed student may pass after a regrade, so using the published grade gives the intent-to-treat effect (p.40).
:::

:::: worked {#frd-work src="slides/Lecture_Empirical_Methods_in_Finance_6.pdf:38,39,40; exams/exam_final.pdf:6"}
**Worked example 1 (fictional).** At the 8.5 cutoff the honors share jumps by 30 percentage points, so $\pi = 0.30$. The outcome jumps by 6 points on some scale, so $\rho = 0.06$. Then $\beta = 0.06 / 0.30 = 0.20$: the effect of joining the program for compliers at the cutoff.  The raw jump of 0.06 is diluted because only 30% were moved.

**Worked example 2 (past exam Q4.6, 10 points; model answer, since the exam has no official answers).** A 40% quota for women on boards applies to boards of size 4 to 7. How could you use it causally?

1. The required number of women is a whole number, so the required share jumps between sizes. This is computed from the 40% rule, not on the slides: size 4 needs 2 women (50%), size 5 needs 2 (40%), size 6 needs 3 (50%), size 7 needs 3 (about 42.9%).
2. Compare adjacent sizes 5 and 6: one extra woman is required (40% to 50%), a discontinuity in required female directors.
3. **Conclusion:** use it like a fuzzy RDD: first stage is the jump in actual women, reduced form the jump in the outcome, and the ratio is the effect for firms moved by the rule. This assumes firms cannot change board size in the short run (as the exam states).
::::

:::: check {#frd-chk}
1. The first stage at a cutoff is 0.25 and the reduced form is 1. What is the fuzzy RDD estimate, and for whom?

::: answer
1 / 0.25 = 4, the effect for compliers at the cutoff.
:::
::::

::: exam {#frd-exam}
Signal emf-s02: last year's exam gave RDD 21 of 103 points. Q4.6 (exams/exam_final.pdf p6, 10 points) asked how to use a board-size quota discontinuity causally.
:::

::: summary {#frd-sum}
A sharp RDD has treatment fully determined by the cutoff; a fuzzy RDD only changes its probability. The fuzzy estimate is the reduced form (intent-to-treat jump in the outcome) divided by the first stage (jump in treatment), the effect for compliers at the cutoff.
:::
