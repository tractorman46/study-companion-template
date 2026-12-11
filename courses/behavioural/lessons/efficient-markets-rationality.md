---
concept: bf:efficient-markets-rationality
title: "Rational choice and efficient markets: the benchmark behavioral finance departs from"
est_minutes: 5
---
:::: pretest {#emr-pre}
If some traders make mistakes, must prices be wrong?

::: answer
Not necessarily. It depends on whether the mistakes point in the same direction. The lesson shows why random errors cancel out and systematic ones do not.
:::
::::

::: intuition {#emr-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:2,7,8,9" source=general}
Traditional finance assumes agents are fully rational. The slides list four principles of rational choice: use all available information; framing has no impact, so content matters and form does not; choices are consistent with expected utility (weigh each outcome's value by its probability and sum); and expectations are updated correctly by Bayes' law when new information arrives. A key consequence is that there is no overreaction and no reversal.

From this follows the [[efficient-market-hypothesis|efficient market hypothesis]]. Price equals [[fundamental-value|fundamental value]], the discounted sum of expected future cash flows. The probabilities of future states are estimated correctly, and the discount rate reflects only risk and patience. There is no role for sentiment, and any deviation is quickly traded away. The slides distinguish three forms by what information prices reflect: weak (past public information only), semi-strong (all public information) and strong (public and private information).

Behavioral finance keeps the question but drops the assumption. If some agents are not fully rational, prices can deviate systematically from fundamental value, which is [[mispricing|mispricing]]. The slides give two ingredients. The first is behavioral biases: investors neglect information or trade on non-fundamentals such as sentiment. The second is limits to arbitrage: rational traders cannot always correct the mispricing, because doing so is costly or risky, so it can be large and long-lived.

Why do random errors cancel while systematic ones do not? This is our reasoning, not the slides'. Suppose half of the mistaken traders are too optimistic and half too pessimistic. Their extra buying and selling offset each other, and the price stays near fundamental value. If everyone errs the same way, as in a shared sentiment or a shared bias, the net demand is one-sided and the price moves away from fundamental value. A tiny fictional numeric case: if optimists add 100 shares of demand and pessimists remove 100, the net push is 0. If both groups err upward and add 100 each, the net push is 200.
:::

:::: check {#emr-chk}
1. A fictional market has noise traders whose mistakes are equally often too high and too low. Is the price necessarily mispriced? What if they all get excited by the same story?

::: answer
Mistakes in both directions offset, so no systematic mispricing. A shared story makes errors one-sided, so they no longer cancel and the price can move away from fundamental value.
:::
::::

::: exam {#emr-exam}
Expect short open questions asking you to define the efficient market hypothesis and its three forms, and to contrast it with the behavioral view (biases plus limits to arbitrage). Closed book (L1 p5).
:::

::: summary {#emr-sum}
Rational choice plus efficient markets means price equals fundamental value, with no role for sentiment. Behavioral finance says systematic biases move prices away from fundamental value, and limits to arbitrage stop rational traders from fully correcting this. Random errors cancel, systematic ones do not.
:::
