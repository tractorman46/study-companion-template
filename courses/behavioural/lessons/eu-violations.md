---
concept: bf:eu-violations
title: "Violations of expected utility: certainty, reflection and framing effects"
est_minutes: 5
---
:::: pretest {#euv-pre}
Would you take USD 3,000 for sure, or an 80% chance of USD 4,000 (otherwise nothing)?

::: answer
Most people (80%) take the sure thing, though the gamble has the higher expected value (USD 3,200 against 3,000). The lesson shows why that is hard to square with expected utility.
:::
::::

::: intuition {#euv-int src="slides/ABF 1 - Limits to Arbitrage and Behavioral Finance.pdf:37,38,39,40,41,42,43,44"}
[[expected-value|Expected value]] is $\sum p_ix_i$. Expected utility (EU) is $\sum p_iu(x_i)$, with a [[utility-function|utility function]] $u$ (p.37). It is **normative**: it says how we should decide, while prospect theory is **descriptive**: how we do decide (p.37). Under EU a gamble is accepted if $EU(w+x_1,\dots)>EU(w)$, with $w$ wealth (p.38). Risk aversion means preferring a certain $x$ to any risky outcome with expected value $x$, which implies concave $u$: in the figure, for a fair bet of $\pm x$ the utility $u(W)$ lies above the chord value $0.5u(W-x)+0.5u(W+x)$, and that gap is risk aversion (p.38-40).

**[[certainty-effect|Certainty effect]].** The independence axiom says that if B is preferred to A, then B mixed with something in probability $p$ is preferred to A mixed likewise (p.42). Problem 1: A (USD 4,000, 80%) against B (USD 3,000, 100%): 20% pick A, 80% pick B (EV 3,200 against 3,000). Problem 2: A (USD 4,000, 20%) against B (USD 3,000, 25%): 65% pick A, 35% pick B (EV 800 against 750). Problem 2 is Problem 1 with probabilities divided by 4, so EU forbids the switch; but going from 100% to 25% matters more than from 80% to 20% (p.42).

**[[reflection-effect|Reflection effect]].** Over losses the pattern mirrors the gains (p.43):

| Problem | Gains: choice shares | Losses: choice shares |
|---|---|---|
| 1: (4,000, 80%) vs 3,000 sure | 20 / 80 | 92 / 8 |
| 2: (4,000, 20%) vs (3,000, 25%) | 65 / 35 | 42 / 58 |
| 3: (3,000, 90%) vs (6,000, 45%) | 86 / 14 | 8 / 92 |
| 4: (3,000, 0.2%) vs (6,000, 0.1%) | 27 / 73 | 70 / 30 |

Shares are for the first / second option (as listed on the slide). Risk aversion over gains goes with risk seeking over losses, and certainty raises the appeal of sure gains and the aversion to sure losses.

**[[framing-effect|Framing effect]].** The same problem framed differently gets different answers (p.44). Version 1 is Problem 2 above. Version 2 has two stages: a 75% chance of USD 0, a 25% chance to reach stage 2, where one chooses A (USD 4,000, 80%) or B (USD 3,000 sure). Final probabilities are identical, but 22% choose A and 78% choose B, against 65% and 35% in version 1.
:::

:::: check {#euv-chk}
1. Why do the answers in Problems 1 and 2 violate EU?

::: answer
Problem 2 is Problem 1 with win probabilities divided by 4, so independence requires the same preference, but most switch from the sure option to the riskier one (p.42).
:::
::::

::: exam {#euv-exam}
Likely: state one violation (certainty, reflection, framing), describe the evidence in a sentence, and say which EU principle it breaks.
:::

::: summary {#euv-sum}
EU is a normative theory with concave utility for risk aversion. People violate it: they overvalue certainty, are risk averse over gains and risk seeking over losses, and answer differently when the same problem is framed differently. These findings motivate prospect theory.
:::
