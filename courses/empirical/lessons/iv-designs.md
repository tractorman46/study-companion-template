---
concept: emf:iv-designs
title: "IV designs in practice: judge-leniency and shift-share instruments"
est_minutes: 2
revised: 2026-12-06
revision_note: "Added the lecture's name for the design (judge IV, examiner design), the patent-examiner example and the link to Assignment 2."
---
:::: pretest {#ivd-pre}
Why might the harshness of a randomly assigned judge be a good instrument for a prison sentence? Answer: the judge is assigned by chance, but affects the sentence.
::::

::: intuition {#ivd-int src="readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf:44,45,46,47,48,51,54,55,56,57; slides/Lecture_Empirical_Methods_in_Finance_4-1.pdf:29,30"}
In a [[judge-leniency-design|judge-leniency design]] (the lecture says judge IV or examiner design), cases go by chance to decision makers who differ in harshness (one 1933 judge imprisoned 34% of cases, another almost 60%), so harshness moves the treatment without relating to the defendant. In the lecture, patent examiners differ in strictness and firms cannot choose theirs, conditional on art unit and year; the lecture's paper and Assignment 2 use this (see the Farre-Mensa lesson). The hard assumptions are [[exclusion-restriction|exclusion]] (a harsh judge may change plea bargaining) and [[monotonicity|monotonicity]] (a judge lenient on most may be harsh on some). Stevenson's Philadelphia bail study found pretrial detention raised conviction by 13%. A [[shift-share-instrument|shift-share (Bartik) instrument]] multiplies a place's initial shares by national shifts; it is valid if the shares or many shifts are exogenous.
:::

:::: check {#ivd-chk}
1. Name one way a randomly assigned judge could violate exclusion.

::: answer
A harsher judge raises the expected penalty, which changes plea bargaining and so affects the outcome directly, not only through detention.
:::
::::

::: summary {#ivd-sum}
Judge-leniency (judge IV, examiner) designs use random assignment of decision makers as the instrument and worry about exclusion and monotonicity. Shift-share instruments combine initial shares with national shifts. Both give LATEs.
:::
