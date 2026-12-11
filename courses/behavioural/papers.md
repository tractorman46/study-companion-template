## Lecture 1: Introduction: limits to arbitrage and behavioral finance

### Lamont & Thaler (2003): Can the market add and subtract? Mispricing in tech stock carve-outs
[Lesson](/lessons/behavioural/lamont-thaler-2003) · Required reading · Mock exam: —

**Question.** Does the law of one price hold for identical assets? The authors test it on equity carve-outs, where a parent sells a small stake of a subsidiary in an IPO and has announced a spin-off of the rest to its own shareholders.

**Data and method.** Six tech carve-outs from 1998-2000, the famous one being 3Com/Palm: on 2 March 2000 3Com sold 5% of Palm, and 3Com holders were to receive 1.525 Palm shares per 3Com share. The stub is the implied value of the parent's other assets, $(P^P - xP^S)/P^P$, which should lie between 0 and 1.

**Main findings.**
- All six cases had negative stubs, in five for at least two months.
- On day one Palm closed at USD 95.06 while 3Com fell to USD 81.81, when it should have been at least about USD 145.
- For 3Com/Palm the minimum stub was USD -63.16 per 3Com share (-0.77 of the parent price); investors worth USD 2.5 billion chose Palm over the cheaper route through 3Com.
- Buying the parent and shorting the subsidiary returned 30-33% more than the subsidiary, with a Sharpe ratio of about 0.70 per month against 0.12 for the market.
- Short interest in the first month was 3.7% for parents but 19.1% for subsidiaries, peaking at an average of 79.5% (147.6% for Palm); Palm borrowing cost 35% a year in July 2000.
- Stubs turned positive only when the IRS approved the spin-off and the distribution date came near.

**Mechanism.** Almost no fundamental risk or noise trader risk is left, since cash flows are identical and the distribution date fixes convergence. What blocks the trade is short-sales constraints: trading costs plus investors willing to hold overpriced shares. Puts cost about twice as much as calls, and the synthetic short was worth 14% to 29% less than the real share, a sign that shorting was expensive.

**Critique and limits.**
- Six cases with an unusual setup (a spin-off with a fixed date) are a tiny part of the market; the paper replies that if mispricing occurs where arbitrage is this easy, it is more likely elsewhere.
- Liquidity is not the explanation (bid-ask spreads 0.43 for parents, 0.47 for subsidiaries), and institutions are not the story (turnover 37.80 against 6.56; institutional ownership 45.20% against 60.12%), so the owners are mostly individuals who trade often.
- The negative stubs are mispricing, not an exploitable arbitrage: the paper says so explicitly.

**Links.** The model case of limits to arbitrage in Lecture 1. In Lecture 4, Griffin et al. (2011) find that institutions were net buyers of these six overpriced carve-outs.

*Sources: slides pp.15-20, 23-26; paper pp.1, 4-6, 36, 38-40*

### Malmendier & Nagel (2011): Depression babies, experienced returns and risk taking
[Lesson](/lessons/behavioural/malmendier-nagel-2011) · Required reading · Mock exam: —

**Question.** Do people who lived through better macroeconomic histories show higher risk tolerance? Standard models assume stable preferences and agents who use all history; psychology says personal, recent experience weighs more. The motivating case is the Great Depression cohort.

**Data and method.** The Survey of Consumer Finances (repeated household surveys, 1960-2007) matched with US stock and bond returns back to 1871. A household's experienced return is $A_{it}(\lambda)=\sum_k w_{it}(k,\lambda)R_{t-k}$ with weights proportional to $(age-k)^{\lambda}$; $\beta$ and $\lambda$ are estimated jointly with controls for age, year and household characteristics.

**Main findings.**
- Moving from the 10th to the 90th percentile of experienced stock returns lowers the probability of being in the lowest risk-tolerance category by 10.3% (unconditional probability 41.3%).
- The same move raises the probability of owning stocks by 10.2%; experienced bond returns raise bond participation likewise.
- A 5 percentage point rise in experienced real stock returns goes with about 10 pp higher participation and, for participants, about 7 pp more liquid assets in stocks.
- Estimates of $\lambda$ exceed 1 (for example 1.834 and 1.433): recent returns weigh more, but old returns still matter.
- Higher experienced returns go with more optimistic beliefs about future stock returns.
- Aggregate experienced returns correlate 0.60 with the aggregate P/E ratio, which is not mechanical because $\lambda$ is estimated from household data.

**Mechanism.** People extrapolate from their own lifetime sample, in the spirit of representativeness, so the same market history gives a 25-year-old and a 60-year-old different expectations. Experience works at least partly through beliefs, not only preferences.

**Critique and limits.**
- Experienced returns are tied to age and year, so they are hard to separate from age, year and cohort effects; the paper uses dummies for this.
- Elicited risk tolerance mixes beliefs and preferences, as the paper notes.

**Links.** First example of experience-based beliefs. Lecture 3 returns to it: experience as a channel for overconfidence, and Malmendier & Tate (2005) on Depression-cohort CEOs relying on internal cash. Do not confuse this $\lambda$ with loss aversion in prospect theory.

*Sources: slides pp.60-71; paper pp.1, 7-9, 19, 35-38*

