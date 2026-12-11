# Reading brief: Cunningham, Causal Inference: The Remix, ch.7 Instrumental Variables

- **Reference:** Cunningham, S., *Causal Inference: The Remix*, chapter 7 "Instrumental Variables" (web edition; the chapter cites work up to 2025).
- **File:** `readings/W4 Cunningham - The Remix, Ch7 Instrumental Variables.pdf`
- **Pages:** 78 PDF pages (page-001 to page-078). Printed page numbers do not exist (web chapter printed to PDF); every citation below is a PDF page (`p.NN` = page-NN). Footnotes are collected on p.76-78.
- **Course role:** Assignment 2 (IV study) reading, with Huntington-Klein ch.19 (briefed separately). Course skips derivations: stress intuition, assumptions, interpretation (LATE), and diagnostics.
- **Notation of the book:** instrument Z, treatment D (S for schooling in the quarter-of-birth and Card examples), outcome Y, confounder A (ability), error epsilon. C(.,.) = covariance, V(.) = variance (p.9).

## Page map

| PDF pages | Content |
|---|---|
| 1-7 | Intro; 7.1 "Thanksgiving dinner" and the **strangeness principle** (sex of first two children, jury duty, Gordon Ramsay) |
| 8-9 | 7.2 DAG, schooling/ability example, OLS bias formula (7.1-7.4) |
| 10-13 | Wald estimator as ratio of covariances (7.5-7.9); reduced form / first stage; exclusion vs independence; untestability; talk to people |
| 13-17 | 7.3 2SLS; Wald = 2SLS numerically (7.10-7.18); Table 7.1 (0.1880626 four ways) |
| 17-21 | 7.4 Weak instruments begins; Angrist-Krueger quarter of birth: design, first stage and reduced form figures |
| 21-23 | Table 7.2 first stage, Table 7.3 OLS vs 2SLS; 180 instruments |
| 23-26 | Bound-Jaeger-Baker critique; bias formulas (7.20-7.22); Tables 7.4-7.5; random-instrument simulation |
| 26-28 | What to do about weak IV; F thresholds; effective F; Anderson-Rubin intervals; summary |
| 28-30 | 7.5 LATE prologue: Angrist draft lottery, "models cannot perform magic", Heckman identification at infinity |
| 31-36 | Potential outcomes and potential treatment status; five LATE assumptions (SUTVA, independence, exclusion, first stage, monotonicity); LATE formula; four groups |
| 37-39 | 7.6 College in the County (Card 1995): 2SLS, Table 7.6, why LATE > OLS |
| 40-44 | 7.7 Design 1: lotteries / noncompliance in RCTs; Oregon Medicaid (Tables 7.7-7.11) |
| 44-54 | Design 2: judge fixed effects; Gaudet et al.; assumptions; Frandsen et al. test; Stevenson bail study; JIVE; Table 7.12 |
| 54-57 | Design 3: Bartik / shift-share instruments |
| 57-60 | Design 4: fuzzy RDD as IV (7.37-7.43) |
| 60-66 | Design 5: elasticity of demand; Wright; Graddy fish market (Table 7.14); LATE reading of an elasticity |
| 67-76 | 7.8 Presenting IV results: treatment assignment mechanism; figures of instrument, first stage, reduced form (meth and foster care, Table 7.15) |
| 76 | 7.9 Concluding remarks |
| 76-78 | Footnotes 1-23 |

## Content by section

### History and motivation (p.1, 28-30, 60-61)
- IV is "the Justin Bieber of causal inference ... perhaps second only to the RCT" (p.1). Core insight: use random variation in one variable to identify the causal link between two others (p.1).
- Invented in the 1920s by Philip Wright to estimate the elasticity of demand: observed prices and quantities are equilibrium points, so price-quantity correlation is not the demand curve; need a variable that shifts supply only (p.60-61, Wright 1928 figure p.61).
- Wald (1940), Angrist (1991) named for the ratio estimator (p.8, 10).
- Angrist (1990) draft lottery as instrument for Vietnam service; Heckman (1990) showed IV identifies average effects only with "identification at infinity" (instrument moves nearly everyone in or out of treatment); Imbens and Angrist (1994) answered "what does IV identify when compliance is imperfect?" with LATE (p.28-31). Angrist, Imbens, Rubin (1996) follow-up (fn.9, p.77).
- Message of p.29: "statistical models don't generate randomness - they exploit it"; 2SLS cannot create exogenous variation.

### The DAG view and the strangeness principle (p.1-7, 8)
- Strangeness principle: a good instrument produces a correlation with the outcome that an intelligent layperson finds baffling until the treatment is revealed (p.1, 4-5). Test: the reduced form looks strange without D; filling D in removes the strangeness.
- Examples: (i) Angrist and Evans (1998): sex of first two children (same sex vs mixed) as instrument for family size, outcome maternal labour supply; "almost a full percentage point" lower labour participation for same-sex pairs (p.2-4; DAG with "?" in Fig 7.2, family size in Fig 7.3). (ii) Aunt Linda: jury duty leads to apprenticeship leads to success as a chef (Fig 7.4, p.5-6; fictional story). (iii) Gordon Ramsay (fictional) is NOT a valid instrument: he can affect success directly (money, publicity), so it "breaks the exclusion restriction" (p.7).
- Standard DAG (Fig 7.6, p.8): Z -> D -> Y, with A -> D, A -> Y and epsilon -> Y; Z has no arrow to Y or A. Running example: D = college, Y = earnings, A = ability; candidate instruments: proximity to college, tuition policy (p.8).
- A valid instrument "neither directly causes the outcome, nor is it correlated with things that do - except for the treatment" (p.4).

