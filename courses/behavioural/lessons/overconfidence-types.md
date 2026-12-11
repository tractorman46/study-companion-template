---
concept: bf:overconfidence-types
title: "Overconfidence: miscalibration (overprecision) vs optimism (better-than-average), and why managers are prone to it"
est_minutes: 12
---
:::: pretest {#oct-pre}
Two forecasters predict next year's stock market return. Forecaster A expects 15% and says the outcome will almost surely land between 13% and 17%. Forecaster B expects 5% and says it will land between -20% and 30%. Both turn out wrong in different ways. Which of the two is "overconfident", and in what sense?

::: answer
Both can be, but in different senses. A is too sure of the precision of his forecast (a narrow range) and possibly too optimistic about the mean. B's wide range shows no overprecision. The lesson separates the two ideas: a biased mean (optimism) and a too-narrow spread (miscalibration).
:::
::::

::: intuition {#oct-int src="slides/ABF 3 - CEO Overconfidence.pdf:3,4,5,6,7,8,9,10; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:3"}
**Why start here.** Entrepreneurs start firms that mostly fail: 90% of startups fail overall, yet the odds of success are massively overestimated by entrepreneurs (slides 3-4). Among the reasons for failure, "no market need" (42%) is a forecasting error about one's own project (slide 5). Likewise, in the 1970s Royal Dutch/Shell geologists, young and with impeccable credentials, gave an exploratory site a 50% chance when the true chance was 30%, costing millions in dry wells (slide 6). Slide 6 separates two kinds of knowledge. Primary knowledge is technical expertise. Metaknowledge is knowing the limits of that expertise. The geologists had the first and lacked the second.

**Definition.** Overconfidence is a behavioural bias: people overestimate the accuracy of their information and/or their ability relative to a reference group (slide 7). It is a heuristic, because assessing your own judgment is costly in cognitive resources. It comes in two types (slides 7-9).

1. **Miscalibration (overprecision):** excessive confidence in the accuracy of your information. Your forecast range is too narrow, so you underestimate the volatility of random events (slide 8). The paper uses "miscalibration" and "overprecision" interchangeably (BGH p.3).
2. **Optimism (the better-than-average effect):** you rate your skills as above the average person's. Over 80% of survey respondents think they are better-than-average drivers (slide 9).

**Mean versus volatility.** The two types hit different moments of a forecast (slide 10, BGH p.3). An optimist overestimates the mean of a firm's future cash flow. A miscalibrated person underestimates its volatility. A forecaster can have either, both or neither, and data containing both a point forecast and an interval can separate them.

**Example 1 (numeric).** In the CFO survey of the next lesson, CFOs gave 80% intervals for the S&P 500 return. The average interval width was 14.5%, while the historical spread between the 10th and 90th percentile of one-year returns was 42.2% (BGH p.4). So the typical CFO draws a range about a third as wide as history justifies.

**Example 2 (real world).** The Shell geologists: the point estimate (50%) was too high, and their confidence in it was too strong.

**Not sentiment.** Slide 9 stresses that optimism here differs from sentiment. Optimism is about one's own skill or one's own firm. Sentiment is a market-wide belief about assets in general. A manager can be optimistic about his own firm in a market he considers fairly priced.
:::

:::: worked {#oct-work src="slides/ABF 3 - CEO Overconfidence.pdf:7,8,9,10; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:3"}
**Worked example (fictional numbers).** Ten analysts each give an 80% interval for the next outcome. Calibration means about 8 of 10 intervals contain the outcome. Suppose only 3 do. Then the hit rate is 30% against a stated 80%, so the intervals are too narrow: miscalibration. Now suppose that, quarter after quarter, analyst X forecasts a mean of 12% while outcomes average 6%, with a wide interval, and analyst Y forecast a mean of 6% with a very narrow interval.

1. X's error is in the first moment (the mean): optimism. Her wide interval shows no overprecision.
2. Y's mean is right but his spread is too small: miscalibration without optimism.
3. **Conclusion:** optimism is a bias in the mean, miscalibration a bias in the volatility, and one can occur without the other.

::: why Why does a 30% hit rate against an 80% interval show overprecision, not bad luck?
With ten intervals, 3 hits is far from the expected 8, and the same shortfall across many forecasts (the real CFO data) is systematic. The intervals are too narrow relative to how uncertain the outcome really is.
:::
::::

::: connections {#oct-conn src="slides/ABF 3 - CEO Overconfidence.pdf:12,13,2; readings/S3-1 Ben-David, Graham & Harvey (2013) - Managerial miscalibration.pdf:3"}
**Why managers.** Slide 12 says managers are probably more overconfident than the general population, for two reasons. Self-selection: overconfident people more readily apply for managerial jobs and win contests, because they accept more risk. Job characteristics: overconfidence is high for tasks with low predictability and no fast, clear feedback, and when you are in control or knowledgeable. That is the "paradox of expertise", and corporate investment checks every box.

**Later.** Miscalibration is measured in the CFO survey; optimism, with the illusion of control, in the CEO option-exercise measures. Slide 13 then ties both to distorted investment.

**Mistakes.** Calling any forecast error "overconfidence" (it needs a stated confidence or a self-rating), treating optimism as market sentiment, and forgetting that a wide range from a biased mean is not miscalibration.
:::

:::: check {#oct-chk}
1. Define the two types of overconfidence and say which moment each distorts.

::: answer
Miscalibration (overprecision): too narrow a range, so the volatility (second moment) is underestimated. Optimism (better-than-average): own skill or prospects overrated, so the mean (first moment) is overestimated.
:::

2. Why are managers more prone to overconfidence than the general population?

::: answer
Self-selection (overconfident people seek and win manager jobs) and job characteristics (low predictability, slow feedback, being in control, expertise: the paradox of expertise).
:::

3. Perturbation: a CFO forecasts the correct mean return but gives an interval half as wide as before. What changed, and why?

::: answer
Miscalibration rose and optimism did not: the mean is unchanged, but the narrower interval means a lower perceived volatility.
:::
::::

::: exam {#oct-exam}
Slide 9 poses "why is optimism different from sentiment?" as an open prompt, and the exam is short open questions on slides and papers (lecture 1 p5). Be ready to define both types and place each in the mean or the volatility.
:::

::: summary {#oct-sum}
Overconfidence overestimates the accuracy of one's information or ability. Miscalibration (overprecision) is too narrow a range, so volatility is underestimated, while optimism (better-than-average) overestimates the mean and concerns one's own skill, unlike market sentiment. Managers are prone to both through self-selection and job characteristics.
:::
