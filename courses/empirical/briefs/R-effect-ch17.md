# Reading brief: Huntington-Klein, The Effect (2nd ed.), ch.17 Event Studies

- Reference: Nick Huntington-Klein, *The Effect: An Introduction to Research Design and Causality*, 2nd ed., chapter 17 "Event Studies" (web edition).
- File: `readings/W3 Huntington-Klein - The Effect, Ch17 Event Studies.pdf` (lecture 3; Assignment 1 reading).
- Pages: 31 PDF pages. The PDF is a web-page print, so the book has no printed page numbers. All citations below are PDF page numbers (p.N = page-NNN). Page 31 is the last page and contains a "Page built" footer.
- Notation caution: the chapter calls the stock-return prediction R-hat and the abnormal return AR. It does not use "CAR" or "estimation window/event window" wording; it says "estimation period" and "observation period".

## Page map

| PDF pages | Section |
|---|---|
| 1-3 | 17.1 How does it work? 17.1.1 An event as old as time (before/after logic, causal diagram, back door through Time) |
| 3-7 | 17.1.2 Prediction and deviation (predict the counterfactual; three approaches; short horizon) |
| 7-8 | 17.1.3 A note on terminology (statistical process control, interrupted time series, event study with control) |
| 8-9 | 17.2 How is it performed? (intro) |
| 9-17 | 17.2.1 Event studies in the stock market (steps, Google/Alphabet example, tests of AR, average/cumulative AR, test zoo) |
| 17-21 | 17.2.2 Event studies with regression (segmented regression, autocorrelation warning, Taljaard ambulance example, Table 17.1) |
| 21-26 | 17.3 How the pros do it; 17.3.1 Multiple affected groups (average / one by one / regression; period fixed effects; pre-event check) |
| 26-30 | 17.3.2 Forecasting with time series methods (AR, MA, ARMA, ARIMA) |
| 30-31 | 17.3.3 The joint-test problem and placebo testing |

## Content by section

### What an event study is (pp.1-3)
- At a certain time an event occurs and a treatment is put in place; "Whatever changed from before the event to after is the effect of that treatment" (p.1). It is within variation (like fixed effects, ch.16), but only for treatments that switch off to on, usually with time series of one "individual" tracked over many periods (p.2).
- "After" means "in the time after the event occurred": the treatment may still be in effect (p.2).
- Causal diagram (Fig 17.1, p.2): Treatment -> Outcome; Treatment <- AfterEvent <- Time -> Outcome. Time is the back door: it "collects all the stuff that changes over time". You cannot control for Time directly because that would also control for AfterEvent (the two are basically the same variable), but because Time affects Outcome only partly through AfterEvent you can close the back door by controlling for some elements of Time while leaving variation in AfterEvent (pp.2-3).
- A good vs bad event study depends on (1) whether the diagram applies (is the treatment the only thing that changed at the event?), and (2) how the back door through Time is closed (p.3). Bad examples: superstitions (green sweatpants), TV show canceled after a new character was introduced while ratings were already declining (failed step 2); the sweatpants fan has more of an estimation (sampling variation) problem (p.3).

### Prediction and deviation (pp.3-7)
- The tricky part is the back door: "things are always changing over time" (p.4). Solution: predict the counterfactual. If what was going on before would have continued without treatment, use before-event data to predict, then "the extent of the deviation is the effect of treatment" (p.4).
- Fig 17.2 (pp.4-5): (a) flat series with a jump up that fades out over time; counterfactual (gray line) = flat continuation; effect immediate then fades. (b) upward pre-trend; counterfactual continues the trend; actual drops and stays below; negative persistent effect.
- Three approaches to build the gray line (pp.5-7):
  1. Ignore it: compare after to before. Justified if the pre-event series is very flat with no trend and nothing else changed, or if you look at an extremely tiny time span (common in finance with minute- or second-level data) (pp.5-6).
  2. Predict after-event data from before-event data (extrapolate trend) (p.6).
  3. Predict using before-event relationships with other variables, then use how those variables move after the event. Stock example: before the event stock X rises 0.5% when the market index rises 1%; market rises 5% after the event, so expect +2.5% regardless of treatment; subtract 2.5% before looking for the effect (pp.6-7).