### Constant treatment effects: OLS bias, Wald, 2SLS (p.8-17)
Model and OLS bias (p.8-9):
$$Y_i=\alpha+\delta D_i+\gamma A_i+\varepsilon_i \quad (7.1)$$
Ability unobserved, so one estimates $Y_i=\alpha+\delta D_i+\eta_i$ with $\eta_i=\gamma A_i+\varepsilon_i$ (7.2). OLS coefficient is scaled covariance:
$$\hat\delta=\frac{C(Y,D)}{V(D)}\quad(7.3)\qquad\Rightarrow\qquad \hat\delta=\delta+\gamma\frac{C(A,D)}{V(D)}\quad(7.4)$$
With $\gamma>0$ and $C(A,D)>0$, OLS is upward biased; the bias is the second term (p.9). Covariance definition: $C(Y,D)=E[YD]-E[Y]E[D]$ ("expectation of the product minus the product of the expectations", fn.3 p.77).

Instrument covariance (p.10):
$$C(Y,Z)=\delta C(D,Z)+\gamma C(A,Z)+C(\varepsilon,Z)\quad(7.5)$$
With $C(A,Z)=0$ and $C(\varepsilon,Z)=0$ (DAG: Z reaches A only through colliders $Z\to D\leftarrow A$ and $Z\to D\to Y\leftarrow A$):
$$C(Y,Z)=\delta\, C(D,Z)\quad(7.6)\qquad\Rightarrow\qquad \hat\delta_{Wald}=\frac{C(Y,Z)}{C(D,Z)}=\delta\quad(7.7\text{-}7.8)\ \text{(p.11)}$$
- Numerator = **reduced form** (effect of Z on Y); denominator = **first stage** (effect of Z on D). The book notes the Wald estimator is also called "the ratio" / ToT in some places (fn.5, p.77).
- Identifies delta so long as $C(A,Z)=0$ or $\gamma=0$, $C(\varepsilon,Z)=0$, and $C(D,Z)\neq0$ (p.11).
- Consistency: $\operatorname{plim}\hat\delta=\delta$ (7.9, p.12). In finite samples the gap depends on first-stage strength (p.12, 14).
- Sample form (7.11-7.12, p.14): $\hat\delta_{Wald}=\delta+\frac{\frac1n\sum(Z_i-\bar Z)\varepsilon_i}{\frac1n\sum(Z_i-\bar Z)D_i}$, i.e. "small if n is large".
- Reduced form is just a covariance that can always be computed; it "cannot ... tell you whether an instrument is valid" (p.12).

2SLS (p.13-15). Two equations:
$$Y_i=\alpha+\delta D_i+\varepsilon_i,\qquad D_i=\gamma+\beta Z_i+\epsilon_i\quad(7.10)$$
with $C(Z,\varepsilon)=0$ (exclusion plus independence combined) and $\beta\neq0$ (nonzero first stage). Using $\hat\beta=C(Z,D)/V(Z)$ (7.14) and multiplying numerator and denominator by $\hat\beta$ (7.15):
$$\hat\delta_{Wald}=\frac{C(\hat\beta Z,Y)}{V(\hat\beta Z)}=\frac{C(\hat D,Y)}{V(\hat D)}=\hat\delta_{2SLS}\quad(7.18)\ \text{(p.15)}$$
where $\hat D=\hat\gamma+\hat\beta Z$ are first-stage fitted values (7.16-7.17). Conclusion: "the Wald estimator without covariates is numerically identical to 2SLS" (p.15). Table 7.1 (p.17): four ways (ratio of covariances; ratio of reduced-form to first-stage OLS coefficients; manual two stages; ivregress/AER) all give 0.1880626 (p.16-17), using Card's nearc4 data.
- Kolesar (2013): two families of IV estimators: distance-minimising (LIML) and two-step (2SLS, "more common") (p.13-14).

### Exclusion restriction, independence, untestability (p.12-13, 33-35)
- Reduced-form strangeness embodies two ideas: **exclusion** (instrument cannot directly cause outcome) and **independence** (instrument independent of confounders and error). Author separates them deliberately, as the later potential-outcomes treatment does (p.12).
- Untestable: "we can't directly test whether an instrument satisfies the exclusion restriction, at least not without adding extra assumptions" (p.13). Defence is narrative: "good stories and bad stories", grounded in shoe-leather knowledge of how treatment is assigned (p.13). "Instruments are treatment assignment mechanisms" (p.13). Best advice: talk to people involved and just listen (p.13, 68).
- Independence and exclusion are different: a randomly assigned lottery number satisfies independence but not necessarily exclusion; draft example: low lottery numbers may push people into schooling (deferment) which affects earnings (p.34).
- Independence in potential-outcomes form gives the reduced form a causal reading as the effect of Z on Y, but that may include channels other than D (draft eligibility: enlist, grad school deferment, move to Canada) (p.33-34). Default mindset: independence means physical randomization; "exogeneity" is a loophole word (p.34).
- First stage IS testable (it uses only Z and D) (p.35).
- Indirect checks mentioned: Angrist-Krueger show no quarter-of-birth effect on college graduation, consistent with the compulsory schooling channel only binding through high school (p.22; falsification test, fn.8 p.77); balance checks in judge designs (p.47); overidentification tests with many instruments (only under constant effects, p.57); Frandsen-Lefgren-Leslie test (p.49).
- Concluding view: IV has "up to five assumptions", harder to defend than RDD's one (continuity) (p.76).

