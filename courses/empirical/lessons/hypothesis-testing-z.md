---
concept: emf:hypothesis-testing-z
title: "Hypothesis testing with the z-test: null hypothesis, standard error, p-value and confidence interval"
est_minutes: 12
---
:::: pretest {#hz-pre}
A sample of 80 students has a mean height of 172 cm; the national average is 176 cm. Is a 4 cm gap evidence that students differ from the nation?

::: answer
It depends on how much a sample mean wobbles from sample to sample, which depends on the spread of heights and on N. The lesson measures the gap in units of that wobble.
:::
::::

::: intuition {#hz-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:16,17,18,19,20,21,22,23"}
We observe a sample but care about the population: all students at the university. We know the sample mean exactly, but the population mean $\mu$ is unknown (p16). The test asks: if $\mu$ really were the benchmark, how surprising would our sample be?

**Example 1 (numeric, slides).** Heights of $N=80$ randomly drawn students: $\bar{x}=172$, $s=11$, benchmark 176 (p17). The [[null-hypothesis|null hypothesis]] is $H_0:\mu=176$; the alternative is $H_1:\mu\neq176$, two-sided because we ask "different", higher or lower (p18). The gap is $-4$ cm. To judge it, divide by the [[standard-error|standard error]], $s/\sqrt{N}=11/\sqrt{80}=1.2298$, the typical wobble of a sample mean. The result is the [[z-statistic|z statistic]] $-4/1.2298\approx-3.25$: the sample mean lies 3.25 standard errors below the benchmark (p20).

How surprising is that? The [[p-value|p-value]] is the probability of data at least this extreme if the null is true: about 0.001 (0.0011), two-tailed (p22). Since it is below 5%, reject $H_0$. Equivalent: the [[critical-value|critical value]] is $\pm1.96$, and $|-3.25|>1.96$ (p21). A third view is the [[confidence-interval|confidence interval]]: $172\pm1.96\times1.2298=172\pm2.41$, that is (169.59, 174.41), which excludes 176 (p23).

This works because the sample mean is approximately normal when observations are independent and N is large (the central limit theorem), p19. We use $s$ in place of the unknown population SD.

**Example 2 (real data, slides).** A regression coefficient is tested the same way (p43). In the exam-points regression, the German dummy has $\hat\beta_1=3.12$ with robust SE 0.35. Under $H_0:\beta_1=0$, $z=3.12/0.35\approx8.9$ (the table prints 8.94; the gap is rounding of the SE). Far beyond 1.96, so reject: German students score about 3.12 points more.
:::

:::: formal {#hz-formal src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:19,20,21,22,23,43"}
1. [assumption] Observations are independent and identically distributed, and N is large, so $\bar{X}$ is approximately normal (p19).
2. [definition] Standard error of the mean: $SE=s/\sqrt{N}$.
3. [definition] $z=\dfrac{\bar{x}-\mu_0}{s/\sqrt{N}}$. For a coefficient, $z=\hat\beta_1/SE(\hat\beta_1)$ (p43).
4. [definition] Two-tailed $p=2P(Z\ge|z|)$, using the [[standard-normal-cdf|standard normal CDF]].
5. [definition] Decision rule at 5%: reject $H_0$ if $p<0.05$, equivalently if $|z|>1.96$.
6. [definition] 95% CI: $\bar{x}\pm1.96\,s/\sqrt{N}$. It excludes $\mu_0$ exactly when the test rejects.
7. [economics] Stata prints this statistic as "t"; with N = 10,404 it equals z, so compare to 1.96 (p43). Stars mean p below 0.10, 0.05, 0.01.
::::

:::: worked {#hz-work src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:17,18,19,20,21,22,23"}
**Worked example (exam-style, written for this app).** "A random sample of 80 students has mean height 172 cm and SD 11 cm. Test at 5% whether the mean height of all students differs from 176 cm. State the hypotheses, compute the SE and z, decide, and give and interpret the 95% CI."

1. Argument: a gap is only large relative to the wobble of the sample mean, so convert it to standard errors.
2. $H_0:\mu=176$ against $H_1:\mu\neq176$.
3. $SE=11/\sqrt{80}=1.2298$ and $z=(172-176)/1.2298\approx-3.25$.
4. $|z|=3.25>1.96$ (p about 0.001 < 0.05), so reject $H_0$.
5. CI: $172\pm1.96\times1.2298=172\pm2.41$, i.e. (169.59, 174.41). We are 95% confident, in the repeated-sampling sense, that the interval covers the true mean; 176 lies outside it, consistent with rejection.
6. **Conclusion:** the mean height of all students differs significantly from 176 cm; the plausible values are about 169.6 to 174.4 cm.

::: why Why does the CI agree with the test?
Both use the same SE and the same 1.96. The CI collects every benchmark value that would not be rejected, and 176 is not among them.
:::
::::

::: connections {#hz-conn src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:19,22,43"}
The next lesson shows how N, Type I and II errors and power fit in (the same test with N=20 does not reject). The same z logic reads every regression table in this course and tests abnormal returns in lecture 3. Common mistakes: reading the p-value as the probability that $H_0$ is true, mixing up the SD and the standard error, and forgetting that "fail to reject" is not "accept".
:::

:::: check {#hz-chk}
1. What is the standard error of a sample mean, and what does it measure?

::: answer
$s/\sqrt{N}$: how much a sample mean typically varies from sample to sample.
:::

2. A coefficient is 3.12 with SE 0.35. Is it significant at 5%? What is its approximate z?

::: answer
$z=3.12/0.35\approx8.9>1.96$, so yes, reject $\beta_1=0$.
:::

3. What happens to the z statistic if N is four times larger with the same $\bar{x}$ and $s$, and why?

::: answer
The SE halves (the $\sqrt{N}$ in the denominator doubles), so $|z|$ doubles, from 3.25 to about 6.5. A larger sample gives a more precise mean.
:::
::::

::: exam {#hz-exam}
The z-test is used for coefficients (p43) and abnormal returns later, and last year's exam gave formulas and allowed a calculator, so expect to compute SE, z and a CI and to interpret them. The exam-style question above was written for this app, not taken from a past exam.
:::

::: summary {#hz-sum}
State $H_0$ and $H_1$, divide the gap between the estimate and the null by its standard error, and compare $|z|$ with 1.96 (or $p$ with 0.05). The 95% CI is the estimate plus or minus 1.96 SE and agrees with the test. Coefficients are tested identically, as estimate divided by SE.
:::