#### Also cited on the slides
- **Lee, Shleifer & Thaler (1991).** Closed-end funds trade at prices that differ from NAV, mainly through noise trader risk (slide p.14).
- **Shiller (1981).** Variation in cash-flow growth $g$ does not explain variation in P/E (slide p.33).
- **Tetlock (2007).** Large shifts in risk aversion are the only remaining rational story for P/E variation, but hard to tell apart from sentiment (slide p.33).
- **Kahneman & Tversky (1974).** Representativeness: people judge likelihood by how well an event matches familiar examples, e.g. sample size neglect (slide p.29).
- **Kahneman & Tversky (1979).** Prospect theory is descriptive, the best available summary of how people think about risk (slide p.37).
- **Frazzini & Lamont (2008); Goyal & Wahal (2008).** Return-chasing by mutual fund investors, as an example of the law of small numbers (slide p.30). Goyal & Wahal is a lecture 6 reading.
- **Ben-David, Graham & Harvey (2013).** Overprecision: 90% confidence intervals contain the correct answer less than 50% of the time (slide p.34).
- **Ellsberg (1961).** Most people prefer known to unknown risks (urn paradox) (slide p.51).
- **Benartzi & Thaler (1995).** Myopic loss aversion: loss aversion plus narrow framing plus frequent evaluation, so even long-term investors have a short evaluation horizon (slide p.55). Mock exam Q1.
- **Kaustia & Knupfer (2008).** Past IPO returns raise the same investor's later IPO subscriptions (slide p.61).
- **Choi, Laibson, Madrian & Metrick (2009).** Rewarding 401(k) experiences (high mean and/or low variance) raise savings rates more (slide p.61).
- **Malmendier, Tate & Yan (2011).** CEOs who grew up in the Great Depression are debt-averse and lean on internal finance (slide p.61).

## Lecture 2: Corporate finance: mergers and acquisitions

### Rhodes-Kropf, Robinson & Viswanathan (2005): Valuation waves and merger activity
[Lesson](/lessons/behavioural/rhodes-kropf-2005) · Required reading · Mock exam: Q2 (merger waves)

**Question.** Does overvaluation drive merger activity (about 15,400 deals in 1998 against about 2,800 in 1985)? And why would a value-maximising target accept overvalued shares as payment?

**Data and method.** Market-to-book is split, using yearly industry regressions of market value on accounting data (explaining 80% to 94% of within-sector variation), into firm-specific error, time-series sector error and long-run value-to-book: $m-b=(m-v)+(v-b)$, with $v$ evaluated at current and at long-run sector multiples. Three theories are tested: rational Q theory, information frictions, and agency/market timing.

**Main findings.**
- Mean firm-specific error is 0.50 for acquirers against 0.01 for targets; the acquirer-target gap in $m-b$ is only 0.14.
- Long-run value-to-book is lower for acquirers (0.16 against 0.54): acquirers are the low-growth firms.
- Stock acquirers have the highest firm-specific error (0.64) and sector error (0.26).
- Higher firm-specific error raises the probability of being in a merger (coefficients 0.153 to 0.209), of being the acquirer (0.279 to 0.379) and of paying in stock (0.116 to 0.174).
- Sector merger counts rise with sector $m-b$ (24.673, t 3.82), but not once year effects are added (12.676, t 1.82).
- Misvaluation explains about 15% of sector-level merger activity.

**Mechanism.** Overvalued acquirers use stock as cheap currency to buy relatively less overvalued targets, in hot sectors. Information frictions (targets misjudge synergies when the whole market is overvalued) and agency (target managers cash out while their stock is overvalued) predict the same pattern, so the paper supports misvaluation theories without separating them.

**Critique and limits.**
- Misvaluation explains only about 15% of sector merger activity, so neoclassical shocks matter; the year-effect result leaves room for common shocks such as deregulation.
- Low-growth firms buying high-growth targets is left unexplained (managers backing market beliefs, buying talent, entrenchment are offered).
- Fitting the data does not prove irrationality, since information frictions are rational.

**Links.** The rational-managers, irrational-investors approach of Lecture 2 (slides pp.5, 65); compare Baker, Pan & Wurgler (2012) as another driver of waves.

*Sources: slides pp.17-34, 36-38, 65; paper pp.2-5, 8, 35-36, 44-45*

### Baker, Pan & Wurgler (2012): The 52-week high as an anchor in M&A offer prices
[Lesson](/lessons/behavioural/baker-pan-wurgler-2012) · Required reading · Mock exam: —

**Question.** Does the target's 52-week high, an irrelevant but salient reference price, anchor offer prices? This challenges the efficient-market view that historical prices should be irrelevant.

**Data and method.** Public offers for listed targets (from Thomson), with the 52-week high measured over the year ending 30 days before announcement. Tests cover the offer premium, deal success (a probit with a quartic polynomial in the offer price) and bidder announcement returns.

**Main findings.**
- Offers pile up exactly at the 52-week high: frequency about 65 just below zero, about 90-100 just above.
- A 10% higher 52-week high goes with a 3.3% higher premium (piecewise slope 0.329, t 7.19); the slope falls to 0.100 and 0.071 when the high is far above the price.
- Success probability is 69.9% below the high and 78.3% above; it jumps 4.4 to 6.4 percentage points when the offer passes the high.
- Bidder announcement return is 2.45% lower per 10% increase in the premium explained by the high.
- The anchor-driven transfer is USD 116 billion across 4,853 deals (USD 24.0 million per deal, 9.6% of premiums), or USD 140.9 million per deal using bidder returns.
- A market peak is linked to waves: a 10% higher market high goes with about five basis points lower merger probability.

**Mechanism.** Targets use the peak as a mental shortcut, to negotiate and to avoid lawsuits for accepting too little; bidders use it as a valuation input and to justify the price. Because the peak is common to all parties, everyone can coordinate on it.

**Critique and limits.**
- The high might proxy for synergies, but the market index's 52-week high also raises offers, and a market peak cannot be recovered by changing management.
- Overpayment cannot be shown without knowing fundamental value; offers are public first bids, after a possibly private auction.
- Both transfer estimates carry considerable error, and the time-series wave tests are less refined.

**Links.** Anchoring from Lecture 1 applied to M&A; a different driver of merger waves than Rhodes-Kropf et al. (2005). Slide p.65: use the 52-week high to set the offer.

*Sources: slides pp.40-49, 65; paper pp.1-4, 6, 9, 14, 16-17, 19-20, 22*

### Giglio & Shue (2014): No news is news, underreaction to the passage of time in mergers
[Lesson](/lessons/behavioural/giglio-shue-2014) · Required reading · Mock exam: —

**Question.** Does the market learn from the absence of news? The passage of time after a merger announcement may itself carry information.

**Data and method.** Over 5,000 mergers, which have a clear start (announcement) and a stochastic end (completion or withdrawal). The weekly completion hazard is the probability that the deal completes in week $t$, given it has neither completed nor been withdrawn. Fama-French alphas are compared across event-time strategies.

