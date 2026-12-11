---
concept: bf:chang-solomon-westerfield-2016
title: "Chang, Solomon & Westerfield (2016): cognitive dissonance, delegation and the (reverse) disposition effect"
est_minutes: 12
revised: 2026-12-06
revision_note: "Added a mock-style worked answer (a/b/c) and a bf-s01 exam note"
---
:::: pretest {#csw-pre}
Investors tend to sell winning stocks. Would you expect them to sell winning mutual funds too? Why or why not?

::: answer
Many would guess yes, if the cause is a stable preference. The paper finds the opposite for funds: investors sell losing funds. This is the [[reverse-disposition-effect|reverse disposition effect]].
:::
::::

::: intuition {#csw-int src="slides/ABF 5 - Individual Investors.pdf:44,45; readings/S5-1 Chang, Solomon & Westerfield (2016) - Looking for someone to blame.pdf:1,2"}
**Question.** There are two facts: the [[disposition-effect|disposition effect]] in direct stock holdings, and the opposite pattern in mutual funds, visible in the [[performance-flow-relation|performance-flow relation]] (slide 44; CSW p.2). The puzzle is a greater propensity to sell winning stocks and losing funds.

**Proposed explanation: [[cognitive-dissonance|cognitive dissonance]]** (Festinger 1957), the discomfort from inconsistent choices or beliefs, acute when the self-concept is involved (CSW p.2). "I bought this for a good reason" clashes with "it lost money". A paper loss can be rationalised as temporary; a realised loss makes the mistake permanent (CSW p.2). With a delegated asset, the investor can resolve the clash by blaming the manager (CSW p.3). Slide 45 gives the four cases:

| Asset | Gain | Loss |
|---|---|---|
| Stock | sell: "great stock picker, taking profits" | keep: "still a great picker, the market is wrong" |
| Fund | keep: "I found a great manager" | sell: "it is the manager's fault" |
:::

:::: formal {#csw-formal src="slides/ABF 5 - Individual Investors.pdf:46,47,48; readings/S5-1 Chang, Solomon & Westerfield (2016) - Looking for someone to blame.pdf:3,4"}
1. [definition] Data: the Barber and Odean (2000) brokerage data set (CSW p.3).
2. [definition] Regression of a sale dummy on a Gain dummy (1 if the position is above its purchase price). The constant is the probability of selling at a loss; the Gain coefficient is the change in percentage points at a gain (slide 46).
3. [economics] Within-investor comparison: the pattern holds for investors who hold stocks and funds at once, so stable preferences alone cannot explain it (slide 46; CSW p.3).
4. [economics] Placebo: index funds have the same institutional details as active funds, but the manager is a less credible target for blame (slide 47; CSW p.3).
5. [definition] Experiment: undergraduates trade preselected real stocks and funds at daily closing prices for 12 weeks (CSW p.4; slide 48). Story treatment: the stated reason for buying is shown on the sell screen, to raise dissonance. Fire treatment: "Buy/Sell/Portfolio performance" becomes "Hire/Fire/Fund manager's performance", to raise manager salience (slide 48; CSW p.4).
::::

::: intuition {#csw-res src="slides/ABF 5 - Individual Investors.pdf:46,47,48,49"}
**Trading data** (slide 46). Stocks: constant 0.2170, Gain 0.0391 (N 1,811,176): a 21.70% sale probability at a loss and 25.61% at a gain. Funds: constant 0.3249, Gain -0.0656 (N 354,125): 32.49% at a loss and 25.93% at a gain. Both are significant; the slide's "3.91% more likely" means percentage points.

**Index funds** (slide 47). Index funds: Gain 0.0035, not significant. For equity funds, Gain is -0.0662 and Index x Gain is +0.0697: index funds lose the reverse effect and behave like stocks (Index x Gain against stocks is -0.0357, not significant).

**Experiment** (slide 48). Both treatments increase the disposition effect in stocks and the reverse effect in funds. Slide 49 summarises: both effects exist in the same investors at the same time; they are not purely preferences or skill; more dissonance raises both; perceived delegation relates to the reverse effect.
:::

:::: worked {#csw-work src="slides/ABF 5 - Individual Investors.pdf:44,45,46,47,48,49"}
**Mock-style practice question (written for this app, not from a real exam).** "Delegation and the disposition effect. a) What puzzle do Chang, Solomon and Westerfield (2016) document, and what do they find? (2 points) b) Explain the cognitive dissonance mechanism and the evidence the authors give for it. Name one weakness. (4 points) c) Why do index funds not show the reverse disposition effect? (2 points)"

**a)** Investors show the disposition effect in stocks: they sell winners more than losers (21.70% sale probability at a loss, 25.61% at a gain). In mutual funds the pattern reverses: 32.49% at a loss and 25.93% at a gain, the reverse disposition effect. Both appear in the same investors.

**b)** Cognitive dissonance is the discomfort of holding inconsistent choices and beliefs. A realised loss on a stock the investor picked admits a mistake, so they keep it. A fund loss can be blamed on the manager, so they sell. Evidence: (1) the within-investor comparison, where investors who hold both stocks and funds show opposite behaviour, so stable preferences cannot explain it; (2) the index-fund placebo, where the reverse effect vanishes (Gain 0.0035, not significant) because the manager is a weak target for blame; (3) the experiment with students trading real stocks and funds for 12 weeks. The Story treatment (the purchase reason shown on the sell screen) raises dissonance, and the Fire treatment ("Hire/Fire the fund manager") raises manager salience. Both increase the disposition effect in stocks and the reverse effect in funds. Weakness: the experiment uses students, so external validity is open, and dissonance is manipulated, not measured directly.

**c)** Index funds have the same institutional details as active funds, but a passive manager is not credible to blame for a loss. Delegation does not resolve the dissonance, so investors treat index funds like stocks. This supports dissonance and delegation over rational performance chasing, since index funds have no manager skill to learn about.
::::

::: breaks {#csw-breaks src="slides/ABF 5 - Individual Investors.pdf:46,47,48,49; readings/S5-1 Chang, Solomon & Westerfield (2016) - Looking for someone to blame.pdf:3,4"}
**Mechanism.** Realised losses create dissonance, paper losses can be rationalised, and delegation allows scapegoating. The paper says variation across asset classes is driven by the propensity to sell losses, because only losses create dissonance (CSW p.3).

**Alternatives addressed.**
- *Preferences or clienteles:* unlikely, because the pattern holds within investors (CSW p.3). Purely return-based preferences (prospect theory, realisation utility) need another factor to explain funds (CSW p.3).
- *Learning about manager skill:* the experiment tries to rule out learning and moral hazard (slide 48); a survey shows treatments do not change self-reported learning on average (CSW p.4).
- *Rational performance chasing:* the placebo helps, since index funds have no manager skill to learn about, and the effect disappears there (slide 47).

**Limits.** The experiment uses students, so external validity is open. The brokerage data are the Barber and Odean (2000) set, an older sample of one broker's clients, so it may not describe today's investors. Dissonance is not measured directly, only manipulated through the treatments.
:::

::: connections {#csw-conn src="slides/ABF 5 - Individual Investors.pdf:37,40,49"}
**Course links.** It extends the [[disposition-effect|disposition effect]] lesson, whose explanation uses [[prospect-theory|prospect theory]], [[loss-aversion|loss aversion]] and [[mental-accounting|mental accounting]]. It links to fund flows chasing returns (slide 37) and the smart versus dumb money debate (slide 40, [[dumb-money|dumb money]]). Slide 49 draws the lesson: who is perceived as responsible matters, not only realised gains and losses, which challenges purely preference-based explanations.

**Common mistakes.** Reading "3.91% more likely" as a relative change, and saying that index funds show no effect at all (CSW p.3: a small, directionally positive effect, close to stocks).
:::

:::: check {#csw-chk}
1. What is the probability of selling a fund at a loss and at a gain, per slide 46?

::: answer
32.49% at a loss (the constant) and 25.93% at a gain (0.3249 - 0.0656).
:::

2. Why are index funds a useful test, and what do they show?

::: answer
Same institutional details as active funds, but the manager is a weak target for blame. The reverse effect disappears (Gain 0.0035, not significant), as dissonance theory predicts.
:::

3. Suppose delegation did not matter and only preferences did. What would the within-investor comparison show?

::: answer
The same investor would treat stocks and funds alike. The finding of opposite behaviour in the same investors argues against this.
:::
::::

::: exam {#csw-exam}
Signal bf-s01: the mock exam asks one three-part question per lecture, mostly on a paper. Lecture 5 had none (the lecture 6 question was on Fang et al.), so any required paper can be the one asked. Be ready to explain the puzzle, the dissonance mechanism, the index fund placebo, the experiment and a limitation.
:::

::: summary {#csw-sum}
Investors sell winning stocks but losing funds. Cognitive dissonance explains why: a realised loss on a self-chosen stock admits a mistake, but a fund loss can be blamed on the manager. Index funds, where blame is less credible, lose the reverse effect, and the experimental treatments raise both effects.
:::