### Weak instruments (p.17-28)
- Instruments must move units into/out of treatment; they work like coin flips as assignment mechanisms (p.18).
- Angrist and Krueger (1991) (p.18-22): US school-start cut-off 31 December; compulsory schooling until age 16, so children born early in the year can drop out with less schooling. Quarter-of-birth dummies Q1-Q3 (Q4 omitted) instrument schooling (Fig 7.7-7.8). First stage fades for later cohorts (by 1947 the relationship almost vanished, p.20). Present first stage (Fig 7.8) and reduced form (Fig 7.9) separately, "be transparent" (p.20-21).
- First stage equation (7.19, p.22): $S_i=X\pi_{10}+Z_{1i}\pi_{11}+Z_{2i}\pi_{12}+Z_{3i}\pi_{13}+\eta_i$.
- Angrist-Krueger extended to **180 instruments** (quarter dummies interacted with state and year of birth), expecting more precision; many were weak (p.23). Critique: Bound, Jaeger and Baker (1995), earlier concerns Nelson-Startz (1990), Buse (1992), Bekker (1994) (p.23).
- Bias formulas (p.23-24). OLS: $E[\hat\beta_{OLS}-\beta]=\dfrac{C(\varepsilon,S)}{V(S)}=\dfrac{\sigma_{\varepsilon\eta}}{\sigma_s^2}$ (7.21). 2SLS (Angrist-Pischke form):
$$E[\hat\beta_{2SLS}-\beta]\approx\frac{\sigma_{\varepsilon\eta}}{\sigma_\eta^2}\cdot\frac{1}{F+1}\quad(7.22)$$
F is the population analogue of the first-stage F for joint significance of the instruments. If $F\to0$ the 2SLS bias approaches the OLS bias $\sigma_{\varepsilon\eta}/\sigma^2_\eta$; if $F\to\infty$ the bias goes to zero. Many weak instruments lower F and raise 2SLS bias toward OLS (p.24).
- Bound et al. simulation (suggested by Krueger): with randomly generated "quarter of birth" the second stage still looks reasonable but the first-stage F stays "near ... essentially 1" (p.25-26). Second-stage output does not reveal the bias; the first-stage F does.
- What to do (p.26): use the single strongest instrument (just-identified); LIML (approximately median unbiased, same asymptotics as 2SLS under constant effects); author's opinion: "get stronger instruments or don't do instrumental variables at all".
- Measuring strength (p.26-28): Stock-Yogo (2005) rule of thumb F > 10 (homoskedastic simulations), now "widely seen as too low"; Montiel Olea-Pflueger (2013) effective F (robust to heteroskedasticity; in just-identified case equals the robust F / Kleibergen-Paap Wald); Lee et al. (2022) suggest F above 100 (p.27); weak instruments also distort inference (standard errors too small); Keane and Neal (2022): even with strong instruments t-tests can over-reject when 2SLS is biased toward OLS (p.26-27).
- **Anderson-Rubin (AR) confidence intervals** (p.27-28): valid regardless of instrument strength; interval inverts a hypothesis test (for each candidate coefficient, can it explain the data?); with weak instruments they become huge, possibly containing both signs, which is the honest message. Recommendation (Andrews, Stock, Sun 2019): report AR intervals and the effective F (single endogenous regressor, p.26-28). Multiple instruments: no consensus (p.27).

### Heterogeneous effects: LATE (p.28-39)
Individual effect (7.23, p.31): $\delta_i=Y^1_i-Y^0_i$. "Unrestricted heterogeneous treatment effects" (p.31). Potential outcomes with two arguments, e.g. $Y_i(D_i=0,Z_i=1)\equiv Y_i(0,1)$ (p.31). Potential treatment status (7.24, p.32): $D_i^1$ = i's treatment when $Z_i=1$; $D_i^0$ = i's treatment when $Z_i=0$. Switching equation for the first stage (7.25):
$$D_i=D_i^0+(D_i^1-D_i^0)Z_i,\qquad \pi_{1i}=D_i^1-D_i^0,\qquad E[\pi_{1i}]=\text{average effect of }Z\text{ on }D$$
(first drafts of Imbens-Angrist used index functions; Chamberlain and Rubin suggested potential outcomes and potential treatment status, p.31.)

