---
concept: bf:rhodes-kropf-2005
title: "Rhodes-Kropf, Robinson & Viswanathan (2005): valuation waves and merger activity"
est_minutes: 12
revised: 2026-12-11
revision_note: "Added the mock exam Q2 (a)/(b)/(c) with a model answer; exam block now follows the mock."
---
:::: pretest {#rkrv-pre}
Merger waves peak when stock markets peak. Is that because firms are buying assets at a time when assets are most productive, or because buyers' shares are overpriced and they use them as money? How could you tell the two apart?

::: answer
Both stories fit the timing, so timing alone cannot decide. The paper splits a firm's [[market-to-book|market-to-book]] ratio into a part that signals genuine growth and parts that signal [[mispricing|mispricing]], and checks which part predicts who buys whom.
:::
::::

::: intuition {#rkrv-int src="slides/ABF 2 - Corporate Finance - M&A.pdf:17,18,19,20,21,22,23; readings/S2-1 Rhodes-Kropf, Robinson & Viswanathan (2005) - Valuation waves and merger activity [accepted manuscript].pdf:2,3,4,5"}
**Question.** Deal counts rise and fall with the stock market (slide 17: about 15,400 deals in 1998 against about 2,800 in 1985). Does overvaluation drive merger activity? The paper (p.2) notes the puzzle that makes this hard to believe: why would a value-maximising target accept overvalued shares as payment? It tests three answers (slides 18, 21-23).

1. **Rational Q theory.** There is no mispricing. High [[tobins-q|Q]] (roughly market-to-book) firms have good investment opportunities and buy low-Q firms, redeploying assets to better use.
2. **Information frictions** (Rhodes-Kropf and Viswanathan). Everyone is rational but target managers cannot tell a truly large synergy from an overvalued bidder. When the whole market is overvalued, targets overestimate synergies and accept.
3. **Agency and market timing** (Shleifer and Vishny). Investors are irrational and target managers are short-term. They sell for overvalued stock while their own shares are still overvalued, and the market does not punish this. Overvalued acquirers can still create value, because they pay with stock worth more than the true value of what they give up (price minus [[fundamental-value|fundamental value]], slide 23).

Stories 2 and 3 are economically different but predict the same thing: overvalued firms use stock to buy relatively less overvalued firms, in overvalued sectors (paper p.8).

**The method.** Market-to-book is split into three pieces (formal block), using yearly industry regressions of market value on accounting data. They explain 80% to 94% of within-sector variation in market values (p.3).

**Example 1 (numeric, fictional).** A firm has $m-b=0.80$ in logs. If its [[firm-specific-error|firm-specific error]] is 0.50, its [[sector-error|sector error]] is 0.15 and long-run value-to-book is 0.15, the parts add to 0.80. Only the last 0.15 is growth.

**Example 2 (real world).** AOL bought Time Warner on 10 January 2000, at the peak of the Internet bubble, for about USD 182 billion in stock and debt (slides 36-37). The planned gains never materialised and the company was later split at much lower values. A commentator quoted on the slide says AOL "chose the moment, almost to the day, when his stock was most valuable and then used it as currency". This is the pattern of story 3.
:::

:::: formal {#rkrv-formal src="slides/ABF 2 - Corporate Finance - M&A.pdf:24,25; readings/S2-1 Rhodes-Kropf, Robinson & Viswanathan (2005) - Valuation waves and merger activity [accepted manuscript].pdf:3,4"}
1. [identity] Market-to-book is market-to-value times value-to-book, so in logs $m-b = (m-v)+(v-b)$, where $m$, $v$, $b$ are log market value, log fundamental value, and log book value.
2. [definition] $\theta_{it}$ is the firm's accounting information. $\alpha_{jt}$ are sector $j$ multiples in year $t$, and $\bar\alpha_j$ are the sector's long-run multiples (the average of $\alpha_{jt}$ over time).
3. [identity] Insert two value measures: $$m_{it}-b_{it} = \underbrace{(m_{it}-v(\theta_{it}|\alpha_{jt}))}_{\text{firm-specific error}} + \underbrace{(v(\theta_{it}|\alpha_{jt})-v(\theta_{it}|\bar\alpha_j))}_{\text{time-series sector error}} + \underbrace{(v(\theta_{it}|\bar\alpha_j)-b_{it})}_{\text{long-run value-to-book}}$$
4. [economics] The first piece is mispricing relative to peers (the slide gives Tesla as an example). The second is the whole sector being hot (dot-com 1999-2000). The third is long-run growth opportunities (software, biotech). Only the third is "real" growth in the Q theory sense.
::::

::: visual {#rkrv-vis src="slides/ABF 2 - Corporate Finance - M&A.pdf:26,27,28,29,30"}
Means from the slides' table (Tar. = target, Acq. = acquirer; log units):

| Component | Non-merger | Target | Acquirer | Cash Tar / Acq | Stock Tar / Acq |
|---|---|---|---|---|---|
| $m-b$ | 0.59 | 0.69 | 0.83 | 0.61 / 0.79 | 0.87 / 1.12 |
| Firm-specific error | -0.02 | 0.01 | 0.50 | -0.11 / 0.49 | 0.11 / 0.64 |
| Sector error | 0.07 | 0.13 | 0.18 | 0.13 / 0.19 | 0.18 / 0.26 |
| Long-run value-to-book | 0.54 | 0.54 | 0.16 | 0.59 / 0.11 | 0.58 / 0.23 |

The acquirer-target gap in $m-b$ is 0.14, but the gap in firm-specific error is 0.49. The long-run gap runs the other way: 0.16 for acquirers against 0.54 for targets.
:::

:::: worked {#rkrv-work src="slides/ABF 2 - Corporate Finance - M&A.pdf:26,27,28,29,30,38; readings/S2-1 Rhodes-Kropf, Robinson & Viswanathan (2005) - Valuation waves and merger activity [accepted manuscript].pdf:44,45"}
**Worked example (exam-style, not a past exam).** "Acquirers have higher market-to-book than targets. Does that support Q theory? Use the paper's decomposition."

1. Q theory says high-Q firms buy low-Q firms because they have better growth opportunities. That would show up in the long-run value-to-book piece.
2. The data: acquirers' mean gap in $m-b$ over targets is $0.83-0.69=0.14$. Almost all of it is firm-specific error (0.50 against 0.01) and some is sector error (0.18 against 0.13). Long-run value-to-book is lower for acquirers (0.16 against 0.54).
3. **Conclusion:** the high-buys-low pattern is driven by short-run mispricing, not growth. Acquirers are overvalued relative to peers, they pay mostly in stock, and they buy firms with more growth. This fits the information-frictions and agency stories, and is a puzzle for plain Q theory.

::: why Why is an overvalued acquirer happy to pay in stock?
Its shares are worth less than their price, so stock is cheap money for it.
:::
::::

:::: worked {#rkrv-mock src="exams/mock_exam.pdf:1; slides/ABF 2 - Corporate Finance - M&A.pdf:18,21,22,23,24,26,27,28,29,30; readings/S2-1 Rhodes-Kropf, Robinson & Viswanathan (2005) - Valuation waves and merger activity [accepted manuscript].pdf:3,4,8,44,45"}
**Mock exam Q2 (exams/mock_exam.pdf p1, 9 points; no official solution, model answer written for this app).** "Merger waves. a) What is the effect of misvaluation on merger waves according to Rhodes-Kropf et al. (2005)? (2 points) b) Describe the three theories they consider and which one(s) they find evidence for. (4 points) c) Describe how their market-to-book decomposition helps identify company misvaluation. (3 points)"

**a)** Misvaluation drives merger activity: overvalued firms use their stock to buy relatively less overvalued firms, and this happens in overvalued sectors, so waves arise when valuations are high. It is not the whole story: misvaluation explains about 15% of sector-level merger activity (paper p.5).

**b)** (1) Rational Q theory: no mispricing, high-Q firms with good investment opportunities buy low-Q firms. (2) Information frictions (Rhodes-Kropf and Viswanathan): everyone is rational, but target managers cannot tell a large synergy from an overvalued bidder, so in an overvalued market they overestimate synergies and accept stock. (3) Agency and market timing (Shleifer and Vishny): investors are irrational and short-term target managers sell for overvalued stock. The evidence supports (2) and (3), which make the same prediction (paper p.8). It is a puzzle for (1): acquirers have lower long-run value-to-book than targets (0.16 against 0.54), so they are not the growth firms.

**c)** Log market-to-book is split into three pieces: firm-specific error (price against value implied by sector multiples of the same year), sector error (sector multiples of the year against long-run multiples) and long-run value-to-book (growth). The first two are the short-run misvaluation measures, while only the third is real growth. The acquirer-target gap in firm-specific error is 0.50 against 0.01, while the gap in total $m-b$ is only 0.14 (0.83 against 0.69). Without the split the misvaluation would be hidden in a single ratio.

::: why Why is it not enough to compare acquirers' and targets' market-to-book?
Market-to-book mixes misvaluation with growth opportunities. Only the decomposition shows that acquirers' high ratio comes from the error pieces while their growth component is lower.
:::
::::

::: breaks {#rkrv-breaks src="slides/ABF 2 - Corporate Finance - M&A.pdf:31,32,33,34; readings/S2-1 Rhodes-Kropf, Robinson & Viswanathan (2005) - Valuation waves and merger activity [accepted manuscript].pdf:5,35,36,45"}
- **Probability regressions.** Higher firm-specific error raises the probability that a firm is in a merger (coefficients 0.153 to 0.209), that it is the acquirer rather than the target (0.279 to 0.379) and that it pays in stock (0.116 to 0.174). Long-run value-to-book lowers the first two probabilities.
- **Sector waves and year effects.** The number of mergers in a sector rises with sector $m-b$ (24.673, t 3.82 with sector effects), but this vanishes once year effects are added (12.676, t 1.82; 8.260, t 1.24 with year effects alone). The paper (pp.34-35) says this means an external factor such as deregulation, hitting all sectors in the same year, cannot be ruled out. But $m-b$ mixes two opposing parts: sector error, which still raises merger activity with both effects, and long-run value-to-book, which lowers it. Slides ask "Why? Think animal spirits": in years when all sectors are hot together, the common sentiment is absorbed by the year effect.
- **Limits (paper pp.5, 44-45).** Misvaluation explains about 15% of sector-level merger activity, so neoclassical shocks matter. And low-growth firms buying high-growth targets is left unexplained; the authors offer possibilities (managers backing up market beliefs, buying talent, entrenchment).
:::

::: connections {#rkrv-conn src="slides/ABF 2 - Corporate Finance - M&A.pdf:4,5,6,38,65"}
This is the rational-managers, irrational-investors approach (slide 5; slide 65 lists it as the second of four conclusions). Compare with [[market-timing|market timing]] and [[catering|catering]] ideas from the first lecture. Common mistakes: calling all high market-to-book "overvaluation" (the long-run part is growth), and saying the paper proves irrationality (it also fits rational information frictions).
:::

:::: check {#rkrv-chk}
1. Which component of market-to-book differs most between acquirers and targets, and what does the next-largest difference say?

::: answer
Firm-specific error: 0.50 against 0.01. Long-run value-to-book differs in the opposite direction: 0.16 against 0.54, so acquirers are the low-growth firms.
:::

2. What happens to the sector-level link between $m-b$ and merger counts when year effects are added, and why?

::: answer
It loses significance (12.676, t 1.82 with sector and year effects). Common year-level shocks absorb it, and $m-b$ mixes opposing parts (positive sector error, negative long-run value-to-book).
:::
::::

::: exam {#rkrv-exam}
The mock exam (signal bf-s01) asks one three-part question per lecture, mostly on a paper; lecture 2's mock question was Q2 on Rhodes-Kropf et al.: (a) the effect of misvaluation on merger waves, (b) the three theories and which get support, (c) how the market-to-book decomposition identifies misvaluation. Be ready to name the three theories, say that the evidence favours information frictions and agency/timing over Q theory, and explain the three components with the 0.50 against 0.01 and 0.16 against 0.54 contrasts. Any lecture 2 paper could still be asked.
:::

::: summary {#rkrv-sum}
The paper splits market-to-book into firm-specific error, sector error and long-run value-to-book. Overvalued acquirers (firm-specific error 0.50 against 0.01) buy less overvalued targets, mostly with stock, in hot sectors, while low-growth acquirers buy high-growth targets (0.16 against 0.54). This supports misvaluation theories and is a puzzle for plain Q theory. Misvaluation explains about 15% of sector-level merger activity, so economic shocks still matter.
:::