**Main findings.**
- The completion hazard is hump-shaped: rising from about zero, peaking around week 25 and falling toward zero at one year; the withdrawal hazard is roughly flat.
- Average returns follow the hazard: just above 20 bp per week early on, above 40 bp per week in weeks 20 to 30.
- Alphas per month: high hazard (weeks 12-38) 105 bp, low hazard about 33 bp on average, buy-and-hold 71 bp; the difference is about 72 bp per month (about 8.6% a year).
- Fama-French betas do not differ between the high- and low-hazard strategies.
- Estimated beliefs vary about 40% less than the true hazard.

**Mechanism.** Investors underreact to the passage of time, acting as if the completion hazard were flatter than it is; time is less salient than explicit news. Expected return is above the risk-free rate by $(P_C/\hat P-1)(h-\hat h)$ plus a withdrawal term, so returns are high when the true hazard exceeds the believed one.

**Critique and limits.**
- Alphas are larger for small targets, low-volume stocks and wide spreads; after transaction costs they move toward zero, though the high-low difference stays significant.
- The slides label the alphas weekly but the paper reports them per month; use per month.
- It is an asset-pricing paper filed under the M&A session.

**Links.** Underreaction plus the limits to arbitrage of Lecture 1: mispricing persists because trading on it is costly. Slide p.65: you can profit by trading on variation in completion hazard rates.

*Sources: slides pp.51-55, 57-63, 65; paper pp.1-6, 27-28, 37*

#### Also cited on the slides
- **Roll (1986).** Hubris hypothesis: irrational, unduly optimistic managers make acquisitions; the takeover premium is a random error, a wealth transfer from the winning bidder's shareholders to the target's, and combined value falls slightly (slides pp.11, 13).
- **Malmendier & Tate (2008).** Optimistic CEOs complete more mergers, especially diversifying ones; the effect is biggest in the least equity-dependent firms, and investors are more sceptical of their offers (slide p.15).
- **Schneider & Spalt (2015).** Acquirer announcement returns drop to about -1% at day 0, then drift to about -2% (low-target-risk deals) or about -5% (high-target-risk deals) by day +30 (slide p.10).
- **Rhodes-Kropf & Viswanathan (2004).** Information-frictions story: rational managers with asymmetric information; high market-wide overvaluation makes acquirer managers err more in estimating synergies, so waves occur in high-valuation periods (slide p.22).
- **Shleifer & Vishny (2003).** Market-timing model with rational managers and irrational investors: overvalued acquirers create value by buying less overvalued targets with overpriced stock, and target managers sell while their stock is still overvalued (slide p.23).

## Lecture 3: Corporate finance: CEO overconfidence

### Ben-David, Graham & Harvey (2013): Managerial miscalibration
[Lesson](/lessons/behavioural/ben-david-graham-harvey-2013) · Required reading · Mock exam: Q3 (CFO overconfidence)

**Question.** Are CFOs miscalibrated, meaning are their forecast distributions for market returns too narrow? If so, does this affect corporate planning, investment and leverage?

**Data and method.** 13,300 quarterly predictions of S&P 500 returns, a panel for 2001-2011. Each CFO gives a point estimate and an 80% interval. Imputed volatility is the interval width divided by 2.65. Miscalibration is minus imputed volatility, standardized within each survey date.

**Main findings.**
- Only about 36% of realized returns fall inside the 80% intervals (36.3% on p4). Average width is 14.5%, against a historical 10th-90th percentile spread of 42.2%.
- It is worse when uncertainty is high: with above-median VIX the intervals contain the outcome 23.0% of the time; in the calmest quarters still only 59%.
- Less severe at long horizons, where intervals widen when opinions disperse.
- Market miscalibration goes with miscalibration about own projects: a one-sd shift in short-term miscalibration goes with 41.8% of an sd of own-firm IRR miscalibration (slide 25; 41.7% in the paper).
- Long-term miscalibration goes with higher investment intensity (0.600**); short-term with higher leverage (1.324***). Investment rises after a miscalibrated CFO takes office (0.724*).

**Mechanism.** A CFO who underestimates variance sees projects and debt as less risky than they are. Understated short-run distress risk makes debt look safer, so leverage rises.

**Critique and limits.**
- Selection: firms with high investment and leverage may choose overprecise CFOs. The new-CFO test is inconsistent with this (policy would not change after the hire), but the paper says it cannot conclude the relation is causal (the slide is bolder).
- The measure is relative and assumes normal beliefs; the new-CFO coefficient is only marginally significant.
- Survey respondents may be self-selected.

**Links.** Dark-side evidence like Malmendier & Tate (2005), but it measures miscalibration (variance), not optimism (mean). Hirshleifer, Low & Teoh (2012) give the bright side (Lecture 3).

*Sources: slides pp.17-28 (esp. 19-20, 23, 25-27); paper pp.1, 3-5, 7-9, 26, 30*

### Malmendier & Tate (2005): CEO overconfidence and investment-cash flow sensitivity
[Lesson](/lessons/behavioural/malmendier-tate-2005) · Required reading · Mock exam: —

**Question.** Why does investment respond to internal cash flow? Besides agency and asymmetric information, can CEO overconfidence explain it?

**Data and method.** 477 large US firms, 1980-1994. CEOs are classified as overconfident from their option and stock behaviour (Holder 67, Longholder, Net buyer). Investment (capex over assets) is regressed on cash flow, Q and controls, with the key coefficient on cash flow times overconfidence ($\beta_8 > 0$).

**Main findings.**
- Overconfident CEOs' investment is more sensitive to cash flow. Holder 67 times cash flow is 0.1648 (t 3.39), and 0.2339 (t 4.70) with firm fixed effects and controls (slide 40).
- The effect is concentrated in equity-dependent firms: for the most constrained Kaplan-Zingales quintile Longholder times cash flow is 0.4990 (t 3.52), while quintiles 2-5 are insignificant.
- It appears among the youngest, smallest, lowest-dividend and low-credit-rating firms.
- CEOs with finance education show lower sensitivity.

