---
concept: emf:power-sample-size
title: "Sample size, precision and errors: Type I and Type II errors, power, and why a bigger biased sample does not help"
est_minutes: 12
---
:::: pretest {#pss-pre}
Same students, same mean height (172 cm), same spread, but one study measures 80 students and another 20. Which study is more likely to detect that the true mean differs from 176?

::: answer
The study with 80. The estimate is more precise, so the same 4 cm gap looks bigger relative to its noise. The lesson shows this with numbers.
:::
::::

::: intuition {#pss-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:24,25,26" source=general}
Recall the height test: $H_0:\mu=176$, sample mean 172, SD $s=11$. With $N=80$ the [[standard-error|standard error]] is $11/\sqrt{80}=1.23$, so $z\approx-3.25$ and the [[p-value|p-value]] is about 0.001: reject (p24). Now keep everything the same except $N=20$. The SE becomes $11/\sqrt{20}=2.46$, so $z=-4/2.46\approx-1.63$ and $p\approx0.10$: we cannot reject at 5% (p24). The gap of 4 cm did not change; only the noise around it did. The SE shrinks with $\sqrt N$, so more data means a sharper estimate.

**Fictional extension.** Suppose $N=320$ (fictional). Then $SE=0.615$ and $z=-6.5$, far beyond the [[critical-value|critical value]] 1.96. Quadrupling the sample halves the SE and doubles $|z|$.

Two ways to be wrong (p25). A [[type-i-error|Type I error]] means rejecting $H_0$ when it is true; its probability is the significance level $\alpha$ (here 5%). A [[type-ii-error|Type II error]] means failing to reject when $H_0$ is false, so we miss a real difference; its probability is $\beta$. The [[statistical-power|power]] of a test is $1-\beta$, the chance of catching a real difference. If the true mean is 172, the $N=20$ study misses it (Type II error), while the $N=80$ study finds it.

Why does $N$ help only one error? We choose $\alpha$ ourselves by choosing the critical value, so a larger sample leaves the Type I rate at $\alpha$ but lowers the Type II rate, i.e. raises power (p26). This is why we want as many observations as possible and no unnecessary filters (p24): throwing data away raises the SE.

There is a limit. A larger sample buys precision, not unbiasedness: if the sample is biased, a larger one gives a more precise wrong answer (p24).

Real-world example (general knowledge, not from the slides). A fund manager has a true edge of 1% a year, but returns are very noisy. With three years of data the SE is large and the test cannot reject "no edge" (Type II error). With thirty years the SE is much smaller and the same edge becomes detectable. If instead the data come only from funds that survived, thirty years just gives a precise estimate of the wrong thing.

Notation clash: on p25 $\beta$ is the Type II error probability, but from p40 $\beta_0,\beta_1$ are regression coefficients. Read it from context.
:::

::: visual {#pss-vis src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:24,25,26"}
| | $N=20$ | $N=80$ | $N=320$ (fictional) |
|---|---|---|---|
| SE $=11/\sqrt N$ | 2.46 | 1.23 | 0.615 |
| $z=-4/SE$ | -1.63 | -3.25 | -6.5 |
| p-value | about 0.10 | about 0.001 | not given |
| Decision at 5% | cannot reject | reject | reject |
:::

:::: worked {#pss-work src="exams/exam_final.pdf:1; slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:24,26"}
**Worked example (past exam Q1c, 2 points, answer unofficial).** "In the context of hypothesis testing, what is the primary reason that increasing the sample size makes hypothesis tests more powerful?" Options: 1 the standard error of the estimate increases; 2 larger samples reduce the mean; 3 larger samples are likely to lower the standard errors; 4 the hypothesis is less likely to be true; 5 it raises the critical value.

1. Argument: power is the chance to reject a false $H_0$. We reject when $|z|$ exceeds 1.96, and $z=(\bar x-\mu_0)/SE$. A smaller SE makes $|z|$ larger for the same gap, so rejection is more likely.
2. The SE is $s/\sqrt N$, so more observations lower it (heights: 2.46 at $N=20$, 1.23 at $N=80$).
3. **Conclusion:** option 3.
4. Why the others fail: 1 is backwards, the SE falls. 2 is wrong, a bigger sample does not change what the mean is, only how precisely we estimate it. 4 confuses the test with the truth: the sample size does not change whether $H_0$ holds. 5 is wrong, the critical value (1.96) is set by $\alpha$, not by $N$.

::: why Why does a bigger N not raise the Type I error rate?
Because the critical value is fixed by $\alpha$; if $H_0$ is true, we still wrongly reject exactly $\alpha$ of the time.
:::
::::

::: connections {#pss-conn src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:24,25,26"}
Later lectures judge results by their t-statistics, and the same logic applies: an insignificant result in a small sample is weak evidence of no effect, and a tiny effect can be significant with huge $N$ (see the OLS lesson on economic significance). Common mistakes: saying a bigger sample reduces bias, saying it lowers $\alpha$, and mixing up the two errors (Type I = false alarm, Type II = miss).
:::

:::: check {#pss-chk}
1. Define Type I and Type II error in the height example.

::: answer
Type I: concluding the mean differs from 176 when it equals 176. Type II: concluding "no difference" when the mean really is, say, 172.
:::

2. Fictional: $N=320$ with the same mean and SD. What are SE and $z$?

::: answer
$SE=11/\sqrt{320}=0.615$ and $z=-4/0.615=-6.5$.
:::

3. What happens to the Type I error rate and to power if $N$ rises from 80 to 320, and why?

::: answer
Type I stays at $\alpha$ (the critical value is fixed by $\alpha$). Power rises because the SE falls, so a real gap gives a larger $|z|$.
:::
::::

::: exam {#pss-exam}
Past exam Q1c (2 points) asks why a larger sample makes tests more powerful: lower standard errors. Expect the other options as distractors: the critical value, the mean or the truth of $H_0$ changing.
:::

::: summary {#pss-sum}
A Type I error rejects a true null (rate $\alpha$); a Type II error misses a real difference (rate $\beta$); power is $1-\beta$. More data lowers the SE, so $|z|$ grows and power rises, while the Type I rate stays at $\alpha$. A larger sample buys precision, not unbiasedness.
:::