The five LATE assumptions (p.32-35), draft-lottery example:
1. **SUTVA** (p.32-33): person i's potential treatment and outcomes depend only on own Z and D, no spillovers. Violation example: I enlist because my friend was drafted. (fn.12, p.77: interference needs other frameworks.)
2. **Independence** (7.26): $\{Y_i(D_i^1,1),\,Y_i(D_i^0,0),\,D_i^1,\,D_i^0\}\perp\!\!\!\perp Z_i$. Gives reduced form causal meaning (7.27): $E[Y|Z=1]-E[Y|Z=0]=E[Y_i(D_i^1,1)-Y_i(D_i^0,0)]$, and first stage (7.28): $E[D|Z=1]-E[D|Z=0]=E[D_i^1-D_i^0]$ (p.33-34).
3. **Exclusion** (7.29): $Y_i(D,Z=0)=Y_i(D,Z=1)$ for $D=0,1$ (p.34). Violated if low lottery numbers change schooling by draft avoidance.
4. **Nonzero first stage** (7.30): $E[D_i^1-D_i^0]\neq0$; testable (p.35).
5. **Monotonicity** (7.31): either $\pi_{1i}\ge0$ for all i or $\pi_{1i}\le0$ for all i. Instrument weakly pushes everyone the same direction (some unaffected, e.g. patriots). Without it IV is not a weighted average of the affected group's effects (p.35).

LATE theorem (7.32, p.35):
$$\delta_{IV,LATE}=\frac{\text{Effect of }Z\text{ on }Y}{\text{Effect of }Z\text{ on }D}=\frac{E[Y_i(D_i^1,1)-Y_i(D_i^0,0)]}{E[D_i^1-D_i^0]}=E[(Y_i^1-Y_i^0)\mid D_i^1-D_i^0=1]$$
IV estimates the average effect for those whose treatment was changed by Z, "local" (p.35-36).

