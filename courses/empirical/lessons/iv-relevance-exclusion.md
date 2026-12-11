---
concept: emf:iv-relevance-exclusion
title: "What makes a good instrument: random allocation, relevance and the exclusion restriction"
est_minutes: 12
revised: 2026-12-06
revision_note: "Now structured around lecture 4's three conditions, with the exclusion restriction applied to last year's exam Q4.1 (board quota)."
---
:::: pretest {#ivr-pre}
Three requirements for a good instrument: it is randomly allocated, it moves the treatment, and it reaches the outcome only through the treatment. Which of the three can you never check with data?

::: answer
The last one. The lesson shows why exclusion can only be argued, never proven.
:::
::::

::: intuition {#ivr-int src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:10,12,13,17,18,19; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:7,8,9,10,11,12,30,31,32; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:4,5,6,7,12,13,18,19,20,21,22,33,34,35"}
Lecture 4 (slide p.10) lists three conditions for an instrument Z, with treatment D and outcome Y. In the draft lottery, Z = 1 if a man's birth date was drawn and D = 1 if he served.

**1. Random allocation.** Z must be as good as randomly assigned, so it is unrelated to the unobserved confounder U. This is partly checkable (p.12). Researchers test balance of pre-determined characteristics between Z groups. They also run placebo tests, showing Z has no effect where it should have none, for instance the draw has no effect on earnings in a cohort that was never called up. A weaker version is that Z is random conditional on covariates X and fixed effects.

**2. Relevance.** Z must move D: Cov(D, Z) must be non-zero, and ideally the first stage is strong (p.13). This is [[relevance-condition|relevance]], and it is checkable by looking at the Z-D relationship. If Cov(D, Z) = 0 the IV ratio divides by zero. How weak is too weak belongs to the weak-instruments lesson.

**3. Exclusion.** Z must affect Y only through D (p.17). This is the [[exclusion-restriction|exclusion restriction]]. It involves unobserved factors, so "you can't use data to prove that your instrument is valid" (Effect p.11; Remix p.13). The defence is a story about how treatment is really assigned: "Instruments are treatment assignment mechanisms" (Remix p.13).

**Reading map.** The Remix splits independence (condition 1) from exclusion (condition 3), and notes that a random Z satisfies independence but not necessarily exclusion (p.12, 34). The Effect calls both together validity: no open back door from Z to Y, and no second route that avoids D (p.8-9).

**Example 1 (numeric, fictional).** Suppose Z raises Y by 6 on average and raises D by 2. IV credits D with 6 / 2 = 3 per unit. If Z also raises Y by 2 directly, only 4 of the 6 travels through D, the true effect is 4 / 2 = 2, and the estimate of 3 is wrong with no sign in the data that it is.

**Example 2 (real world).** The draft lottery is random, yet exclusion is doubtful (p.18). Draft-eligible men stayed in college to avoid the draft (Card and Lemieux 2001), and schooling affects earnings directly. Others left the USA or went to prison rather than serve. Both are routes from Z to Y that skip D. Randomness gave condition 1, not condition 3.
:::

::: visual {#ivr-vis src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:10,17; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:9"}
The diagram of slide p.10 with the three conditions marked.

```mermaid
flowchart LR
  Z["Instrument Z"] -->|"2 relevance"| D["Treatment D"]
  D --> Y["Outcome Y"]
  U["Hidden factor U"] --> D
  U --> Y
  Z -.->|"3 no direct route"| Y
  U -.->|"1 no arrow into Z"| Z
```
:::

:::: worked {#ivr-work src="exams/exam_final.pdf:5"}
**Worked example (past exam Q4.1, 5 points).** Setup: a quota announced at the end of 2018 and effective in 2019 requires at least 40% women on boards, with a high penalty for non-compliance. The research question is whether more women on the board lead to fewer acquisitions. D is the share of women on the board, instrumented by Z = Treated x Post (Treated = below 40% women before the reform; Post = years after), and the outcome Y is acquisitions. "Discuss whether you think the exclusion restriction is violated or plausible. (2-3 sentences max)"

1. Exclusion needs the quota to change acquisitions only through the female share. Look for another channel from Treated x Post to acquisitions.
2. Forcing firms to appoint women also forces board turnover. New directors differ in other traits too (age, experience, independence), and these may change acquisition decisions whatever their gender.
3. The announcement itself may make firms restructure, change strategy or be distracted by compliance, which would cut acquisitions without any change in the female share. Against this, the rule is mechanical, so gender may be the main channel.
4. **Conclusion (model answer):** "The exclusion restriction is questionable. The quota forces treated firms to replace directors, so board turnover, other traits of the new directors, and strategic reactions to the announcement can lower acquisitions without going through the female share. It is untestable, so it can only be argued, and a partial violation seems likely."

::: why Why is a strong first stage no defence here?
A large effect of Z on D (relevance) says nothing about whether Z also reaches Y by another route.
:::
::::

::: connections {#ivr-conn src="slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:13,17,19; readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf:30,31,32; readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:12,13,35"}
**IV in practice (p.19).** IV is common in ESE master theses, often because students are stuck finding an instrument. Exclusion is the assumption most often not met. An industry average or a lagged variable used as an "instrument" is not random, and if it is persistent, exclusion is likely violated. Warning signs: a weak first stage, or a second-stage coefficient much larger than OLS (weak instrument, violated exclusion, or an effect for a different group).

Later lessons cover the estimate, weak first stages and whose effect IV measures. Common mistakes: believing Z must be unrelated to D (it must be related), believing a random Z automatically satisfies exclusion, believing a significant first stage proves validity (Effect p.32), and testing exclusion by adding Z to the regression of Y on D (D is a collider, Effect p.30-31).
:::

:::: check {#ivr-chk}
1. Map the words: which condition is "independence" in The Remix, and what does The Effect call conditions 1 and 3 together?

::: answer
Independence is condition 1 (random allocation); exclusion is condition 3. The Effect calls the two together validity.
:::

2. Which of the three conditions can be tested, and which not? Name one test.

::: answer
Relevance and, in part, random allocation (balance and placebo tests). Exclusion cannot be tested.
:::

3. A researcher instruments a firm's debt (D) with the industry average debt (Z). What goes wrong, and what would you expect to see?

::: answer
The industry average is not random and, being persistent, plausibly affects Y directly (exclusion fails). Warning signs are a weak first stage or a second stage much larger than OLS (slide p.19).
:::
::::

::: exam {#ivr-exam}
Last year's Q2.1 (3 points): "name and explain the most central assumption" of an IV design. The answer is the exclusion restriction: Z affects Y only through D, which is untestable and the one most often not met (slides p.17, p.19). Q4.1 (5 points, worked above) asks whether it holds in the board-quota setting. The exam is linked closely to the assignments (signal emf-s02); Assignment 2 asks you to discuss the validity of the examiner instrument (slide p.39). 
:::

::: summary {#ivr-sum}
A good instrument is randomly allocated (partly testable by balance and placebo tests), relevant (Cov(D, Z) is non-zero, checkable) and satisfies the exclusion restriction (it reaches Y only through D, untestable). The Effect calls independence plus exclusion validity. Randomness does not give exclusion, so it is defended by argument.
:::