- Short horizon: event studies are meant for a short post-event window; farther out predictions get worse and the back door creeps in. Long horizon is possible only if nothing else is going on or you have a good model for long-term change; cites Kothari and Warner 2007 (p.7).
- Terminology (pp.7-8): "statistical process control" (health; only if no pre-event trends, i.e. Approach 1); "interrupted time series" (any method that accounts for a pre-trend, in practice time-series econometrics or one regression line before and one after); variants with a control group lead to difference-in-differences (ch.18) and synthetic control (ch.22); some economists use "event study" only for multiple treated groups treated at different times (p.8). This chapter covers only before-and-after event studies.

### Event studies in the stock market (pp.9-11)
- Why finance: in an efficient, highly traded market a price already reflects all public knowledge, so a sharp change happens only if surprising new information (an event) is revealed. Effects show up immediately, so a short window supports "nothing else changes at the same time" and pins down the event date. Merger example: the price reacts at announcement, not at the actual merger months later (p.9).
- Process (pp.9-11):
  1. Pick an "estimation period" a fair bit before the event and an "observation period" from just before the event to the period of interest after it.
  2. Use estimation-period data to estimate a model predicting the stock return R in each period. Three popular models (p.10):
     - Means-adjusted returns: $\hat R = \bar R$ (average return in the estimation period).
     - Market-adjusted returns: $\hat R = R_m$ (market return in each period).
     - Risk-adjusted returns (market model): fit in the estimation period $R = \alpha + \beta R_m$ and, in the observation period, use that model and the actual $R_m$ to predict $R$ (pp.10-11).
  3. In the observation period, abnormal return: $AR = R - \hat R$ (p.11).
  4. Look at AR in the observation period. Nonzero AR before the event implies anticipation; nonzero AR after gives the effect of the event on the return. Effects generally spike and then fade out quickly (efficient-market reason) (p.11).
- Note: the chapter's "risk-adjusted" model is the regression on market return only ("other market portfolios, like the market return", p.10); it does not present the Fama-French or multi-factor models in detail.
- Returns, not prices: return is price divided by previous day's price, minus 1. Because we want to see how new information changes the price, and returns are easier to compare across stocks with very different prices (p.12).

### Google/Alphabet example (pp.11-16)
- Event: 10 Aug 2015 Google announced a new parent company, Alphabet. Data: GOOG price May-end Aug 2015, plus S&P 500 as the market index (p.11).
- Estimation period: May through July; observation period: 6 Aug through 24 Aug (p.13; code uses event minus 4 days to event plus 14 days, p.14). Model fit: `lm(Google_Return ~ SP500_Return)` on estimation data; AR_mean, AR_market, AR_risk computed in the observation data (p.14).
- Fig 17.3 (p.12): Google and S&P returns move up and down together; returns are flat much of the time with occasional spikes (big one mid-July). This is why two of three methods reference the market: do not confuse a market move with a stock move.
- Result (Fig 17.4, pp.14-15): big spike just after 10 Aug under all three methods, only a one-day spike; returns then fall back to zero even though the price level is higher. Little action before the event: the move was not highly anticipated.
- Quirk (p.15): around 20 Aug the Mean line dives while Market and Risk lines stay near zero; Google dipped but so did the whole market. Good reason to use a method incorporating market movements. It also argues for a narrow window: a week and a half later "plenty of time for something else to change" (pp.15-16).

### Testing significance and aggregating (p.16-17)
- Test for a single day's AR: compute AR over the whole time window (not just the observation window), take its standard deviation as the standard error; $t = AR_{\text{day}} / SE$; compare with critical value 1.96 (or -1.96) for a 95% test (p.16).
- Average AR over the post-event observation period = average of ARs; cumulative AR = sum of ARs (p.16). (The chapter does not use the label "CAR"; it says "cumulative".)
- Aggregates need many stocks. "Cross-sectional test": per-firm average (or cumulative) AR, divide by the standard deviation of those across firms, multiply by the square root of the number of firms (p.16). Leaves out time-series correlation, increased volatility, correlation between firms (p.17).
- Alternatives named (p.17): Patell test (variability early vs late in window); Adjusted Patell (adds correlation between firms); Standardized Cross-Sectional Test (adds serial correlation and event-induced volatility); Adjusted Standardized Cross-Sectional (adds firm correlation); non-parametric rank tests. Software: R `estudy2`, Stata `eventstudy2`; Python "on your own".

