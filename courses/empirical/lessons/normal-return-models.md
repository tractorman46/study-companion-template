---
concept: emf:normal-return-models
title: "Normal-return models: means-adjusted, market-adjusted and market model"
est_minutes: 12
revised: 2026-12-06
revision_note: "Now based on the lecture slides: the five normal-return models, the estimation and event windows, real Amazon and IBM betas, and the synthetic-control critique."
---
:::: pretest {#nrm-pre}
A stock rises 3% on the day of its announcement, and the whole market also rose 3% that day. Is that news about the firm?

::: answer
Probably not. The stock may just have moved with the market. The lesson builds predictions that remove the market's part.
:::
::::

::: intuition {#nrm-int src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:11,21,22,23,24; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:9,10,11,12,15"}
The event-study idea needs a prediction of the stock's return without the event: its normal return. The abnormal return is the actual return minus it, $AR_{i,t} = R_{i,t} - E[R_{i,t}]$ (slides p25). The models differ only in how they fill in $E[R_{i,t}]$. The simplest assumption is that the counterfactual is the market return (the market-adjusted model, p11); this implicitly assumes a beta of 1, so the stock co-moves one-to-one with the market (p21). In practice some stocks co-move more than others, so the market model estimates the link (p21).

The procedure uses two stretches of time (pp.22-23). The estimation window, e.g. days $[-100, -5]$, is used to fit the model. The event window, e.g. $[-2, +5]$, is where we apply it and compare. The gap between them keeps the event from affecting the estimates of $\alpha_i$ and $\beta_i$. (The reading calls these the [[estimation-period|estimation period]] and the [[observation-period|observation period]].)

The slides list the choices (p25): raw ($E[R]=0$), market-adjusted ($E[R]=R_m$), the [[market-model|market model]] ($E[R]=\alpha_i+\beta_i R_m$, estimated in the estimation window), the mean-adjusted model ($E[R]=\bar R_i$, the estimation-window average; see [[means-adjusted-model|means-adjusted model]]) and factor models that add size (SMB) and value (HML) factors.

**Example 1 (numeric).** A stock with beta 0.5 and a market gain of 5% is expected to gain 2.5% from the market alone (Effect p.7); that is removed before looking for an event effect.

**Example 2 (real world, slides p24).** Estimated over $[-100, -5]$ before their 2001 patent grants, Amazon has a beta of 1.81 and IBM of 0.89. With $\alpha = 0$ and a market return of 1%, the expected return is 1.81% for Amazon and 0.89% for IBM. Subtracting the same market return from both would be wrong for each.
:::

:::: formal {#nrm-formal src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:25; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:10,11"}
Notation (slides p25): $AR_{i,t} = R_{i,t} - E[R_{i,t}]$.
1. [definition] Mean-adjusted: $E[R_{i,t}] = \bar R_i$, the estimation-window average. It ignores what the market does.
2. [definition] Market-adjusted: $E[R_{i,t}] = R_{m,t}$. It assumes the stock moves one-for-one with the market.
3. [definition] Market model: in the estimation window fit $R_{i,t} = \alpha_i + \beta_i R_{m,t} + \varepsilon_{i,t}$ by [[ols-regression|OLS]].
4. [identity] In the event window, $E[R_{i,t}] = \alpha_i + \beta_i R_{m,t}$ with the estimated $\alpha_i, \beta_i$ and the actual $R_{m,t}$; the fit is never redone there.
5. [economics] Market-adjusted is the market model with $\alpha = 0$ and $\beta = 1$. Only models 2 and 3 move with the market, so only they keep a market-wide move from looking like a firm effect.
::::

:::: worked {#nrm-work src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:12,24,25"}
**Worked example (past exam Q2.2, `exams/exam_final.pdf` p3, 3 points, no official answer).** "What is the difference between a market model and a market-adjusted model? (2 sentences max.)" We argue first, then illustrate with real numbers from the slides.

1. Argument: the market-adjusted model fixes the normal return at the market return, so it has no parameters and nothing is estimated; it assumes beta = 1 (p11, p21). The market model estimates $\alpha_i$ and $\beta_i$ by regression in the estimation window and predicts $\alpha_i + \beta_i R_{m,t}$ (p22, p25).
2. Amazon, grant day 13/11/2001: return +3.4%, market +1.9% (p12). Market-adjusted: $AR = 3.4 - 1.9 = +1.5\%$ (p12).
3. Market model with $\alpha = 0$ and $\beta = 1.81$ (p24): expected $1.81 \times 1.9 = 3.44\%$, so $AR \approx 3.4 - 3.44 = -0.04\%$, about zero.
4. IBM, 11/12/2001: return +1.5%, market -0.2% (p12). Market-adjusted: $AR = +1.7\%$. Market model ($\beta = 0.89$, $\alpha = 0$): expected $0.89 \times (-0.2) = -0.178\%$, so $AR = 1.5 + 0.178 \approx 1.68\%$.
5. **Conclusion:** Model answer: "The market-adjusted model takes the market return as the normal return, which assumes a beta of 1 and estimates nothing. The market model estimates a stock-specific alpha and beta in an estimation window and predicts alpha plus beta times the market return."

The slides give the betas and the market-adjusted ARs. Setting $\alpha = 0$ is the slides' simplification (p24), and the market-model ARs in steps 3 and 4 are our illustration, not numbers on the slides.
::::

::: breaks {#nrm-breaks src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:36,37; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:10,15"}
- **The pre-event relationship stops holding.** The market model uses estimation-window alpha and beta, so if the stock's link to the market changes, predictions are wrong and the gap is blamed on the event.
- **Wrong dates or other news.** Fitting on event-window data lets the event leak into the prediction; other news in a long window gets mixed with the event (Effect pp.15-16).
- **Model error in the abnormal return (slides p36-37).** If the normal-return model is wrong, the AR contains model error. It is large when the market moves a lot in the window, when the horizon is long, or when the event timing is related to market conditions. [[synthetic-control|Synthetic control]] replaces the model with a weighted portfolio of stocks without the event that matched the event firms' returns before it. Example (Geithner, 21 Nov 2008 news leak): the effect on connected banks over days 0 to 10 is 2.0% against the average of other stocks, 1.6% with the one-factor (market) model, 1.4% with the three-factor model, but only 0.4% with synthetic control. Connected banks' betas are 1.43 against 0.83 for other banks and the market rose about 7% on day 0, so the beta gap alone creates about $0.6 \times 7 = 4.2$, i.e. roughly 4 points that day.
:::

::: connections {#nrm-conn src="slides/Lecture_Empirical_Methods_in_Finance_3-2.pdf:21,22,25; readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf:10,11,15"}
The next lesson computes and tests abnormal returns. Common mistakes: estimating the model in the event window and using prices instead of returns.
:::

:::: check {#nrm-chk}
1. Define the estimation window and the event window, and say what each is used for.

::: answer
The estimation window (e.g. $[-100, -5]$) is well before the event and is used to fit the model; the event window (e.g. $[-2, +5]$) is where we predict and compare. There is a gap so the event does not affect alpha and beta (slides p22-23).
:::

2. On a day the whole market crashes by 4%, which of the models gives a misleading gap for a stock unaffected by news, and why?

::: answer
The mean-adjusted model: it predicts the usual average, but the stock would probably have fallen with the market, so the gap wrongly looks like a firm effect. The market-based models predict a fall.
:::

3. Perturbation: a stock has beta 2 and alpha 0, and on the event day the market is +1% and the stock +2%. What is the abnormal return under the market-adjusted and market models?

::: answer
Market-adjusted: 2 - 1 = +1%. Market model: 2 - 2 x 1 = 0%. The high beta means the stock was expected to rise 2%, so no news is needed to explain the move.
:::
::::

::: exam {#nrm-exam}
Last year's exam Q2.2 (3 pts, no official answer): "What is the difference between a market model and a market-adjusted model? (2 sentences max.)" (`exams/exam_final.pdf` p3). Signal emf-s02: the exam is linked more closely to the assignments (lecture 1 p16); Assignment 1 is an event study. No calculators, so expect simple numbers.
:::

::: summary {#nrm-sum}
A normal-return model predicts a stock's return without the event, $AR_{i,t} = R_{i,t} - E[R_{i,t}]$, fitted on an estimation window and applied in a later event window. The market-adjusted model sets $E[R]=R_m$ (beta of 1, nothing estimated); the market model estimates $\alpha_i+\beta_i R_m$; the mean-adjusted model uses the average return. A wrong model puts model error into the AR, which synthetic control tries to avoid.
:::
