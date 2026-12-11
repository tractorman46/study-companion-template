---
concept: emf:distributions-summary-stats
title: "Variables and distributions: variable types, percentiles, mean vs median, variance, outliers and winsorizing"
est_minutes: 12
---
:::: pretest {#dss-pre}
Five students score 2, 4, 4, 6 and 9 points, and then the 9 is mistyped as 90. Which is bigger: the change in the mean or the change in the median?

::: answer
The mean jumps a lot, the median does not move. The lesson shows why: the mean uses the size of every value, the median only the middle one.
:::
::::

::: intuition {#dss-int src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:2,3,4,6,7,8,9,10,11,12,13,14"}
The course data are 10,404 students who took a first-year exam, each observed once (p2). A [[distribution|distribution]] is the description of how often each value of a variable comes up. "92% of students are German" is a full description of that variable's distribution (p4). Any other description, such as a mean, is a summary of it. A variable is the recorded quantity; an observation is one value of it: one student's points is an observation, all 10,404 students' points is a variable (p3). Visualize early, because a chart shows data errors, outliers and irregularities at once (p6).

The type of variable decides how to describe it (p7-9). A discrete variable takes a finite set of values; a [[dummy-variable|dummy]] is the special case with only 0 and 1 (German or not). A [[categorical-variable|categorical variable]] such as major is nominal (no natural order) or ordinal (a natural order). A continuous variable, such as height or a daily return, takes any value in a range.

For continuous and ordinal variables use [[percentile|percentiles]]: the X-th percentile is the value below which X% of the sample lies, and the 50th is the [[median|median]]. Exam points have 25th percentile 21, median 28 and 75th percentile 34.5 (p10). The mean is 27.46 and the standard deviation 9.54 (p12).

**Example 1 (numeric, fictional).** Take 2, 4, 4, 6, 9. The mean is 25/5 = 5 and the median, the middle value, is 4. Replace 9 by 90. The mean becomes 106/5 = 21.2, but the median is still 4. The mean adds up every value, so one extreme value drags it; the median only counts how many values lie on each side.

**Example 2 (real data, slides).** Daily US stock returns (39,135,956 observations) have a largest value of 39.7253, which is +3,972%, a skewness of 53.4 and a kurtosis of 31,192 (p13). A few [[outlier|outliers]] dominate those statistics. They may be genuine extremes or data errors, so visualize first and then [[winsorizing|winsorize]] lightly: set the top and bottom 0.5% of values (by year) to the cut-off values (p13). Winsorizing trims the influence of extremes, not the data.
:::

:::: formal {#dss-formal src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:14,15"}
1. [definition] The [[variance|variance]] is the average squared deviation from the mean (p14): subtract the mean from each observation, square, then average.
2. [definition] The sample version divides by $n-1$ instead of $n$: $s^2=\frac{n}{n-1}\cdot\frac{1}{n}\sum_{i=1}^{n}(x_i-\bar{x})^2$.
3. [definition] The [[standard-deviation|standard deviation]] is $s=\sqrt{s^2}$, in the units of the variable. Exam points: $s=9.5$.
4. [economics] Squaring makes big deviations count a lot, so variance and SD are sensitive to outliers. The slides' density plots (p15) show a wider spread as a flatter, wider density.
5. [identity] Fictional check with 2, 4, 4, 6, 9 (mean 5): squared deviations are 9, 1, 1, 1, 16, total 28, so $s^2=28/4=7.0$ and $s=2.646$.
::::

:::: worked {#dss-work src="exams/exam_final.pdf:1; slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:10,13,14"}
**Worked example (past exam Q1a, 2 points, no official answer).** "Which summary statistic is least affected by extreme values?" Options: 1 Variance, 2 Median, 3 Standard deviation, 4 Mean, 5 Kurtosis.

1. Argument: ask for each statistic how a single extreme value enters it.
2. Variance squares each deviation from the mean, and the SD is its square root, so both still grow with the extreme value. Kurtosis raises deviations to a power (the slides show 31,192 for returns with an extreme value, p13). The mean adds every value, so it moves with each one (5 becomes 21.2 in the example above).
3. The median depends only on the ordering of values: replacing 9 by 90 leaves it at 4.
4. **Conclusion:** option 2, the median.

::: why Why does the median not move when the largest value grows?
The median is the middle value of the sorted list. Making the top value bigger does not change which value is in the middle.
:::
::::

::: connections {#dss-conn src="slides/Lecture_Empirical_Methods_in_Finance_2-2.pdf:13,14"}
The next lesson uses the mean and SD to build the z-test, and the SD becomes the standard error of an average. Later lectures work with daily returns, where outliers are the norm, so winsorizing and plotting come back. Common mistakes: dividing by $n$ instead of $n-1$ for the sample variance, calling the mean "robust", and deleting an outlier without checking whether it is real.
:::

:::: check {#dss-chk}
1. Name the variable type: (a) major, (b) height, (c) German yes/no.

::: answer
(a) categorical (nominal); (b) continuous; (c) dummy (discrete, taking 0 or 1).
:::

2. Fictional: 2, 4, 4, 6, 9. What is the sample variance?

::: answer
Mean 5, squared deviations total 28, divided by $n-1=4$ gives 7.0 (SD 2.646).
:::

3. What happens to the mean and the median if the 9 becomes 90, and why?

::: answer
The mean rises from 5 to 21.2; the median stays at 4. The mean uses the size of every value, the median only the middle position.
:::
::::

::: exam {#dss-exam}
Past exam Q1a (2 points) asks which statistic is least affected by extreme values; Q1 is six multiple-choice questions on lecture 2. Last year's exam provided formulas and allowed a calculator, so know what each statistic means rather than memorizing formulas.
:::

::: summary {#dss-sum}
A distribution says how often each value occurs; the variable type decides how to describe it. Percentiles and the median describe the middle and are robust to extremes, while the mean, variance, SD and kurtosis are not. The sample variance divides by $n-1$. Plot the data first and winsorize lightly if outliers are not real.
:::