### Regression-based event studies (pp.17-21)
- Finance method is built for spike-and-fade effects. For long-lasting changes, regress on pre-period and post-period separately, via an interaction (segmented regression) (p.17):
  $$Outcome = \beta_0 + \beta_1 t + \beta_2 After + \beta_3\, t \times After + \varepsilon \quad (17.1)$$
  with t the time period and After = 1 in any time after the event. Linear trend forced; polynomial terms can be added (pp.17-18).
- Upside: more precise trend estimate than day by day. Downside: cannot see exact shape (a one-day bump is hard to see); wrong trend shape gives bad results (p.18).
- Autocorrelation warning (p.18): if each period's value depends on the previous, you are "extremely likely" to find a significant effect even if there is none. With meaningful autocorrelation a randomly chosen fake event day gives a significant effect about half the time, rather than 5%. Fix: heteroskedasticity- and autocorrelation-robust (HAC) standard errors (ch.13); better, model autocorrelation directly (time-series section).
- Taljaard et al. (2014) example (pp.19-21): English mid-2010 policy of quality-improvement teams for ambulance care; outcome AMI (acute myocardial infarction) performance; weekly data, event at week 27 (several hospitals' data, p.22). Regression (p.19):
  $$AMI = \beta_0 + \beta_1 (Week - 27) + \beta_2 After + \beta_3 (Week - 27)\times After + \varepsilon \quad (17.2)$$
  Centering week at 27 makes $\beta_2$ the jump. Line before: $\beta_0 + \beta_1(Week-27)$; line after: $(\beta_0+\beta_2) + (\beta_1+\beta_3)(Week-27)$ (p.19). At Week = 27, left prediction $\beta_0$, right $\beta_0+\beta_2$, difference $(\beta_2+\beta_0)-\beta_0=\beta_2$: the jump = event study estimate (p.20). Slope change: $(\beta_1+\beta_3)-\beta_1=\beta_3$, the coefficient on the interaction (p.21).
- Result: no visible jump; a slope change visible in the graph but not significant (Table 17.1, p.21). Logit regression with odds ratios, so "no effect" is 1, not 0 (p.20-21). Regression can detect slope change where the finance approach would struggle (p.21).

### Multiple affected groups (pp.21-26)
- Events affecting many groups (example: MiFID, a regulation for EU stock markets, p.21-22). Three ways (p.22): (1) average all groups' series into one series and run a single-series event study (loses information, less precise); (2) run one event study per group, then look at the distribution of effects or aggregate (immediate, average or cumulative effect); (3) aggregate with regression (stack them).
- Stacked segmented regression (p.23):
  $$Outcome = \beta_i + \beta_1 t + \beta_2 After + \beta_3\, t\times After + \varepsilon \quad (17.3)$$
  $\beta_i$ is a group fixed effect (replaces $\beta_0$); lines $\beta_i+\beta_1 t$ before and $(\beta_i+\beta_2)+(\beta_1+\beta_3)t$ after. Similar to averaging first, but better standard errors since it sees the variation in each period (p.23).
- Period-fixed-effects event study (p.23):
  $$Outcome = \beta_0 + \beta_t + \varepsilon \quad (17.4)$$
  A regression on time-period dummies only, with the last period before the event can have an effect as the reference category. Each $\beta_t$ is the mean outcome in period t relative to the reference period; with standard errors for each period. Example (p.24): if first post-event period is period 4 and $\hat\beta_4=.3$, the event raised the outcome from period 3 to 4 by .3 (the one-period effect); if $\hat\beta_5=.2$, the outcome rose from period 3 to period 5 by .2. Average or cumulative effects: average or add the coefficients.
- Simulated example (p.24-25): 10 groups, 10 periods, noise `rnorm` plus effect of 1 in t=6 only; reference t=5; clustered by id. Fig 17.6: coefficient at period 6 clearly nonzero; significant effects also in periods 2 and 4 where there is none ("small samples").
- Key caveats (pp.25-26): this approach has no trend; counterfactual for every period is set entirely by the reference period, so it only works if there is no time trend to worry about. It assumes pre-event effects are zero, so pre-event coefficients are a built-in design check: nonzero pre-event effects imply a problem (sampling variation or time back doors). If they follow an obvious trend, build the trend in; otherwise the design may not work.
- Counterfactual limits (p.26): when many groups are treated, methods using other groups (market-based prediction) no longer work as counterfactuals. Methods not using other groups still work: regression methods and the means-adjusted model. Untreated control groups lead to ch.18 and ch.22.

### Time series forecasting (pp.26-30)
- Prediction is based on the idea that without the event whatever was happening would have continued; properly done this is time series forecasting (p.26). Time series observations are related across time (p.27). Author gives one peek: ARMA.
- AR (autoregression): value today influences tomorrow; savings account example. AR(1) (p.27): $$Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon \quad (17.5)$$
- MA (moving average): transitory effects last a while then fade (lending a friend ten bucks). MA(1) (p.28): $$Y_t = \beta_0 + (\varepsilon_t + \theta \varepsilon_{t-1}) \quad (17.6)$$ The epsilons are unobserved, so it cannot be estimated by regular regression.
- ARMA(2,1) (p.28): $$Y_t = \beta_0 + \beta_1 Y_{t-1} + \beta_2 Y_{t-2} + (\varepsilon_t + \theta\varepsilon_{t-1}) \quad (17.7)$$
- Extensions (p.29): I (integration, differencing: ARIMA), X (exogenous predictors: ARIMAX), S (seasonality: SARIMAX). Fig 17.7: white noise vs MA(1), AR(1), ARMA(1,1) built from the same noise; progressively smoother/more related. Questions to ask: seasonal? need to integrate? how many AR and MA terms? (p.29). Software pointers (p.30). The chapter gives no code and says to consult a time series text.

### Joint-test problem and placebo test (pp.30-31)
- Event studies depend entirely on an accurate counterfactual prediction. If you expect returns to stay the same but they would have risen by 0.1%, estimates are off by 0.1%, "which can be a lot if you're talking about daily portfolio returns" (p.30).
- Results combine the true effect and the predictive model: a significance test is a joint test of the effect and the model. "Can't separate 'em!" Never goes away; best to make the model as good as possible (pp.30-31). A great pre-event fit might stop working exactly when treatment starts (p.30).
- Placebo test (Brown and Warner 1985, p.31): run the event study repeatedly on random time series (including firms with no announcement) and random "event" days. The true average effect should be 0; if the average is not 0, the counterfactual model is the culprit; try a different one.

## Key passages

1. "Whatever changed from before the event to after is the effect of that treatment." (p.1)
2. "We know the rooster isn't responsible for the crowing because it was going to rise anyway. We have to close the back door somehow for an event study to work." (p.2; the chapter's own wording)
3. "If we can make an assumption that whatever was going on before would have continued doing its thing if not for the treatment, then we can use that before-event data to predict what we'd expect to see without treatment, and then see how the actual outcome deviates from that prediction. The extent of the deviation is the effect of treatment." (p.4)
4. "The farther out you get from the event, the worse a job your pre-event-based predictions are going to do" (p.7)
5. "in any sort of efficient, highly traded stock market, a stock's price should already reflect all the public knowledge about a company." (p.9)
6. "Nonzero AR values before the event imply the event was anticipated, and nonzero AR values after the event give the effect of the event on the stock's return." (p.11)
7. "Why use returns instead of the price? Because we're interested in seeing how the new information changes the price" (p.12)
8. "That's a spot where the Google price dipped, but so did the market. Probably not the result of the Alphabet switch, since it happened to the whole market." (p.15)
9. "If your data is autocorrelated ... then you're extremely likely to find a statistically significant effect of the event, even if it truly had no effect." (p.18)
10. "This approach assumes that all the pre-event effects should be zero. If they're not, that implies some sort of problem." (p.25)
11. "You're doing a joint test of both the true effect and whether the predictive model is right. Can't separate 'em!" (p.30)
12. "if we got an effect under those conditions, we'd know our model was fishy and would have to try something else." (p.31)

## Worked numbers

- Market model illustration (p.7): stock X rises 0.5% per 1% market rise (beta = 0.5); market rises 5% in the after period; expected +2.5% from the market; subtract 2.5% before looking for the treatment effect.
- Google/Alphabet (p.16): standard deviation of AR_risk over the whole window = .021; AR_risk the day after the announcement = .054; $t = .054/.021 = 2.571$; above critical value 1.96, so conclude the announcement increased GOOG returns for that one day.
- Date facts: announcement 10 Aug 2015; estimation May-July; observation 6-24 Aug (pp.11,13).
- Period dummies (p.24): $\hat\beta_4=.3$ (period 3 to 4 up by .3); $\hat\beta_5=.2$ (period 3 to 5 up by .2); simulation: effect of 1 in t=6, 10 groups x 10 periods, reference t=5 (pp.24-25).
- Taljaard Table 17.1 (p.21; odds ratios, "no effect" = 1): Week-27: 1.02, 95% CI .97 to 1.07, p=.362; After: 1.16, CI .93 to 1.44, p=.199; (Week-27) x After: 1.02, CI .97 to 1.08, p=.346. Event at week 27.
- Joint test (p.30): counterfactual wrong by .1% means estimates off by .1%.
- Autocorrelation (p.18): fake-event regression significant "about half the time" vs 5% nominal.

## Proposed concepts

1. **event-study-logic** (mechanism). Before/after comparison, the time back door (Time -> AfterEvent and Time -> Outcome), prediction of the counterfactual from before-event data, effect = actual minus predicted, three approaches, short horizon. Pages 1-7. Prereqs: emf:counterfactual, emf:correlation-vs-causation.
2. **normal-return-models** (model). Estimation period vs observation period; means-adjusted, market-adjusted, market model (risk-adjusted); returns not prices; why market models avoid confusing market moves with firm effects; how each gives $\hat R$. Pages 9-12, 14-15. Prereqs: event-study-logic, shared:ols-regression, shared:expected-value.
3. **event-study-ar-significance** (calculation). AR = R - R-hat; reading AR before (anticipation) vs after the event; standard error from std dev of AR over the whole window; t-stat vs 1.96; average and cumulative AR; cross-sectional test across firms. Pages 11, 14-17. Prereqs: shared:abnormal-returns, normal-return-models.
4. **event-study-regression** (method). Segmented regression (17.1, 17.2): jump = $\beta_2$, slope change = $\beta_3$; autocorrelation and HAC standard errors; Taljaard example; stacked version with group fixed effect (17.3). Pages 17-23. Prereqs: shared:ols-regression, event-study-logic.
5. **event-time-dummies** (method). Period fixed effects with reference period (17.4), reading coefficients as effect relative to the last pre-event period, pre-event coefficients as a design check (anticipation / pre-trends), average/cumulative effects by summing; no-trend assumption. Pages 23-26. Prereqs: event-study-regression.
6. **event-study-pitfalls** (definition). Short horizon, confounding events (market dip on 20 Aug), anticipation, ignoring-the-trend, multiple treated groups limit use of market-based counterfactuals, joint-test problem, placebo test (random firm/random date). Pages 7, 15-16, 25-26, 30-31. Prereqs: event-study-logic, normal-return-models.

(ARMA, pp.26-30: not proposed; mention only as the careful forecasting alternative.)

## Lesson plan

### event-study-logic
- Pretest: "A show's ratings fall after a new character joins. Is the character to blame?" (TV example, p.3).
- Intuition: effect = actual minus prediction of what would have happened. Fictional numbers: a firm's outcome was flat at 10 for weeks, after the event it is 14; prediction 10, effect 4. If the pre-event series rose 1 per period, prediction at the 4th post period is 14, effect 0. Show Approach 1/2/3.
- Exam-style question: given a flat vs trending pre-series, say which approach is justified and what the counterfactual is; state the one assumption (pre-pattern would have continued, nothing else changed).
- Common mistakes: comparing after vs before ignoring a trend; thinking "after" means treatment ended; treating long horizons as fine.
- Checks: name the back door in the diagram; why Time cannot just be controlled for; when is "ignore it" OK.

### normal-return-models
- Pretest: "Stock rises 3% on announcement day. The market rose 3%. Is that news?"
- Intuition (fictional): estimation-period mean return 0.1%/day; market-adjusted prediction on a day with market +1% is 1%; market model with alpha=0, beta=0.5 and market +2% predicts 1%. Stock +4% that day: AR_mean = 3.9%, AR_market = 3%, AR_risk = 3%. Show same event, different AR.
- Exam question: compute AR under the three models from a small table; say which one is unaffected by a market-wide drop (market-adjusted and market model; mean is not, p.15).
- Mistakes: estimating the model on the observation period; using prices not returns; thinking beta is estimated in the observation window (p.10 says estimation period).
- Checks: define estimation vs observation period; which model gives the largest error on a market crash day.

### event-study-ar-significance
- Pretest: "AR = 5% on one day: is it big?" depends on noise.
- Intuition (fictional): SD of AR over the window = 2%; AR on the event day = 6%; t = 3 > 1.96 so significant; AR = 3% gives t = 1.5, not significant. Cumulative AR: sum daily ARs (1%, 3%, -1% gives CAR 3%).
- Exam question: given SD, AR path, test the day and compute average and cumulative AR over days; interpret pre-event nonzero AR as anticipation.
- Mistakes: SD computed from the observation window only (chapter: whole window); dividing by wrong thing; reading CAR as an annualized return; confusing average with cumulative.
- Checks: what does a nonzero AR before the event mean; why many firms are needed for aggregate tests (p.16).

### event-study-regression
- Pretest: "The event might change the slope but not the level. What does a simple average comparison miss?"
- Intuition (fictional): trend 2 per period before; after, level jumps by 5 and slope becomes 3: $\beta_1=2$, $\beta_2=5$, $\beta_3=1$. With centered time, jump at event = $\beta_2$.
- Exam question: given coefficients, give the line before and after, the jump and the slope change; explain why HAC SEs are used (autocorrelation, p.18).
- Mistakes: reading $\beta_2$ as the jump when time is not centered at the event; ignoring autocorrelation; assuming linear trend is right.
- Checks: what is Taljaard's result (no significant jump or slope change); why odds ratio null = 1.

### event-time-dummies
- Pretest: "Why leave one period out?"
- Intuition (fictional): coefficients relative to period 5: t=3: 0.0, t=4: 0.1, t=5: 0 (ref), t=6: 1.0, t=7: 0.2. Effect at t=6 is 1.0; cumulative to t=7 is 1.2; pre-event 0.1 is a mild warning.
- Exam question: read a coefficient plot, state effects, identify pre-trend problem.
- Mistakes: believing it handles trends (p.25); treating a significant pre-period as harmless; reference period must be the last unaffected one.
- Checks: what do pre-event coefficients test; when is this design inappropriate.

### event-study-pitfalls
- Pretest: "Two weeks after an announcement stock is down 5% abnormal; is the announcement to blame?"
- Intuition: Alphabet one-day spike, Mean-adjusted AR on 20 Aug dives because the market dipped (p.15); long window lets other news in. Joint test: wrong model = false effect; placebo test: random firm/day events average to zero.
- Exam question: list three threats and a fix for each (short window; market-based model; placebo/pre-event check); explain the joint-test problem in two sentences.
- Mistakes: thinking a good pre-fit proves the counterfactual; using market-based counterfactuals when the event hits all firms (p.26).
- Checks: why does an event affecting all stocks break the market model; what does a nonzero average placebo effect imply.

## Unclear

- p.20 text says "the coefficient on After ($\beta_1$) is not significantly different from 1". In the equation (17.2) the coefficient on After is $\beta_2$, and $\beta_1$ is the Week-27 slope. Treat as a typo in the chapter; Table 17.1 shows both are insignificant.
- p.19 states the data are in weeks with the event at 27; the text "subtracting 27 'centers' Week at the event period" is garbled in extraction (text consistent with the page 19 image logic, but pages 19, 21 were not viewed as images; 20 and 23 were).
- Chapter says "estimation period/observation period" and "abnormal return AR" but never names "CAR" or the "event window"; map to course vocabulary (shared:abnormal-returns) with care. It does not discuss multi-factor models (Fama-French) or buy-and-hold returns; the model called "risk-adjusted" is just the market model (p.10).
- The formula $AR$ test uses std dev over "the whole time window" (p.16); no degrees of freedom or formula for the standard error beyond that.
- p.8 uses "event study" in a narrower sense for some economists (multiple treated groups at different times); the course's finance usage matches the pp.9-17 definition.
