---
concept: bf:fang-peress-zheng-2014
title: "Fang, Peress & Zheng (2014): media coverage, limited attention and mutual fund trading and performance"
est_minutes: 12
---
:::: pretest {#fpz-pre}
If a stock appears often in the national newspapers, would professional fund managers buy more of it, and would that help or hurt performance? What about selling?

::: answer
Heavy coverage raises buys, and the funds most prone to this underperform. Sells show nothing.
:::
::::

::: intuition {#fpz-int src="slides/ABF 6 - Institutional Investors.pdf:31,32,33; readings/S6-2 Fang, Peress & Zheng (2014) - Does media coverage of stocks affect mutual funds.pdf:2"}
**Question.** Does media coverage of stocks affect professionals (mutual fund managers) as it affects individuals (slide 32)? Slide 33 adds: does it affect performance, and is the effect asymmetric between buys and sells?

**Background (slide 31).** Individuals are net buyers of attention-grabbing stocks, and their trading follows local media coverage (the [[attention-effect|attention effect]], covered in the lesson on excess trading). Da, Engelberg and Gao find that Google search frequency predicts higher prices over the next two weeks and a **reversal** within a year. A reversal means the price rise is undone: the stock falls back, so the gain was temporary demand, not information.

**Two hypotheses (slide 32).** The slide calls them the sophistication and unsophistication hypotheses; the paper (FPZ p2) calls them the null hypothesis and the limited attention hypothesis.
- *Sophistication (null).* Institutions have more resources, and print media are slower than newswires. In an efficient market news is already in prices, so reacting to an article earns no superior return.
- *Unsophistication (limited attention).* Media coverage lowers the search cost of a stock. Some managers have [[limited-attention|limited attention]] and are pulled toward covered stocks. That trading reflects scarce cognitive resources, not information, so performance is inferior.

**Why buys and sells should differ (FPZ p2).** Funds usually cannot sell short (see [[short-sales-constraints|short-sales constraints]]). A manager can buy any stock in the market but can sell only what the fund already holds. Buying is a search over the whole market, where coverage helps a lot; selling is a search among a few holdings. The paper predicts a larger impact on buys, and a stronger propensity-performance relation for buys.
:::

:::: formal {#fpz-formal src="slides/ABF 6 - Institutional Investors.pdf:34,35,36,38,39; readings/S6-2 Fang, Peress & Zheng (2014) - Does media coverage of stocks affect mutual funds.pdf:4"}
1. [definition] Data: NYSE stocks plus 500 random NASDAQ stocks, 1993 to 2002, covered by four national dailies (USA Today, WSJ, NYT, Washington Post), about 11% of US weekday circulation (FPZ p4). A stock's coverage is its number of articles (slide 34).
2. [definition] Four quarterly measures (slide 34): log(1 + articles); coverage type (none, low, high); a covered indicator; a high-coverage indicator. Used together, the last two let the effect be nonmonotonic.
3. [definition] Aggregate regression (slides 35, 36): the dependent variable is a fund's dollar buys (or sells) of a stock in a quarter divided by the fund's total net assets (TNA).
4. [assumption] Controls: stock turnover, size, size squared, book-to-market and past return. Fund and quarter fixed effects mean each fund is compared with its own average trading level and each quarter with the market-wide level, removing stable fund traits and common shocks.
5. [definition] Propensity (slide 38). Step 1: for each fund f and quarter t, regress across stocks i:
$$\frac{\text{DollarBuy}_{f,i,t}}{TNA_{f,t-1}} = \beta_{f,t}\,Coverage_{i,t-1} + \gamma_{f,t}\,Size_{i,t-1} + \delta_{f,t}\,Turnover_{i,t-1} + cons + \varepsilon_{f,i,t}$$
Here $\beta_{f,t}$ says how strongly that fund tilted toward covered stocks. Step 2: [[propensity-buy-media|PROPENSITY_BUY_MEDIA]] is the precision-weighted average of $\beta_{f,t}$ over four consecutive quarters, and the same is done for sells. The propensity is persistent (slide 38).
6. [economics] Performance test (slide 39): sort funds into deciles of propensity and regress performance on the decile rank, against CAPM, three-factor and four-factor [[alpha|alpha]]. Lower alpha for higher rank supports limited attention.
::::

::: intuition {#fpz-res src="slides/ABF 6 - Institutional Investors.pdf:35,36,37,39,40,43,44; readings/S6-2 Fang, Peress & Zheng (2014) - Does media coverage of stocks affect mutual funds.pdf:1,16"}
**Buys (slide 35).** More coverage means more buys, but not monotonically. The log(articles) coefficient is 0.0065 (t 2.37). With the two indicators together, the covered indicator is -0.0104 (t -2.65) and the high-coverage indicator is +0.0139 (t 3.72). Light coverage does not raise buys; only heavy coverage does.

**Sells (slide 36).** No media coefficient is significant (0.0011 with t 0.33; -0.0001 with t -0.01). Reason: short-sales constraints; managers can only sell what they hold.

**Higher-frequency data (slide 37).** Trade-level data confirm that media affects mutual funds' buys more than sells. Some other institutions, such as [[hedge-fund|hedge funds]], also seem to sell high-coverage stocks.

**Performance (slide 39).** Funds with a higher propensity to buy media-covered stocks do worse. The coefficient on the decile rank is -2.619 (t -6.85) for the CAPM, -1.055 for the three-factor and -1.739 for the four-factor model. In the CAPM, each decile means 2.6 basis points lower monthly alpha; top versus bottom is 2.6 x 9 x 12, about 2.8% a year (FPZ p16). Across models the gap is 1.1% to 2.8% a year (FPZ p1). Sell propensity shows no relation to performance (slide 40).

**Manager turnover (slide 43).** After a manager change, the fund's buy-propensity quintile rank falls by 0.490 (t -2.30), against -0.014 without a change (difference -0.477, t -2.59). Sell propensity does not change significantly. Limited attention is a manager trait, not a fund trait.
:::

:::: worked {#fpz-work src="exams/mock_exam.pdf:1; slides/ABF 6 - Institutional Investors.pdf:32,35,36,39,40; readings/S6-2 Fang, Peress & Zheng (2014) - Does media coverage of stocks affect mutual funds.pdf:2"}
**Mock exam Q5 (8 points).** "Media coverage. a) How does media coverage affect institutional trading according to Fang et al. (2014)? (2 points) b) Explain their two hypotheses and the empirical evidence they provide. (4 points) c) Are their results symmetric across buys and sells? Why? (2 points)"

No official answers were provided, so these are model answers built from the slides and the paper.

**a)** Heavy media coverage of a stock makes mutual funds buy more of it, relative to fund size (slide 35). The effect is nonmonotonic: light coverage does not raise buys, only high coverage does.

**b)** The sophistication (null) hypothesis says institutions have the resources to process information, so media attention should not move their trading, and any news is already in prices. The unsophistication (limited attention) hypothesis says that coverage lowers search costs and pulls managers with limited attention toward covered stocks, so their trades reflect a shortage of cognitive resources and not information, and performance is worse. The evidence favours the second. Buys rise with heavy coverage (slide 35). Funds with a high propensity to buy covered stocks have lower alpha in all three models, the top decile 1.1% to 2.8% a year below the bottom (slide 39; FPZ p1). Flow catering and signed coverage do not explain it (slides 41, 42).

**c)** No. Coverage raises buys but has no significant effect on sells, and the sell propensity is unrelated to performance (slides 36, 40). Mutual funds usually cannot short, so they can buy any stock but sell only holdings. Search costs are higher for buys, and coverage helps there (FPZ p2).
::::

::: breaks {#fpz-breaks src="slides/ABF 6 - Institutional Investors.pdf:37,41,42,43; readings/S6-2 Fang, Peress & Zheng (2014) - Does media coverage of stocks affect mutual funds.pdf:2,3,4" source=general}
**Mechanism.** Coverage lowers search cost; limited-attention managers buy covered stocks without information and underperform (FPZ p2).

**Alternatives addressed.**
- *Flow catering* (slide 41; FPZ p3). Fund investors, not managers, like covered stocks, send money to funds holding them, and managers buy to please them. If so, funds buying covered stocks should receive more future flows. They do not, so manager attention drives the results.
- *Signed coverage* (slide 42; FPZ p3). If managers traded on news content, positive coverage should bring buys and negative coverage sells. The sign does not matter: any coverage triggers more trading, pointing to salience.
- *Fund versus manager trait* (slide 43). The propensity changes when the manager changes.

**Remaining critique** (general reasoning).
- Coverage may still proxy for unobserved news or stock traits.
- Four print dailies, 1993 to 2002 (FPZ p4), unlike today's media.
- Sells may be insignificant for lack of power, not only short-sale limits.
- Hedge funds do sell high-coverage stocks (slide 37), so the result is about constrained mutual funds.
- The propensity-alpha link is a cross-sectional correlation, not a randomised test.
:::

::: connections {#fpz-conn src="slides/ABF 6 - Institutional Investors.pdf:31,41,44,64"}
**Course links.** It extends the [[attention-effect|attention effect]] for individuals (Engelberg and Parsons, lesson on excess trading) to professionals. The asymmetry is the short-sales constraint idea from lecture 1 (limits to arbitrage). [[flow-catering|Flow catering]] links to the lecture 5 fund flows. Goyal and Wahal is another professional failure in this lecture. The conclusion (slide 64): mass media destroys value, it gives only salience and no signal.

**Common mistakes.** Saying sells rise too. Saying the content or tone of the news drives trades (slide 42: sign is irrelevant). Mixing up fund investors' attention (flow catering) with managers' attention.
:::

:::: check {#fpz-chk}
1. In the buy regression, what do the covered indicator (-0.0104) and the high-coverage indicator (+0.0139) tell us together?

::: answer
Light coverage does not raise buys, and may lower them; only heavy coverage raises them. The relation is nonmonotonic.
:::

2. What would you expect if mutual funds could short freely?

::: answer
Selling would also be a search over the whole market (any stock could be shorted), so coverage should move sells too, and the sell propensity should relate to performance. The asymmetry should shrink.
:::
::::

::: exam {#fpz-exam}
Signal bf-s01: the mock exam asks one three-part question per lecture, and Q5 (8 of 40 points) is this paper.
:::

::: summary {#fpz-sum}
Heavy media coverage raises mutual fund buys but not sells, because funds can sell only what they hold. Managers with a higher propensity to buy covered stocks earn lower alpha, about 2.8% a year in the CAPM between top and bottom deciles. Flow catering and signed news do not explain this, and the propensity follows the manager. Even professionals have limited attention.
:::