**Mechanism.** An overconfident CEO overestimates project returns and thinks the market undervalues her stock, so outside equity looks too expensive. She overinvests when internal funds and safe debt suffice and cuts back when she would need new equity. Rational investment does not depend on cash flow.

**Critique and limits.**
- Endogeneity: boards may select or reward overconfident CEOs; the authors flag this, and Longholder survives their other controls.
- Measure validity: option holding may reflect inside information, signalling, risk tolerance, taxes or procrastination; these mostly fail (risk tolerance predicts lower sensitivity).
- Sample: large US firms, 1980-1994; the sign of the distortion is unclear, and agency or asymmetric information also predict a positive link.

**Links.** Same Longholder measure as Malmendier & Tate (2008) on mergers (slides pp.44-45). Complements Ben-David et al. (2013), who use a survey measure (Lecture 3). Policy point: incentives or disclosure may not suffice; an active board or limits on internal funds are needed.

*Sources: slides pp.32-33, 40-43; paper pp.1-6, 19, 35*

### Hirshleifer, Low & Teoh (2012): Are overconfident CEOs better innovators?
[Lesson](/lessons/behavioural/hirshleifer-low-teoh-2012) · Required reading · Mock exam: —

**Question.** Why do firms employ overconfident managers? Could overconfidence help shareholders by raising investment in risky, innovative projects?

