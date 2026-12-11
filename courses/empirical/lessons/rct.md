---
concept: emf:rct
title: "Randomized controlled trials and field experiments: design and analysis"
est_minutes: 5
---
:::: pretest {#rct-pre}
In a vaccine trial, why give the control group a salt-water injection instead of nothing?

::: answer
So that nobody, including the participants, knows who got the real vaccine. Otherwise the knowledge of being treated could change behaviour and results.
:::
::::

::: intuition {#rct-int src="slides/Lecture_Empirical_Methods_in_Finance_1.pdf:31,32,33,35,46"}
A [[rct|randomized controlled trial]] (RCT) is the [[random-assignment|random assignment]] idea turned into a research design: a coin decides who gets the [[treatment|treatment]] and who gets a [[placebo|placebo]] or sits in the [[control-group|control group]]. Because the coin ignores wealth, health or background, the two groups are alike on average, so any later difference in outcomes can be read as the [[causal-effect|causal effect]]. This is why the slides call it the gold standard. Many trials are also [[double-blind|double blind]]: neither participants nor the person administering the treatment know who received what, so expectations cannot colour the result.

The COVID-19 vaccine trial shows the logic. 46,331 participants without COVID were randomly given the vaccine or a salt-water placebo, and researchers watched who later tested positive. In the figure on p.33 of the deck, the control group's cumulative share testing positive climbs to roughly 0.035 after about 80 days, while the vaccine group stays below roughly 0.01, about 74% lower. These are read off a chart, so treat them as approximate. The gap is large enough that the slides' cartoon makes the point: good data means you hardly need statistics.

That is also the analysis rule. Once you have truly randomised data, you only check that the randomisation worked and then compare the average outcome in the two groups. Randomisation does the hard work that, with ordinary data, clever statistics would have to attempt.

In finance such experiments are rare. They are often not feasible, costly or ethically doubtful, and a field experiment, which runs in a real-world setting rather than a laboratory, usually needs a firm's cooperation. That scarcity is why the next lesson's paper, which managed it, is worth studying.
:::

:::: check {#rct-chk}
1. Why is comparing average outcomes enough in a successful RCT?

::: answer
Randomisation makes the groups alike on average apart from the treatment, so the difference in averages is the causal effect.
:::
::::

::: exam {#rct-exam}
Expect to explain why an RCT identifies a causal effect, what placebo and double blind add, and why finance rarely has such experiments. Each lecture ends by applying the method to a published paper (closed book, no calculators).
:::

::: summary {#rct-sum}
An RCT randomly assigns treatment and control, so groups are alike on average and a simple difference in averages is the causal effect. Placebos and double blinding protect against expectation effects. In finance, experiments are rare because of feasibility, cost, ethics and the need for firm cooperation.
:::