Four groups (p.36, footnotes 14-17 on p.78):
| Group | $D^1_i$ | $D^0_i$ | Draft example |
|---|---|---|---|
| Compliers | 1 | 0 | follow the lottery ("prefer obedience") |
| Defiers | 0 | 1 | dodge if drafted, enlist if not |
| Never-takers | 0 | 0 | conscientious objectors (also medically exempt, p.36) |
| Always-takers | 1 | 1 | patriots |
Monotonicity rules out defiers. LATE says nothing about always- or never-takers; with constant effects the distinction is irrelevant (p.36). Whether LATE is the policy parameter varies; for conscription it arguably is (p.36-37). The ATE (Heckman's target) is generally not recoverable (p.30, 36).
- LATE intuition generalises to continuous D and Z and covariates (fn.13, p.77-78); Huntington-Klein (2020) cited for first-stage heterogeneity (fn.18, p.78).

### Applications and designs (p.18-22, 37-66, 67-76)
**College in the county, Card (1995)** (p.37-39): $Y_i=\alpha+\delta S_i+\gamma X_i+\varepsilon_i$ (7.33); Y = log earnings, S = years of schooling; ability in the error and correlated with S so $C(S,\varepsilon)\neq0$. Instrument: four-year college in the respondent's county (lower cost, can live at home). Compliers: those whose decision is swayed by local college; if they are liquidity constrained, estimate is LATE not ATE. 2SLS estimate 0.188 (0.026) (Table 7.6, p.38); first stage 0.829 (0.107) years of schooling; Olea-Pflueger F 60.374; obs 3,010; AR interval 14.4% to 24.8% (p.38-39). Surprise: 2SLS (0.188) bigger than OLS although ability bias would make OLS bigger. Explanations: measurement error in schooling (judged unlikely), or compliers have higher returns because the marginal cost of college is a barrier (underinvestment); liquidity constraints, risk aversion (p.39). 
**Design 1: lotteries / noncompliance** (p.40-44). In RCTs with voluntary participation, treated vs untreated by OLS is biased by self-selection; instrument treatment with random offer and estimate LATE. Oregon Medicaid lottery (Baicker et al. 2013; Finkelstein et al. 2012): 85,000 listed, 30,000 drawn, about 10,000 enrolled (p.41); first stage $INSURANCE=\delta_0+\delta_1LOTTERY+\dots$ (7.34); ITT = reduced form, LATE = full IV (p.42). See Worked numbers.

**Design 2: judge fixed effects / leniency** (p.44-54). Needs (1) a narrow pipeline, (2) randomly assigned decision-makers, (3) discretion (p.44). Gaudet, Harris, John (1933): one judge imprisoned in 34% of cases, another almost 60% (p.45). Imbens-Angrist "administrative screening" example: monotonicity requires official B to accept everyone A would (implausible with multiple criteria) (p.46). Kling (2006): first explicit IV use (no adverse labour-market effects of longer sentences). Key assumptions: independence (random assignment, but defendants may game it, check covariate balance, use original assignment, p.47-48); exclusion (more often the worry: severe judge raises expected penalty so plea bargaining changes; Dobbie-Goldin-Yang (2018) pretrial detention argument is more credible, p.48); monotonicity (hardest: a judge lenient except for some defendants or charges, p.48; Mueller-Smith 2015 parametric fix). Frandsen-Lefgren-Leslie (2023) joint test of exclusion and monotonicity (p.49). Stevenson (2018) Philadelphia bail magistrates: detention raised conviction 13%, sentence length 42%, non-bail fees 41% (p.51). Use judge fixed effects (8 in Stevenson), not one average-strictness instrument; many weak instruments pull 2SLS toward OLS; JIVE ("leave one out", Angrist-Imbens-Krueger 1999) cuts finite-sample bias (p.51-52). Table 7.12 (p.53).

**Design 3: Bartik / shift-share** (p.54-57). Named after Bartik (1991), popularised by Blanchard and Katz (1992); earlier traces Perloff (1957), Freeman (1980). Wage equation $Y_{l,t}=\alpha+\delta I_{l,t}+\rho X_{l,t}+\varepsilon_{l,t}$ (7.35) with immigration flow I endogenous; instrument (7.36):
$$B_{l,t}=\sum_{k=1}^{K} z_{l,k,t_0}\, m_{k,t}$$
$z_{l,k,t_0}$ = initial share of immigrants from source country k in location l at base period $t_0$ (the "share"), $m_{k,t}$ = national inflow from country k (the "shift"); B is the predicted flow, a weighted average of national inflows with initial-distribution weights (p.55). Two views of identification: Goldsmith-Pinkham, Sorkin, Swift (2020) "shares": exogeneity of initial shares, equivalent to using shares as instruments; Borusyak, Hull, Jaravel (2022) "shifts": many exogenous independent shocks suffice even if shares not exogenous (p.56). Challenges: almost 400 industries, many instruments; checks: placebo/pretrends, overidentification tests (fail under heterogeneity), Rotemberg weights (sum to one; higher weight = instrument more responsible for the estimate) (p.57). "Bartik-like" (fn.20 p.78).

**Design 4: fuzzy RDD** (p.57-60). Treatment probability jumps at the cutoff but not from 0 to 1 (7.37); Wald form (7.38) = jump in outcome / jump in treatment probability at $c_0$; same as 2SLS with $Z_i=\mathbf 1[X_i\ge c_0]$ (7.39-7.43). Estimates the LATE for compliers with the usual IV caveats (p.59-60). Examples Hoekstra (2009), Angrist and Lavy (1999).

**Design 5: elasticity of demand** (p.60-66). Price and quantity are jointly determined, so need a supply shifter absent from demand (Table 7.13, p.61-62). Graddy (2006), Fulton Fish Market, whiting: $\log Q=\alpha+\delta\log P+\gamma X+\varepsilon$ (7.44), instrument Stormy = bad weather at sea in the last two days (p.63-64). Through LATE (Angrist-Graddy-Imbens 2000) the elasticity is local to price-compliers; a firm cannot rely on it for pricing since it will not set prices with storms (p.65-66).

**Presenting IV: meth and foster care** (p.67-76). Cunningham and Finlay (2012): instrument = 1995 and 1996 federal acts (text p.73 also says 1997 for pseudoephedrine) on ephedrine and pseudoephedrine, which raised the price of pure meth; instrument, first stage (Fig 7.16) and reduced form (Fig 7.17) each shown as a picture; Table 7.15 shows OLS beside 2SLS (p.69-75).

### How to judge an instrument
- Strangeness principle (p.1, 4-5); Ramsay shows the opposite case (p.7).
- Know the treatment assignment mechanism: a valid instrument "literally moves people into and out of treatment, like coin flips or draft numbers"; talk to people involved; be your own worst critic (p.13, 68-69).
- Independence means physical randomization, not vague "exogeneity" (p.34).
- Show instrument, first stage and reduced form as pictures; show OLS beside IV; report first stage, effective F and AR intervals (p.20-21, 67-75).
- Best instruments come from institutional knowledge (Angrist and Krueger 2001, p.76). Falsification: instrument should not predict outcomes it has no channel to affect (college graduation in A-K, p.22; cocaine and heroin prices in the meth figure, p.70).

## Key passages

1. "A good instrument often feels weird when you hear someone share certain details about it." (p.1)
2. "Finding valid instrumental variables is like finding a four leaf clover." (p.1)
3. "A valid instrument ... neither directly causes the outcome ... nor is it correlated with things that do - except for the treatment." (p.4, ellipses mine)
4. "The bad news is that we can't directly test whether an instrument satisfies the exclusion restriction, at least not without adding extra assumptions." (p.13)
5. "Instruments are treatment assignment mechanisms." (p.13)
6. "Wald is 2SLS." (p.21) and "the Wald estimator without covariates is numerically identical to 2SLS." (p.15)
7. "[I]f the first stage is weak ... the bias of 2SLS approaches [the OLS bias]. But if the first stage is very strong ... the 2SLS bias goes to zero." (p.24, ellipses mine)
8. "If you have a weak instrument problem, then the only real solution for you is either to get stronger instruments or don't do instrumental variables at all." (p.26)
9. "[T]hey don't just bias point estimates in finite samples-they also distort inference: standard errors become too small." (p.26)
10. "Statistical models don't generate randomness-they exploit it." (p.29)
11. "IV estimates the average effect of military service on earnings for the subpopulations who enrolled in military service because of the draft." (p.36)
12. "[A]n IV estimate of the elasticity of demand is not a universal elasticity for everyone in the market. It's a local elasticity, reflecting the behavior of that specific group whose decisions are swayed by the instrument." (p.65)

## Worked numbers

All figures verbatim from the book.
- **Wald = 2SLS, Card data** (p.16-17, Table 7.1): estimate 0.1880626 in all four calculations (ratio of covariances; ratio of OLS coefficients; manual 2SLS; ivregress/AER).
- **College in county, Table 7.6** (p.38-39): estimate 0.188 (0.026); AR interval 14.4% to 24.8%; first stage 0.829 (0.107); Olea-Pflueger F 60.374; obs 3,010. "18.8% increase in wages".
- **Table 7.2** (p.21-22), first stage, 1930-39, quarter I/II/III on total schooling: -0.124 (0.017), "-0.86" (0.017), -0.015 (0.016); 1940-49: -0.085, -0.035, -0.017; high school graduation 1930-39: -0.019, -0.020, -0.004; college graduation 1930-39: -0.005, 0.003, 0.002 (all insignificant in the book's reading, p.22).
- **Table 7.3** (p.22): years of schooling OLS 0.0711 (0.0003), 2SLS 0.0891 (0.0161); 9 year-of-birth dummies.
- **Tables 7.4-7.5** (p.24-25): OLS 0.063 throughout; 2SLS 0.142 (0.033), 0.081 (0.016), 0.060 (0.029) with first-stage F 13.5, 4.8, 1.6 and 3, 30, 28 excluded instruments; with 180 and 178 instruments 2SLS 0.083 (0.009), 0.081 (0.011), F 2.4 and 1.9. Random instruments: F "near ... essentially 1" (p.26).
- **Oregon Medicaid** (p.41-43): 85,000 listed, 30,000 drawn, about 10,000 enrolled. Table 7.7: ever on Medicaid 0.256 (0.004) full sample, 0.290 (0.007) respondents; ever on OHP Standard 0.264, 0.302; months on Medicaid 3.355, 3.943. Table 7.8 ITT / LATE: any hospital admission 0.5% / 2.1%; admissions through ED 0.2% / 0.7%; not through ED 0.4% / 1.6%. Table 7.9 ITT / LATE: usual place of care 9.9% / 33.9%; personal doctor 8.1% / 28.0%; all needed healthcare 6.9% / 23.9%; all needed prescriptions 5.6% / 19.5%; satisfied 4.3% / 14.2%. Table 7.10 ITT / LATE: bankruptcy 0.2% / 0.9%; collection -1.2% / -4.8%; debt reduced by $390 (p.43). Table 7.11 ITT / LATE: health good or better 3.9% / 13.3%; depression screen negative 2.3% / 7.8%. No mortality effect found (p.43).
- **Judge designs** (p.45, 51-53): one judge imprisoned in 34% of cases vs almost 60% (1933 study); Stevenson: 331,971 observations, eight bail judges; detention raised conviction likelihood 13%, sentence length 42%, fees 41%. Table 7.12, effect of detention on guilty plea (mean guilt 0.49): OLS -0.001 (0.002) and 0.029*** (0.002); 2SLS 0.151** (0.065) and 0.186*** (0.064); JIVE 0.162** (0.070) and 0.212*** (0.076). Text: "estimates ranging from 15 to 21%". Instruments: all but two significant at 1%, one p = 0.076, one weak (p < 0.25).
- **Fish market, Table 7.14** (p.64-65): OLS log(price) -0.563 (0.152); 2SLS -1.119 (0.431), AR interval [-2.186, -0.394]; first stage Stormy 0.346*** (0.074); effective F 22.929; N = 111. Text: "A 10% price increase ... 11.1% decrease"; "on days it was stormy, prices rose 34.6%".
- **Meth and foster care, Table 7.15** (p.74-75): OLS 0.001 (0.02), 2SLS 1.54*** (0.59) for total foster care entry; neglect 0.03 vs 1.03** (0.41); physical abuse 0.04 vs 1.49** (0.62); first stage -0.0005*** (0.0001); F 17.60; N 1,343. Text: a 10% increase in meth admissions causes "around a 15% increase in children removed"; removals about 8,000 a month fell to 6,000 when real meth price rose almost 500% (p.73).

## Proposed concepts

All concepts: kind `concept` unless stated; coverage = how fully this chapter treats it.

1. **iv-idea** - Instrumental variables: idea, Wald estimator, reduced form and first stage.
   - Kind: method. Coverage: full (the chapter's centre). Pages: 1-17.
   - Prerequisites: `shared:ols-regression`, `shared:covariance-correlation`, `emf:correlation-vs-causation`.
2. **iv-relevance-exclusion** - Relevance, independence and exclusion; why exclusion is untestable; how to judge an instrument.
   - Kind: assumptions / research design. Coverage: full. Pages: 4-7, 12-13, 18-22, 33-35, 67-69, 76.
   - Prerequisites: `iv-idea`, `emf:random-assignment`.
3. **iv-2sls** - Two stage least squares and its link to the Wald estimator; OLS bias formula.
   - Kind: method. Coverage: full (derivation is beyond the course; keep the statement "2SLS = Wald with one instrument and no covariates" and the fitted-value intuition). Pages: 8-17.
   - Prerequisites: `iv-idea`, `shared:ols-regression`.
4. **iv-weak-instruments** - Weak instruments: bias toward OLS, first-stage F, effective F, Anderson-Rubin intervals, many instruments.
   - Kind: diagnostic. Coverage: full. Pages: 17-28 (and 51-52 for many judge instruments, JIVE).
   - Prerequisites: `iv-2sls`, `iv-relevance-exclusion`.
5. **iv-late-compliers** - Heterogeneous effects: potential treatment status, LATE, compliers/always/never/defiers, monotonicity, SUTVA; what IV does and does not identify.
   - Kind: concept. Coverage: full (statement of assumptions and interpretation; formal proof not in chapter). Pages: 28-39, 40-44 (ITT vs LATE), 65-66.
   - Prerequisites: `iv-relevance-exclusion`, `emf:counterfactual`.
6. **iv-judge-designs** - Judge fixed effects / leniency designs: three ingredients, independence-exclusion-monotonicity concerns, JIVE.
   - Kind: research design. Coverage: moderate (Stevenson replication code not needed). Pages: 44-54.
   - Prerequisites: `iv-late-compliers`, `iv-weak-instruments`, `emf:random-assignment`.
7. **iv-shift-share** - Bartik (shift-share) instruments.
   - Kind: research design. Coverage: moderate-light. Pages: 54-57.
   - Prerequisites: `iv-relevance-exclusion`, `iv-2sls`.
8. **iv-rct-noncompliance** (optional; may merge into iv-late-compliers): ITT vs LATE with partial take-up, Oregon Medicaid; method/design; moderate; p.40-44; prerequisites `iv-late-compliers`, `emf:rct`.

Not proposed as separate concepts (single-use, light): fuzzy RDD (p.57-60), demand elasticity (p.60-66, use only as an example inside iv-idea and iv-late-compliers), presentation of IV results (fold into iv-relevance-exclusion check ideas).

## Lesson plan

### iv-idea
- **Adds:** the strangeness principle and the three vivid examples (same-sex siblings; jury duty; Ramsay as counterexample, fictional stories); DAG Z -> D -> Y with unobserved A; OLS bias term $\gamma C(A,D)/V(D)$; Wald ratio $C(Y,Z)/C(D,Z)$ = reduced form / first stage; intuition "scale the effect of Z on Y by how much Z moves D".
- **Common mistakes:** treating the reduced form as the causal effect of D; thinking a strong first stage proves validity; saying the instrument must be "uncorrelated with Y" (it is correlated with Y through D; it must have no direct path); swapping numerator and denominator.
- **Worked question (fictional):** A scheme randomly gives coupons for a job-training course. Coupon holders earn on average 1,000 more per month than non-holders; 50% of coupon holders enrol and 0% of non-holders do. Compute the Wald estimate (reduced form 1,000 / first stage 0.5 = 2,000) and say what would change if the first stage were 0.25 (4,000). Ask: why can we not just compare enrollees with non-enrollees?

### iv-relevance-exclusion
- **Adds:** exclusion (no direct path Z to Y) vs independence (Z unrelated to confounders / "as good as random") vs relevance (nonzero first stage, the only testable one, p.35); Ramsay and draft/schooling examples of exclusion failure; Cunningham's rule: independence means physical randomization, exogeneity is a loophole; narrative and institutional evidence; talk to people; falsification (A-K college graduation, drug prices); "up to five assumptions".
- **Common mistakes:** believing randomness of the instrument implies exclusion (p.34: it does not); believing exclusion is testable by regression of Y on Z (that is just the reduced form, which also contains the true effect); believing a significant first stage supports exclusion.
- **Worked question (fictional):** Proposed instrument for years of schooling: distance to the nearest university. Name one reason independence might fail (families who value education live near universities) and one reason exclusion might fail (local labour markets near universities pay more regardless of own schooling); which of the two is a confounding story and which a direct-effect story.

### iv-2sls
- **Adds:** model (7.10), fitted values $\hat D$, $\hat\delta_{2SLS}=C(\hat D,Y)/V(\hat D)$; numerically identical to Wald (Table 7.1: 0.1880626 four ways); reasoning that the second stage uses only the part of D predicted by Z. Cunningham advises to show reduced form and first stage graphs even when estimating 2SLS (p.20-21).
- **Common mistakes:** thinking 2SLS differs from Wald in the one-instrument case; forgetting standard errors from the manual second stage are wrong (not in chapter, do not teach as chapter content); including a covariate in one stage and not the other (not in the chapter; omit); using the fitted values and then interpreting the second-stage R-squared.
- **Worked question (fictional):** First-stage regression of schooling on instrument gives $\hat\beta=0.5$ years; reduced-form regression of log earnings on instrument gives 0.05. State the 2SLS estimate (0.05 / 0.5 = 0.10, a 10% return per year) and show that regressing log earnings on fitted schooling gives the same number.

### iv-weak-instruments
- **Adds:** A-K to BJB story (3 quarter dummies to 180 instruments, F falling 13.5, 4.8, 1.6, 2.4 and 1.9); bias formula $\approx \frac{\sigma_{\varepsilon\eta}}{\sigma_\eta^2}\frac1{F+1}$ (limit: weak gives OLS bias; strong gives zero); random-instrument simulation (F about 1); old F > 10 rule vs modern advice (effective F, F > 100 suggestion, AR intervals); weak instruments also distort inference.
- **Common mistakes:** "2SLS is always better than OLS because it is unbiased" (2SLS is consistent, biased in finite samples toward OLS when weak); "more instruments give more precision, so always add them"; "if the second-stage estimate looks sensible the instrument is fine" (simulation shows it can look sensible with random numbers); "F > 10 is enough".
- **Worked question (fictional):** Two IV studies estimate the same effect: A has F = 80, B has F = 2, B's 2SLS estimate is 0.09 with tiny standard error, OLS is 0.10. Which is more credible and why (B's estimate is pulled toward OLS and its standard error cannot be trusted); what interval would you ask B to report (Anderson-Rubin).

### iv-late-compliers
- **Adds:** potential treatment status $D_i^1,D_i^0$; five assumptions with the draft lottery; LATE formula (reduced form divided by first stage, equal to average effect for compliers); four-way table; defiers ruled out by monotonicity; ATE vs LATE and external validity (p.36-37); applications of the interpretation to Card (compliers liquidity constrained, higher returns, p.39) and Graddy (local elasticity, p.65-66); ITT vs LATE (Oregon, p.42-43).
- **Common mistakes:** reading IV as the ATE; thinking you can identify who the compliers are (you cannot observe both $D^1$ and $D^0$); confusing compliers with "people who comply with the instrument by choice" in general; thinking monotonicity means the effect of treatment is the same sign; confusing independence with exclusion.
- **Worked question (fictional):** In a scheme that offers a subsidised course to a random half of applicants, 20% of everyone would take the course whatever the offer, 30% take it only if offered, 50% never take it. State the shares of always-takers, compliers, never-takers, the first stage (0.30), and, if offered applicants earn 600 more on average, the LATE (600/0.30 = 2,000). For whom?

### iv-judge-designs
- **Adds:** three ingredients; 34% vs almost 60% judge variation; monotonicity as the hard assumption (lenient judge except for some defendants); exclusion risk through plea bargaining; independence risk through judge shopping; use original assignment; balance tests; many weak instruments and JIVE; Stevenson numbers (13%, 42%, 41%; Table 7.12 OLS near zero, IV 15-21%).
- **Common mistakes:** thinking random judge assignment guarantees all assumptions; treating "judge strictness" as one valid instrument for everyone.
- **Worked question (fictional):** Defendants are randomly assigned to judge L (imprisons 30%) or judge S (imprisons 60%). Average later earnings are 1,500 per year higher under L. First stage = 0.30; reduced form = +1,500 (L minus S); effect of imprisonment on compliers = -1,500 / 0.30 = -5,000 per year. Name one monotonicity violation (S is lenient on some offence types).

### iv-shift-share
- **Adds:** instrument formula $B_{l,t}=\sum_k z_{l,k,t_0}m_{k,t}$ (initial share times national shift); two perspectives (exogenous shares vs exogenous shocks); concerns (about 400 industries, Rotemberg weights, pre-trend placebos).
- **Common mistakes:** thinking both shares and shifts must be exogenous; using contemporaneous shares.
- **Worked question (fictional):** Region 1 has 80% of its immigrants from country A and 20% from B; region 2 has 20% and 80%. National inflow grows 10 percent from A and 0 percent from B. Compute B for each region (8 and 2 percentage points) and say which is the "share" part and which the "shift".

### iv-rct-noncompliance (if kept)
Use Oregon: LATE = ITT / first stage (Table 7.7 first stage 0.256 to 0.290; Table 7.9 ITT 9.9% vs LATE 33.9%). Mistake: comparing takers with non-takers.

## Unclear

- **Fish elasticity inconsistency:** p.64 text says "A 10% increase in the price causes quantity to decrease by 9.6%", but Table 7.14 (p.64) gives 2SLS -1.119 and p.65-66 say 11.1%. Use -1.119 (AR interval [-2.186, -0.394]); OLS is -0.563.
- **Table 7.2 typo:** total schooling 1930-39, column II printed "-0.86" (p.21); probably -0.086, unconfirmed.
- **Table 7.15 text:** p.75 first-stage "fell by [x] log points" and "Both are elastic (i.e., ...)" lost their numbers/symbols in extraction; table shows -0.0005 (0.0001).
- **Table 7.12:** text extract lost the first OLS value; the PNG (p.53) shows -0.001, 0.029, 0.151, 0.186, 0.162, 0.212.
- **Quote 3 (p.4) and 7 (p.24)** use ellipses; check wording before quoting in a lesson.
- **Page numbering:** no printed page numbers exist (web chapter); the Assignment 2 reading list may cite web sections (7.1-7.9) instead of pages. Section numbers: 7.1 p.1, 7.2 p.8, 7.3 p.13, 7.4 p.17, 7.5 p.28, 7.6 p.37, 7.7 p.40, 7.8 p.67, 7.9 p.76.
- Cunningham separates "exclusion" and "independence"; other sources bundle them. Monotonicity, SUTVA and defiers appear on p.32-36 and footnotes 12, 14-17.
- Chapter does not discuss: overidentification test mechanics, Hausman test, the continuous-instrument LATE weights, or the 2SLS standard-error fix. Do not attribute these to the chapter.