**Data and method.** Sample 1993-2003. Confident CEO (Options) is 1 if the CEO postpones exercising vested options at least 67% in the money; Confident CEO (Press) is 1 if confident articles outnumber cautious ones. Innovation input is R&D over assets; output is patents and citations (adjusted for truncation and technology class). Firm value (Tobin's Q) uses industry P/E as an instrument for growth opportunities.

**Main findings.**
- Raw means: R&D/assets is 4.59% against 2.86% (60.5% higher); patents 31.98 against 23.43 (36.5% higher).
- With controls, confident CEOs raise R&D/assets by 0.392 and 0.770 points (options) and about 1.0 (press).
- More citations per patent, but only in innovative industries: options 0.130 against -0.050 in non-innovative; press 0.190 against 0.079.
- Options times industry P/E is 0.067 (t 2.68) on Q, and 0.054 (insignificant) in non-innovative industries.

**Mechanism.** Overconfident managers overestimate cash flows and underestimate risk, so they accept risky, vision-driven projects that a risk-averse manager would shelve. Overconfidence offsets managerial risk aversion. No sign is predicted for performance.

**Critique and limits.**
- Measures disagree: options classify 61.08% as overconfident, press only 8.12%.
- Press coverage may reflect attention; the paper controls for total mentions.
- Results hold only in innovative industries, and the press-times-P/E interaction is insignificant.
- Industry P/E may carry other information.

**Links.** Bright side against the dark side of Malmendier & Tate (2005, 2008) and Ben-David et al. (2013); Lecture 3 concludes with both effects.

*Sources: slides pp.49-58, 67; paper pp.1-3, 7-8, 38*

#### Also cited on the slides
- **Cooper, Woo & Dunkelberg (1988).** Entrepreneurs massively overestimate the low odds of startup success (slide p3).
- **Russo & Schoemaker (1992).** Shell geologists' assessed 50% chance of oil or gas was actually 30%; they lacked metaknowledge (slide p6).
- **Graham (1999).** CFOs say their stock is undervalued about 69%, correctly valued 28%, overvalued 3% (slide p30).
- **Hall & Murphy (2002).** A rational risk-averse executive should exercise vested options early to diversify (slide p36).
- **Malmendier & Tate (2008).** Overconfident CEOs are 65% more likely to make an acquisition, more of them diversifying and value-destroying, with a more negative market reaction (slide p45).
- **Charness & Sutter (2012).** Group deliberation debiases; teams outperform sole decision-makers in complex settings (slide p47).
- **French (2008).** Annual stock turnover rose from about 10-20% in the 1940s-1970s to about 215% by 2006, hard to explain without overconfidence (slide p60).
- **Barber & Odean (2000).** At a large discount broker, the most active traders earn the lowest net returns (about 11.4% against 18.5% for the least active; gross about 18.5% for all) (slide p61).
- **Grinblatt & Keloharju (2009).** Finnish records: overconfidence (self-rated minus test-justified confidence) is linked to trading intensity (slide p62).
- **Barber & Odean (2002).** Men are more overconfident than women and trade more, to their detriment (slide p62).
- **Malmendier & Nagel (2012 on the slide; the lecture 1 reading is the 2011 QJE paper).** Household stock-market investment is explained by personally experienced returns (slide p65).
- **Malmendier, Tate & Yan (2011).** CEOs who have not lived through economic crises use debt less conservatively (slide p65).

## Lecture 4: Investments: financial bubbles

### Hussam, Porter & Smith (2008): Thar she blows: can bubbles be rekindled with experienced subjects?
[Lesson](/lessons/behavioural/hussam-porter-smith-2008) · Required reading · Mock exam: Q4 (financial bubbles) as evidence

**Question.** Experience in the same market removes lab bubbles. Is this robust when the environment changes, as it does in real markets with new technology, uncertainty and liquidity?

**Data and method.** Double-auction asset markets. Baseline: dividends over 0, 8, 28, 60 cents, expected value 24, fundamental value 360 falling by 24 per period; two baseline rounds. Rekindle round: regrouped subjects, dividends (0, 1, 8, 28, 98) with expected value 27 and variance 1966 (from 715), double the cash, half the shares. 28 new sessions at new parameters serve as controls. Measures: amplitude, duration, turnover.

**Main findings.**
- Experience alone is not sufficient: a bubble can be rekindled among subjects who had converged to fundamental value.
- Rekindle amplitude is no different from inexperienced groups (Result 1); under new parameters experience fails to reduce amplitude even for twice-experienced subjects (Result 5).
- Experience still shortens duration (Results 2, 6) and lowers turnover (Result 7).
- Rekindle groups rise well above fundamental value in periods 2 to 6 (slide 27).

**Mechanism.** Learning is context dependent: subjects learn to price one environment. With more liquidity and a wider dividend spread, mispricing is hard to judge and resale speculation revives. Amplitude is "more a function of the environment than the shock itself".

**Critique and limits.**
- Undergraduate subjects; some exact Wilcoxon tests rest on only 3 sessions.
- The rekindle round changes regrouping, variance and liquidity together (partly handled by the new sessions).
- Real traders have longer horizons; the dot-com parallel is an analogy.

**Links.** Lab counterpart of Griffin et al. (2011) (professionals ride the dot-com bubble). Builds on the Smith, Suchanek & Williams design and the two sources of uncertainty (fundamentals and others' behaviour) in Lecture 4.

*Sources: slides pp.26-29; paper pp.1-2, 5-6, 9-14*

### Griffin, Harris, Shu & Topaloglu (2011): Who drove and burst the tech bubble?
[Lesson](/lessons/behavioural/griffin-et-al-2011) · Required reading · Mock exam: Q4 (financial bubbles) as evidence

**Question.** Who bought tech stocks in the run-up, who sold at the peak, and did institutions trade towards or against fundamentals?

**Data and method.** Nasdaq technology firms (SIC 737) with quarterly institutional holdings, proprietary daily Nasdaq trading data by investor group, and news data. Run-up: 2 January 1997 to 27 March 2000; the post-peak window starts April 2000.

**Main findings.**
- Institutions made 63.6% of active tech purchases in the run-up; individuals 36.4% (19.4% through fund flows, 17.0% directly). Excluding tech funds and hedge funds, institutions still made 56.3%.
- From mid-March 2000 institutions sold while individuals, especially discount-brokerage clients, kept buying; institutions bought until about the day before a stock peaked.
- Mechanical index or sector purchases were only 3.6%, and the pattern persists on no-news days.
- Hedge funds were most aggressive, but advisors and mutual funds invested the most capital.
- Pre-peak institutional buying in large stocks predicts lower post-peak returns.

**Mechanism.** Rational speculators ride the bubble, expecting momentum traders to buy at higher prices; it bursts when enough sell together, a coordination failure (Abreu and Brunnermeier).

**Critique and limits.**
- Group comparison: it cannot show institutional demand caused prices to rise.
- Classification of fund flows blurs individuals and institutions; "institutions" lumps heterogeneous groups.
- Little evidence for the lockup story of Ofek & Richardson; the mechanism is contested.
- Nasdaq tech only.

**Links.** Ties to limits of arbitrage (Lecture 1) and to greater-fool reasoning in the experiments of Lecture 4.

*Sources: slides pp.37, 40-50; paper pp.1-4*

### Cheng, Raina & Xiong (2014): Wall Street and the housing bubble
[Lesson](/lessons/behavioural/cheng-raina-xiong-2014) · Required reading · Mock exam: Q4 (financial bubbles) as evidence

**Question.** Did mid-level securitization employees see the housing bubble? If they did, securitizing dubious loans was bad faith; if not, the issue is naive beliefs.

**Data and method.** Treated group: employees identified from the 2006 American Securitization Forum, with home transactions from LexisNexis records. Controls: S&P 500 equity analysts not covering homebuilders, and lawyers outside real estate. Bubble period 2004-2006. The full awareness hypothesis predicts market timing, better housing returns and conservative purchases.

**Main findings.**
- Exposure rose: second-home or swap-up purchases in 2005 were 0.121, against 0.070 for analysts (adjusted difference 0.068, highly significant).
- In 2007-09 they divested more than controls, which is poor timing.
- Over 2000-2010 their return was 4.5% lower than analysts (t -2.63); against lawyers -0.027, not significant.
- Value-to-income at purchase did not differ, so no conservatism.
- Robustness: same-firm comparisons, similar financing terms, and similar purchases in non-recourse states.

**Mechanism.** Over-optimism shaped by the job environment (neglected risk, groupthink, cognitive dissonance), not bad faith. Homes carry large price risk, so purchases reveal beliefs free of job incentives.

**Critique and limits.**
- Homes are only part of the balance sheet; hedges such as shorting housing stocks are invisible.
- Even rational processing might not have revealed the bubble; second homes may be status goods.
- Income data are noisy; one boom, one country.

**Links.** Extends Griffin et al. (2011): did professionals see and trade against overpricing, here in housing (Lecture 4).

*Sources: slides pp.52-64; paper pp.1-5*

#### Also cited on the slides
- **Smith, Suchanek & Williams (1988).** Canonical experimental market: 15 periods, expected dividend USD 0.24, fundamental value USD 3.60 falling by 24 cents per period, double auction, repeated with the same traders (slide p12).
- **Caginalp, Porter & Smith (2000).** Momentum model: value investors trade on price against value, momentum investors on price changes; an initial price near fundamentals dampens the bubble (slide p23).
- **Caginalp, Porter & Smith (2001).** With inexperienced subjects, low liquidity and revealing beliefs (an observable bid-ask book) dampen bubbles (slide p19).
- **Cheung et al. (2012).** Common knowledge of rationality (training) gives fewer, smaller bubbles; bubbles reappear if subjects do not know others were trained (slides pp.21-22).
- **Kirchler et al. (2012).** Flat fundamental value (zero expected dividends) shows confusion about fundamentals matters (slide p22).
- **Lei & Vesely (2009).** Training on computing fundamental value seems sufficient to remove bubbles (slide p22).
- **Frehen, Goetzmann & Rouwenhorst (2013).** The South Sea bubble was the first global financial bubble, with considerable cross-sectional variation in the run-up (slides pp.4-5).
- **Cooper, Dimitrov & Rau (2001).** 147 small firms renaming themselves "dotcom" in 1998-99 had a 10-day CAR of 74% around the announcement (slide p32).
- **Ofek & Richardson (2003).** Many retail investors, much higher short-sale constraints in the run-up, and IPO lockup expirations that raised supply and contributed to the burst (slide p34).
- **Abreu & Brunnermeier (2003).** Arbitrageurs ride the bubble; it bursts only with coordinated selling, a coordination failure (slides pp.37, 50).

## Lecture 5: Investments: individual investors

### Chang, Solomon & Westerfield (2016): Looking for someone to blame: delegation, cognitive dissonance, and the disposition effect
[Lesson](/lessons/behavioural/chang-solomon-westerfield-2016) · Required reading · Mock exam: —

**Question.** Why do investors sell winning stocks (the disposition effect) but sell losing mutual funds (the reverse disposition effect)? Can one mechanism explain both patterns in the same investors?

**Data and method.** Brokerage data of Barber and Odean (2000): a regression of a sale dummy on a Gain dummy, for stocks, active funds and index funds. A 12-week experiment has undergraduates trade preselected real stocks and funds at daily closing prices, with a Story treatment and a Fire treatment.

**Main findings.**
- Stocks: 21.70% sale probability at a loss, 25.61% at a gain (Gain 0.0391, N 1,811,176). Funds: 32.49% at a loss, 25.93% at a gain (Gain -0.0656, N 354,125). The slide's "3.91% more likely" means percentage points.
- The opposite behaviour appears in the same investors, who hold stocks and funds at once, so stable preferences alone cannot explain it.
- Index funds show no reverse effect: Gain 0.0035, not significant. Index x Gain is +0.0697 against equity funds, so index funds behave like stocks.
- The Story treatment (purchase reason shown on the sell screen) and the Fire treatment ("Hire/Fire the fund manager") both raise the effect in stocks and the reverse effect in funds.

**Mechanism.** Cognitive dissonance (Festinger 1957): a realised loss admits a mistake, so a stock loss is kept. A fund loss can be blamed on the manager, so the fund is sold. Delegation lets investors scapegoat, which only works where the manager is a credible target.

**Critique and limits.**
- The experiment uses students, so external validity is open; dissonance is manipulated, not measured directly.
- The brokerage data are the older Barber and Odean (2000) sample of one broker's clients.
- Index funds show a small, directionally positive effect (paper p3), not exactly none.

**Links.** Extends the disposition effect from the lecture 5 direct-holdings part (prospect theory, mental accounting) and the performance-flow relation (smart vs dumb money, lecture 5). Sensoy (2009) is the other indirect-investment paper.

*Sources: slides p.44-49, paper p.1-4.*

### Sensoy (2009): Performance evaluation and self-designated benchmark indexes in the mutual fund industry
[Lesson](/lessons/behavioural/sensoy-2009) · Required reading · Mock exam: —

The paper is not uploaded; this entry comes from the slides only.

**Question.** Do mutual funds choose mismatched benchmarks, does performance against them drive flows, and are the mismatches strategic or genuine mistakes?

**Data and method.** Funds' self-designated benchmarks are compared with a "corrected" S&P or Russell size and value/growth index based on the Morningstar style box. Flows are regressed piecewise on relative performance (above and below zero) against both benchmarks, with controls for ln(TNA), age, expense ratio and year-by-style dummies (N 2,113).

**Main findings.**
- 31.2% of 1,815 funds have a mismatched benchmark, with an average R-squared gain of 0.12; among S&P 500-benchmarked funds 40.7% are mismatched.
- Beating the mismatched benchmark by 1 percentage point predicts at least 1.71 percentage points more inflows next year (3.13 in model 1).
- Below the mismatched benchmark there is no significant punishment after controls. Against the corrected benchmark flows both reward and punish.
- Mismatches look strategic: value funds mismatch more than growth funds, small-cap more than large-cap, and high-fee and large funds and some fund families more often.

**Mechanism.** Funds loading on small or value stocks earn SMB or HML on top of the benchmark return, so they beat a large-cap index on average. Unsophisticated investors (bounded rationality, frame dependence) reward this and never punish, so funds gain flows and fee income.

**Critique and limits.**
- The "corrected" benchmark is chosen by the researcher from the style box; another yardstick could change which funds are mismatched.
- Ruling out style drift rests on the pattern of who mismatches, an indirect argument; intent is not proved.
- Flow regressions show association; other flow drivers may remain.

**Links.** Flows chasing returns and dumb money (lecture 5); managers' perverse incentives (slide p.42). Compare the scapegoat logic in Chang et al. above and fund hiring on past returns in Goyal and Wahal (lecture 6).

*Sources: slides p.51-55, 57, 59-64; paper not uploaded.*

#### Also cited on the slides
- **Brown, Liang & Weisbenner (2006).** When the employer's match is in company stock, employees raise own contributions to company stock by 7-8%, mostly at the expense of money market (slide p.7).
- **Benartzi & Thaler (2001).** Naive 1/n diversification: stock vs bond fund gives 54% stocks, stock vs balanced fund 73%, balanced vs bond fund 35% (slides p.8-11).
- **Polkovnichenko (2005).** US households hold diversified funds and concentrated stock portfolios at once (median 2-3 firms; about 80% hold at most 5 stocks); 10-16% of households with liquid wealth above USD 10,000 hold no equities (slide p.13).
- **Dimmock et al. (2021).** Incentivised survey, N = 2,670: one SD more inverse-S probability weighting raises the individual-stock share of equity by 10.3 percentage points (23% relative to the 45% mean) (slide p.16-17).
- **Barber & Odean (2000).** Annual turnover over 250% for active US retail traders, and those who trade most perform worst (slides p.22-23).
- **Barber et al. (2009).** Annual turnover of 300% in Taiwan (slide p.22).
- **Gao (2002).** Annual turnover of 500% in China (slide p.22).
- **Barber & Odean (2001).** Online investors beat the market by more than 2% a year before going online and underperform by more than 3% a year after, via overconfidence (slide p.27).
- **Engelberg & Parsons (2011).** Local media coverage raises local retail trading volume by 37-75% (slide p.30).
- **Shefrin & Statman (1985).** The disposition effect: a preference for selling winners over losers (slide p.31).
- **Conlisk (1993), Dorn et al. (2007), Luo et al. (2019).** Trading as sensation seeking: utility from gambling itself; trading falls when other thrilling activities are nearby; trading for entertainment affects prices of risky assets (slide p.34).
- **French (2008).** Gradual shift from direct to indirect holdings, via 401k plans (slide p.36).
- **Sirri & Tufano (1998).** Nonlinear performance-flow relation, rising steeply across 20 performance bins (slide p.38).
- **Del Guercio & Tkac (2008).** Similar flow pattern with Morningstar star ratings (slide p.39).
- **Carhart (1997).** Low long-term persistence; most funds hold winning stocks by chance (slide p.41).
- **Frazzini & Lamont (2008).** Misplaced flows may overvalue some stocks and make funds underperform in the long run (slide p.41).

## Lecture 6: Investments: institutional investors

### Goyal & Wahal (2008): Selection and termination of investment management firms by plan sponsors
[Lesson](/lessons/behavioural/goyal-wahal-2008) · Required reading · Mock exam: —

**Question.** Why do US plan sponsors hire and fire investment management firms (past performance or other reasons), and do these decisions create value?

**Data and method.** 8,755 hiring decisions by 3,417 sponsors (1994-2003, USD 627 billion of mandates) and 869 firings by 482 sponsors (1996-2003). Cumulative excess returns over the benchmark for up to 3 years before and after the event, plus 412 hand-built "round trips" (fire one firm, hire another).

**Main findings.**
- Hiring follows large excess returns: 10.39% (SE 1.87) over the 3 years before; afterwards 0.42 (0-1 years) and 1.88 (SE 1.11, 0-3 years), statistically flat.
- The coefficient on pre-hiring return in the post-hiring regression is -0.17 ("no skill signal"); log plan size +0.61; consultants help only smaller sponsors (consultant x size -0.64).
- Managers are fired for many reasons: pre-firing returns are -4.14 for performance-related firings, -2.98 for regulatory action and +6.86 for mergers.
- Round trips: before the switch hired minus fired is 9.52 (SE 2.47); after it -0.48 (0-1 years) and -1.03 (SE 1.14, 0-3 years), not significant.
- Switching costs reach up to 2% of the mandate.

**Mechanism.** Three candidates (slide p.28): overconfidence (sponsors think they can time hiring and firing), job preservation (an agency problem) and a rational long-run payoff. The paper cannot separate them.

**Critique and limits.**
- Hiring on past returns is not necessarily irrational, since some persistence exists (GW p5).
- Firing may discipline incumbents, a benefit not measured; transition costs are only estimated.
- Firings are underreported; excess returns depend on the benchmark; the horizon is only 3 years.

**Links.** Same return chasing as fund flows (lecture 5) and overconfidence (lecture 3), now by professionals. Lakonishok, Shleifer & Vishny (1992) give the agency motive.

*Sources: slides p.19-28, paper p.3-5, 39.*

### Fang, Peress & Zheng (2014): Does media coverage of stocks affect mutual funds' trading and performance?
[Lesson](/lessons/behavioural/fang-peress-zheng-2014) · Required reading · Mock exam: Q5 (media coverage)

**Question.** Does media coverage of stocks affect professional fund managers as it affects individuals, does it affect performance, and is the effect asymmetric between buys and sells?

**Data and method.** NYSE stocks plus 500 random NASDAQ stocks, 1993-2002; coverage is the number of articles in four national dailies. Regressions of fund buys (or sells) over total net assets on coverage with fund and quarter fixed effects; a fund-level propensity to buy covered stocks, sorted into deciles and related to alpha.

**Main findings.**
- Buys rise with heavy coverage, nonmonotonically: log(articles) 0.0065 (t 2.37); covered indicator -0.0104 (t -2.65) and high-coverage indicator +0.0139 (t 3.72).
- Sells show no significant media effect (0.0011, t 0.33; -0.0001, t -0.01).
- Higher buy propensity means lower alpha: -2.619 (CAPM, t -6.85), -1.055 (three-factor), -1.739 (four-factor); top vs bottom decile 1.1% to 2.8% a year. Sell propensity is unrelated to performance.
- After a manager change, the buy-propensity quintile rank falls by 0.490 (t -2.30) against -0.014 without a change: it is a manager trait.

**Mechanism.** Coverage lowers search costs; managers with limited attention buy covered stocks on salience, not information. Funds usually cannot short, so buying searches the whole market while selling searches only holdings.

**Critique and limits.**
- Coverage may proxy for unobserved news or stock traits; sells may be insignificant for lack of power.
- Four print dailies in 1993-2002; hedge funds do sell high-coverage stocks (slide p.37).
- Propensity-alpha is a cross-sectional correlation, not a randomised test. Flow catering and signed coverage are rejected.

**Links.** Extends the attention effect for individuals (lecture 5, Engelberg and Parsons) to professionals; short-sales constraints from lecture 1.

*Sources: slides p.31-44, paper p.1-4, 16.*

### Pool, Stoffman & Yonker (2015): The people in your neighborhood: social interactions and mutual fund portfolios
[Lesson](/lessons/behavioural/pool-stoffman-yonker-2015) · Required reading · Mock exam: —

**Question.** Do neighbouring fund managers influence each other's holdings and trades, do they share value-relevant information, and is this well identified?

**Data and method.** 2,558 funds and 4,622 managers, 1996-2010, with residential address histories. Pair-level regressions of portfolio overlap on Neighbors (within 2.6 normalised miles of driving distance, scaled by household density), controlling for same city and same media market; timing tests and an instrument from indirect links (intransitive triads).

**Main findings.**
- Neighbors coefficient 0.99 (SameMFCity 0.19, SameMediaMkt 0.39); funds with a neighbouring manager pair have 157 bps more overlap, 12% higher than same-city non-neighbours.
- Neighbour pairs show 116 bps more purchase overlap; sales are weaker (short-sale restrictions).
- Overlap is absent before managers become neighbours and grows with years of proximity (about 1.0 at 3-6 years, 1.8-1.9 at 6-9 years).
- Buying what neighbours buy together and selling what they sell together earns 47 bps a month (10% level), about 5.6% a year; 58 bps excluding the crisis; larger in opaque stocks.

**Mechanism.** Word of mouth transmits information. Sharing is cheap for diversified funds with position limits, helps get information into prices, and may be repaid by a quid pro quo.

**Critique and limits.**
- Living nearby is a noisy proxy for actual talk; residence choice is not random, so endogeneity is reduced, not removed.
- 47 bps is significant only at 10%; effect on whole-fund performance is much smaller.
- US mutual funds 1996-2010; conversations are not observed.

**Links.** Builds on Hong, Kubik & Stein (2005) and the social networks material (lecture 6); contrasts with Fang et al.: media trades destroy value, social trades create it.

*Sources: slides p.51-61, paper p.3-5, 8, 39.*

#### Also cited on the slides
- **Lakonishok, Shleifer & Vishny (1992).** Corporate pension sponsors prefer external managers (blame shifted to "scapegoats") and active over passive management (slide p.18).
- **Barber & Odean (2008).** Individuals are net buyers of attention-grabbing stocks (slide p.31).
- **Engelberg & Parsons (2011).** Individuals' trading is highly correlated with local media coverage (slide p.31).
- **Da, Engelberg & Gao (2011).** Google search frequency predicts higher prices over the next 2 weeks and reversals within a year (slide p.31).
- **Solomon, Soltes & Sosyura (2012).** Flow catering: fund investors like media-covered stocks and managers buy them to please them (slide p.41).
- **Cohen, Frazzini & Malloy (2008).** Managers who went to HBS hold more of firms run by HBS classmates and do surprisingly well on them (slide p.47).
- **Hong, Kubik & Stein (2005).** Holdings and trades of fund managers in the same city are correlated (slide p.49).
- **Cao, Chen, Cohen & Zhao (2026).** Managers with executive spouses earn higher gross returns, driven by trades in the spouse's industry that anticipate earnings surprises (slide p.50).

## Lecture 7: Investments: genetics v. financial literacy

### Barnea, Cronqvist & Siegel (2010): Nature or nurture: What determines investor behavior?
[Lesson](/lessons/behavioural/barnea-cronqvist-siegel-2010) · Required reading (paper not uploaded; from the slides) · Mock exam: —

**Question.** Is the large heterogeneity in investment behaviour across individuals driven by genes (nature) or by environment such as parenting and individual experience (nurture)?

**Data and method.** 37,504 Swedish twins with financial-asset data from the Swedish Tax Agency. Identical twins share 100% of their genes, fraternal twins 50%. Outcomes: stock market participation, share in equities, portfolio volatility. The ACE model $y_{ij} = \beta_0 + \beta X_{ij} + a_{ij} + c_i + e_{ij}$ splits residual variance into additive genetic (A), shared environment (C) and non-shared environment (E) parts, identified from the covariance of identical vs fraternal twins.

**Main findings.**
- Identical-twin correlations (about 0.30 participation, 0.31 equity share, 0.40 volatility) are about twice the fraternal ones (about 0.15-0.18); random age-matched pairs are near zero (slide p.36).
- The genetic share is about 30% (A = 0.2866 participation, 0.2825 equity share, 0.3696 volatility); shared environment C = 0; non-shared environment E is about 63-72% (slide p.38).
- The genetic effect survives controls for gender, age, marital status, health, education, business ownership, wealth and home ownership (slide p.39).
- With age the genetic share falls from 44.5% to 16.2%; the shared-environment effect exists only before age 30 and then disappears; non-shared experience grows (slides p.40-41).

**Mechanism.** Genes set baseline tendencies (risk preferences, IQ and trust are partly heritable, slide p.39); parenting matters only early; individual experiences increasingly drive behaviour over the life cycle.

**Critique and limits.**
- Financial literacy education helps only through its non-genetic influence; but even fully genetic variation does not stop entry-barrier policies from raising average participation (slide p.43).
- Twin studies assume identical and fraternal twins share their environment equally, and the model treats genes as additive (standard caveats, general knowledge).
- Swedish data: external validity to other markets is open.

**Links.** Experience effects of Malmendier & Nagel (2011, lecture 1) fit the growing non-shared environment; Calvet et al. (2009) show the environment side (wealth, education).

*Sources: slides p.34-43, 61; paper not uploaded.*

### Calvet, Campbell & Sodini (2009): Measuring the financial sophistication of households
[Lesson](/lessons/behavioural/calvet-campbell-sodini-2009) · Required reading · Mock exam: —

**Question.** Households make investment mistakes (underdiversification, inertia in risk taking, the disposition effect). Can one index of financial sophistication explain the three mistakes jointly, and who makes fewer of them?

**Data and method.** Swedish population panel from Statistics Sweden, about 4.8 million households, 1999-2002, with holdings by ISIN. Mistakes: relative Sharpe ratio loss against the MSCI World index; inertia as the absolute change in log risky share; the disposition effect as PGR minus PLR. Pooled regressions on household characteristics (N 102,731), then a restricted regression on a single index.

**Main findings.**
- Financial wealth has a strongly negative effect on all three mistakes (t-statistics of -59.70, -58.10 and -44.40); larger and more educated households make smaller mistakes; entrepreneurs make larger ones.
- Raw mistakes are weakly correlated across households (15.5%, -10.7%, 5.1%), but fitted values are highly correlated (76.8%, 53.4%, 80.9%), so one combination of characteristics explains them.
- The index rises with log financial wealth (4.335, t 72.40) and household size, less with education, and falls for entrepreneurs and immigrants.
- The index correlates 0.35 with the risky share: sophisticated households invest more aggressively and err less.

**Mechanism.** Sophistication, proxied by wealth, education and family size, reduces mistakes; households that are confident in their understanding of markets take more risk.

**Critique and limits.**
- A mistake is hard to establish unambiguously (preferences may differ), and the index is only a statistical combination of characteristics, not a direct literacy measure (the authors note this).
- The disposition measure uses winners defined against the world index because purchase prices are missing; the proportionality restriction costs the most explanatory power for the disposition effect (adjusted R-squared 1.91% vs 3.13% unrestricted).

**Links.** Underdiversification and the disposition effect from lecture 5; the lecture 7 theme of genetics vs literacy.

*Sources: slides p.44-48; paper PDF pp.1-6 (journal pp.393-398).*
