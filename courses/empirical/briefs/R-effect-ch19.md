# Reading brief: Huntington-Klein, The Effect, ch.19 Instrumental Variables

- Reference: Huntington-Klein, N., *The Effect* (2nd ed.), ch.19 "Instrumental Variables" (web edition).
- File: `readings/W4 Huntington-Klein - The Effect, Ch19 Instrumental Variables.pdf`, 41 PDF pages, sha256 ce6b4d1d...a4ec.
- Page note: the PDF is a web print with no printed page numbers. All cites are PDF pages (p.N = page-0NN). Superscript footnote numbers and repeated "19.1", "R Code", "Stata Code" tokens in the extraction are noise. Page 6 is image only (Figure 19.2). Pages 19, 20, 22 hold code, skippable for the exam.
- Course fit: no derivations, intuition and research design. Notation in this chapter: Z instrument, X treatment/endogenous variable, Y outcome, W controls, epsilon second-stage error.

## Page map

| PDF pages | Content |
|---|---|
| 1-5 | 19.1.1 Isolating variation: mold analogy, IV mimics randomization, five-step recipe, binary-instrument Figure 19.2 |
| 6 | Figure 19.2 (image) |
| 7-9 | 19.1.2 Relevance (ratio Cov(Z,Y)/Cov(Z,X), weak instrument) and validity (path analysis of Figure 19.3) |
| 10-12 | Why validity is hard: Acemoglu-Johnson, rainfall, what a good instrument looks like |
| 12-13 | Imperfect compliance, intent-to-treat vs IV |
| 13-14 | 19.1.3 Canonical designs (judge assignment, draft, compulsory schooling, Bartik, others) |
| 15-16 | 19.2.1 2SLS equations, ratio intuition, pros and cons |
| 17-18 | GMM, moment conditions, overidentification, 2SLS vs GMM |
| 18-22 | Worked example Cai, De Janvry, Sadoulet (2015); code; Table 19.1 |
| 23-27 | 19.2.2 LATE weights, compliers, defiers, monotonicity, Angrist-Evans |
| 27-29 | 19.2.3 Weak instruments, first-stage F, Stock-Yogo, pre-testing critique |
| 30-32 | Testing validity: instrument-as-control, Durbin-Wu-Hausman, Sargan/Hansen |
| 33-34 | 19.3.1 Anderson-Rubin, valid t-ratio, LIML, Fuller |
| 35 | 19.3.2 Beyond LATE |
| 36-38 | 19.3.3 Nonlinear IV (forbidden regression, control function, bivariate probit) |
| 39-41 | 19.3.4 Partial identification, many instruments, LASSO |

## Content by section

### Isolating variation (p.1-2)
- Two ways to build a statue: chip marble (close back doors with controls) vs pour into a mold. IV is the mold (p.1-2).
- Randomized experiment: assignment is random so treatment variation has no back doors. IV "mimic[s] a randomized experiment, but using statistics and opportune settings" (p.2).
- Setup: Treatment -> Outcome with back door Treatment <- Annoyance -> Outcome; Annoyance cannot be fully controlled. Randomization (Z) is a new source of variation unrelated to Annoyance (Figure 19.1, p.2).
- IV "does not remove the requirement to identify an effect by closing back doors. But it does move the requirement": instead of closing back doors between X and Y, close back doors between Z and Y, plus any front door from Z to Y not passing through X (p.3).

### The IV idea: five steps (p.3-5)
1. Use the instrument to explain the treatment. 2. Remove the part of treatment not explained by the instrument. 3. Use the instrument to explain the outcome. 4. Remove the part of outcome not explained by the instrument. 5. Relate the instrument-explained part of outcome to the instrument-explained part of treatment (p.3-4).
- "Opposite of controlling": controlling for W removes the explained parts; IV with Z keeps the explained parts and removes the unexplained (p.4).
- Binary-Z walkthrough (Figure 19.2, p.4-5): (a) raw X-Y scatter slight positive; (b)-(c) replace X by mean of X within Z group; (d)-(e) same for Y; (f) only two points left (Z=0, Z=1), slope of the line through them is the IV estimate. The slope is negative, unlike the positive raw relationship in (a); the author generated the data and the true effect is negative (p.4-5).

### Relevance (p.7-8)
- Two assumptions: relevance and validity (p.7).
- Relevance: Z must explain X. Basic IV gives $\frac{\mathrm{Cov}(Z,Y)}{\mathrm{Cov}(Z,X)}$ (p.7). If $\mathrm{Cov}(Z,X)=0$ this is $\mathrm{Cov}(Z,Y)/0$, undefined.
- Weak instrument: $\mathrm{Cov}(Z,X)$ small rather than zero; the estimate "jumps around" from sample to sample (p.7). Numbers: baseline 1 varying .95 to 1.05 changes the estimate by about 10%; baseline varying .01 to .11 changes it by as much as 1100% (p.7).
- Relevance "is one of the few assumptions ... we can really confidently check": look at the Z-X relationship (p.8).

### Validity / exogeneity and the causal-diagram view (p.8-9)
- Validity: the instrument has no open back doors of its own; any path between Z and Y must pass through X or be closed (p.8). (The chapter says "validity"; the exclusion restriction idea is expressed as "no way to get from Z to Y except through X", p.9. The words "exclusion restriction" do not appear in the text.)
- Figure 19.3 path list (p.9, verified on image): Z->X->Y; Z->X<-D->Y; Z<-C->X->Y; Z<-C->X<-D->Y; Z<-B->Y; Z->A->Y.
  - First four contain X: fine. Open Z<-C->X only blocks identifying Z->X, which does not matter.
  - D (the endogeneity source that forced IV) is fine: "Once we isolate the variation in X driven by Z, any other arrow leading to X basically doesn't matter anymore."
  - Z<-B->Y (ordinary back door) and Z->A->Y (second route from Z to Y) are problems; both must be closed, e.g. control for A and B (p.9).
  - Why Z->A->Y matters: the Z-driven variation in X is also related to A, so Y-on-that-variation mixes X's effect and A's effect (p.9).

### Why validity is hard, examples (p.10-12)
- Validity cannot be proven with data; justification rests on belief in the causal diagram (p.11).
- 1970s-80s: parental education as an instrument for own education. Now seminars are full of validity worries (p.10).
- Acemoglu and Johnson (2007): timing of new medical technology (e.g. vaccines) as instrument for a country's health (mortality from certain diseases); finds a negative effect of health on growth (p.10). Bloom, Canning, Fink (2014): healthier initial populations gain less from new technology, so effectiveness relates to preexisting health and economic factors, a back door; adding a control for preexisting factors turns the negative effect positive (p.10-11).
- Rainfall as instrument. Miguel, Satyanath, Sergenti (2004): rainfall as instrument for income growth in African countries, effect on civil conflict: "a negative change in income growth of five percentage points raises the chances of civil war by 50% in the following year" (p.11). Sarsons (2015), India: rainfall-conflict relationship is similar in dam-irrigated areas (rain barely affects income) and non-dam areas, so rainfall affects conflict through another channel (migration, spillovers, rain making rioting difficult) (p.11).
- Good instruments: real randomization (or Mendelian randomization), or something "you would never think to include in a model of the outcome variable" (p.12). Example: Goldhaber, Grout, Huntington-Klein (2017): teacher-hiring scores added up by hand, addition errors affected progression in hiring (p.12).
- Imperfect compliance (p.12-13): analysing a randomized medication trial as is gives the intent-to-treat estimate, the effect of assigning medication, which understates the effect of taking it. Use random assignment as instrument for taking it to get the effect of treatment.
- IV also used in regression discontinuity (chapter 20) (p.13).

### Canonical designs (p.13-14)
- Judge assignment (Aizer and Doyle Jr 2015): JudgeHarshness instruments Punishment, using the judge's prior rulings (p.13).
- Military draft for service (Angrist 1990); compulsory schooling age for years of education (Angrist and Krueger 1991); Bartik shift-share (Bartik 1991; Goldsmith-Pinkham, Sorkin, Swift 2020): national industry trends times local industry mix as instrument for local economic activity (Ice Cream Town / Popcorn Town) (p.14).
- Others listed: immigrant settlement locations, birth of twins for number of children, housing supply elasticity for housing prices, natural disasters (p.14). Later in chapter: wind direction for pollution, first two children same sex for a third, Mendelian randomization (p.14). Housing supply elasticity and Bartik are the closest to finance and economics uses; no asset-pricing or corporate-finance example appears in this chapter.

### Two-stage least squares (p.15-16)
- 2SLS: first stage predicts treatment from instrument and controls; second stage predicts outcome from predicted treatment and controls (p.15).
- First stage: $X = \gamma_0 + \gamma_1 Z + \gamma_2 W + \nu$ (19.1, p.15).
- Second stage: $Y = \beta_0 + \beta_1 \hat{X} + \beta_2 W + \varepsilon$ (19.2, p.15), where $\hat X$ are the fitted values from the first equation. Controls go in both stages (p.15).
- Doing it by hand gives wrong standard errors; a correction is needed because $\hat X$ is estimated (p.16).
- Ratio view: "2SLS produces a ratio of effects, dividing the effect of Z on Y by the effect of Z on X" (p.16). This is the Wald / ratio estimator idea: $\frac{\mathrm{Cov}(Z,Y)}{\mathrm{Cov}(Z,X)}$ (p.7). With binary Z it is the slope between the two group points in Figure 19.2 (p.4-5). The chapter does not use the name "Wald".
- Pros: easy, flexible with more instruments, easy to understand. Cons: poor in small samples (Z is nonzero-related to the error by chance, causing bias); poor with heteroskedastic errors (p.16).

### GMM and overidentification (p.17-18)
- GMM: pick estimates that make moment conditions true on average. IV moment: $\mathrm{Cov}(Z,\varepsilon)=0$, giving $\beta_1 = \sum (ZY)/\sum(ZX)$ (p.17; image verified). Same answer as 2SLS with one instrument.
- Overidentified = more instruments than endogenous variables; then 2SLS and GMM diverge, GMM more precise under heteroskedasticity (p.17-18).
- Out of scope for exam likely: GMM mechanics, LIML, panel IV, code.

### Finance/economics-style worked example (p.18-21)
- Cai, De Janvry, Sadoulet (2015) "Social Networks and the Decision to Insure": farmers in rural China randomized into two rounds of insurance information sessions. Question: does your friends buying insurance make you more likely to buy? X = FriendsPurchaseBehavior, Y = YourPurchaseBehavior, among people in second-round sessions, using friends in first-round sessions (p.18).
- Back doors: regional preference differences; friends with similar preferences (p.18).
- Instrument FirstRoundDefault: binary, whether friends were randomly assigned to "default buy" or "default no buy" sessions. Same information and options, different defaults (p.19). "People follow defaults!"
- Relevance: default-buy sessions were twelve percentage points more likely to buy (p.19). Validity: randomized (p.19).
- Table 19.1 (p.20-21): first stage coefficient 0.118 (se 0.034), significant, "11.8 percentage point increase"; second stage 0.791 (se 0.273), N = 1378; first stage R2 0.469, second stage R2 0.127; standard errors clustered by address. Interpretation: "A one-unit increase in the rate at which your friends buy insurance ... increases your chances of buying insurance by .791" (p.21).

### LATE, compliers, monotonicity, heterogeneous effects (p.23-27)
- IV gives a local average treatment effect: individual effects weighted by responsiveness to the instrument. With one instrument, the weight is each person's first-stage effect (p.23).
- Example (p.23, Table 19.2): ads encouraging exercise; Jakeila: ads add 0.50 exercise hours, effect of exercise hours on blood pressure -2; Kyle: 0.25, -8; Li: 0.00, -10.
- LATE: $\frac{.5\times(-2)+.25\times(-8)+0\times(-10)}{.5+.25+0}=\frac{-1+-2}{.75}=-4$ (19.3, p.24). ATE: $((-2)+(-8)+(-10))/3=-6.67$ (p.24).
- Takeaway: 2SLS gives different answers for different instruments; Li, unaffected, gets weight 0 (p.24). With several instruments the weights are a mix, and weights depend on the estimator (p.24-25).
- Groups (p.25): compliers (instrument moves treatment in the expected direction; Jakeila, Kyle), always-takers/never-takers (unaffected; Li), defiers (opposite direction). If all compliers respond to the same degree, 2SLS gives the average treatment effect among compliers (p.25).
- Monotonicity = no defiers; third key assumption beside relevance and validity, but gets less attention (p.26).
- Defier example: add Macy, who exercises .25 hours less after ads; weight -.25; effect of exercise -8 for her. LATE: $\frac{(.5\times(-2)+.25\times(-8)+0\times(-10)+-.25\times(-4))}{(.5+.25+0+-.25)}=\frac{-1+-2+2}{.5}=-2$ (19.4, p.26, image verified; see Unclear). Her negative weight makes it "not really [a] weighted average any more"; adding someone with a stronger effect made the estimate shrink (p.26).
- Angrist and Evans (1998): first two children same sex as instrument for a third child. Defiers (parents "terrified by the possibility of three kids of the same gender") would break monotonicity (p.26-27).

### First-stage F and weak instruments (p.27-29)
- Weak instrument: valid and relevant but predicts treatment only a little; near divide-by-zero, estimate "balloons", sampling variation huge (p.27).
- Test: regress X on controls and instruments, joint F-test on the instruments, read the first-stage F (p.27-28). Significance alone is not enough: worry is that the relationship is small (p.28).
- Why bias: in a sample the instrument has a chance nonzero relationship with the error, worse the weaker the instrument (p.28).
- Stock and Yogo (2005): bias of IV relative to OLS. One treatment and three instruments: F above 13.91 reduces IV bias to under 5% of OLS bias, above 9.08 to under 10%. Four instruments: 16.85 or 10.27 (p.28-29).
- Pre-testing critique: dropping low-F projects means published results mix strong instruments and weak ones that got a lucky large F, raising the share of biased published results (p.29). Lee et al. (2022): confidence intervals slightly wrong up to F of 104.7; Keane and Neal (2022): sometimes at least 50 needed (p.29).

### Testing validity and overidentification (p.30-32)
- Validity means Z unrelated to the second-stage error epsilon. Epsilon is unobserved; residuals are poor stand-ins if the model is biased (p.30).
- A common bad test: $Y=\beta_0+\beta_1 X+\beta_2 Z+\varepsilon$ (19.5, p.30) and check whether $\hat\beta_2\neq 0$. It "doesn't actually tell you anything": collider bias, because Z and epsilon both cause X and controlling for X relates them (p.30-31).
- Durbin-Wu-Hausman: compare a precise model that may be inconsistent with a less precise consistent one. Uses: OLS vs IV (different results mean X has open back doors); two IV models in an overidentification test (all instruments vs only trusted ones) (p.31). Sargan test (2SLS residuals vs instruments); Hansen test for GMM (p.31).
- Author's caveats: failing to reject validity does not show validity (power, sampling variation); better used to disappoint yourself about an instrument you were sure of (p.32). With multiple instruments each gives a different LATE, so differing estimates do not necessarily mean invalid instruments (Parente and Silva 2012) (p.32).

### Fixes for weak instruments, beyond (p.33-41)
- Anderson-Rubin confidence intervals valid even if the instrument is weak; do not fix weakness but report it honestly; with one instrument and one treatment report them regardless (p.33). Valid t-ratio inference (Lee et al. 2022) (p.34).
- LIML scales down the prediction with $\kappa$; $\kappa=1$ is 2SLS, $\kappa<1$ brings back some of the OLS variable; Fuller: $\kappa=\hat\kappa-\alpha/(N-N_I)$, $\alpha=4$ minimizes mean squared error (p.34, image verified). Less bias, maybe worse precision.
- Beyond LATE (p.35): Heckman-Vytlacil (continuous instruments), correlated random effects with 2SLS. Nonlinear IV (p.36-38): "forbidden regression" (probit first stage, plug fitted values into second stage) fails because fitted values do not inherit Z's unrelatedness to epsilon; linear probability model with 2SLS is acceptable but has LPM drawbacks; Wooldridge: use probit fitted values as the instrument; control function for binary outcomes; bivariate probit when both binary.
- Small validity violations (p.39-41): partial identification range (Conley, Hansen, Rossi 2012; Nevo and Rosen 2012; Flores and Flores-Lagunes 2013); many instruments, LASSO to spot invalid ones (Windmeijer et al. 2019), Kolesar et al. (2015). Skippable for the exam.

## Key passages

1. "Research designs based on closing back doors and removing undesirable variation are sort of like the former. Instrumental variables designs are like the latter." (p.1)
2. "Instrumental variables designs seize directly on the concept of randomized controlled experiments, and are in effect an attempt to mimic a randomized experiment" (p.2)
3. "An instrumental variables design does not remove the requirement to identify an effect by closing back doors. But it does move the requirement, hopefully to something easier!" (p.3)
4. "This is, in effect, the opposite of controlling for a variable." (p.4)
5. "For instrumental variables (IVs) to work, we must satisfy two assumptions: relevance of the instrument, and validity of the instrument." (p.7)
6. "Validity is, in effect, the assumption that the instrument Z is a variable that has no open back doors of its own." (p.8)
7. "You can't use data to prove that your instrument is valid" (p.11)
8. "2SLS produces a ratio of effects, dividing the effect of Z on Y by the effect of Z on X." (p.16)
9. "we are looking at a local average treatment effect, where the individual treatment effects are weighted by how responsive that individual observation is to the instrument." (p.23)
10. "if all of the compliers are affected by the instrument to the same degree, then 2SLS gives the average treatment effect... among compliers." (p.25)
11. "Checking if the instrument is statistically significant is not nearly enough - we aren't just concerned that the relationship is zero, we're concerned that it's small." (p.28)
12. "Why not? Collider bias!" (on adding the instrument to the second stage) (p.31)

## Worked numbers

- Weak instrument sensitivity: Cov(Z,X) on average 1, ranging .95 to 1.05, changes estimate maybe 10%; ranging .01 to .11 changes it by as much as 1100% (p.7).
- Miguel et al.: five percentage point fall in income growth raises civil war chances by 50% next year (p.11).
- Cai et al.: default-buy sessions twelve percentage points more likely to buy (p.19). Table 19.1: first stage 0.118 (0.034)***; second stage 0.791 (0.273)***; N 1378; R2 0.469 and 0.127; adj R2 0.448 and 0.092; RMSE 0.18 and 0.47; clustered by address (p.21).
- Table 19.2 (p.23): Jakeila (0.50, -2), Kyle (0.25, -8), Li (0.00, -10), columns "Effect of Ads on Exercise Hours", "Effect of Exercise Hours on Blood Pressure".
- LATE = $\frac{.5(-2)+.25(-8)+0(-10)}{.5+.25+0}=\frac{-3}{.75}=-4$; ATE = $-6.67$ (p.24).
- With Macy (weight -.25): printed result -2 (p.26).
- Stock-Yogo (p.29): one endogenous variable, three instruments: 13.91 (5% of OLS bias), 9.08 (10%); four instruments: 16.85, 10.27.
- Lee et al.: F of 104.7; Keane and Neal: at least 50 (p.29).
- Fuller alpha = 4 (p.34).

## Proposed concepts

| slug | title | kind | coverage | PDF pages | prerequisites |
|---|---|---|---|---|---|
| iv-idea | The IV idea: isolating as-good-as-random variation | mechanism | core | 1-5 | emf:correlation-vs-causation, emf:random-assignment, emf:rct |
| iv-relevance-exclusion | Relevance and validity (exclusion restriction) | definition | core | 7-12, 30-32 | iv-idea, shared:covariance-correlation |
| iv-2sls | Two-stage least squares and the ratio estimator | method | core | 15-16, 18-21 | iv-idea, shared:ols-regression |
| iv-weak-instruments | Weak instruments and the first-stage F | mechanism | core | 7, 27-29 | iv-2sls, iv-relevance-exclusion |
| iv-late-compliers | LATE, compliers and monotonicity | model | core | 23-27 | iv-2sls, emf:counterfactual |
| iv-imperfect-compliance | IV in experiments with imperfect compliance (ITT vs treatment effect) | calculation | supporting | 12-13 | iv-idea, emf:rct |

Merge note: the Cunningham ch.7 brief may overlap on iv-idea, iv-2sls and iv-late-compliers. iv-imperfect-compliance is optional; drop if redundant. Dropped on purpose: GMM, LIML, nonlinear IV, partial identification (not exam material for a course without derivations).

## Lesson plan

### iv-idea
- Pretest: "Why can't we just control for everything when X is endogenous?" and "What does randomizing X buy you?"
- Intuition: mold vs chipping marble; the instrument picks out only the part of X that moves for a reason unrelated to the back door. Fictional numeric example: raw regression of wages Y on education X shows slope +4 (confounded by ability). A lottery Z moves education: Z=1 group averages 14 years and 58 in wages; Z=0 averages 12 years and 52. Slope between the two points = (58-52)/(14-12) = 3, below the confounded +4. Label fictional. Mirror the book's Figure 19.2 binary walk (p.4-5): group means, then a line through two points.
- Exam-style question: "State the five steps of IV and explain why it is 'the opposite of controlling for a variable'."
- Common mistakes: thinking IV removes the need to close back doors (it moves it to Z, p.3); thinking IV uses the whole X variation.
- Checks: MC on which variation is kept; draw Z->X->Y with unobserved U on X and Y.

### iv-relevance-exclusion
- Pretest: "Which of the following can be checked with data?"
- Intuition: relevance = Z moves X (checkable); validity = Z reaches Y only through X (not provable). Use the Figure 19.3 path list (p.9): back door Z<-B->Y and side route Z->A->Y both invalidate; D->X and C->Z do not. Numeric: fictional, Cov(Z,Y)=6, Cov(Z,X)=2 gives 3, but if Z also affects Y directly the 3 mixes X's effect and the direct effect.
- Exam-style question: given a small diagram, list the paths from Z to Y and say which break validity (p.9). Also: judge rainfall as instrument for income (p.11, Sarsons).
- Common mistakes: "Z must be uncorrelated with X" (reverse); believing a significant first stage shows validity; believing overidentification tests prove validity (p.32).
- Checks: classify Acemoglu-Johnson / Bloom-Canning-Fink as a validity dispute (p.10-11); explain why putting Z in the second-stage regression is not a valid test (collider, p.31).

### iv-2sls
- Pretest: "What does the second stage regress on?"
- Intuition: stage 1 gives $\hat X$, the part of X driven by Z; stage 2 regresses Y on $\hat X$; equals ratio of reduced-form effect to first-stage effect (p.16). Book numbers (p.21): first stage .118, second stage .791. Fictional no-calculator example: effect of Z on X is 0.5, effect of Z on Y is 2, IV estimate = 2/0.5 = 4. Reading Table 19.1: instrument raises friends' purchase by 11.8 points; each unit of friends' purchase raises own purchase by .791.
- Exam-style question: "Z raises X by 0.25 and Y by 1. What is the IV estimate, and what does it mean if Z raises X by 0?" (undefined, p.7).
- Common mistakes: forgetting controls in both stages; hand-run second stage standard errors are wrong (p.16); confusing first stage and reduced form.
- Checks: write equations 19.1-19.2 from words; explain why IV with Z binary is a line through two group means.

### iv-weak-instruments
- Pretest: "If Z is statistically significant in the first stage, are we safe?"
- Intuition: dividing by a small, noisy number makes the ratio swing (p.7: 10% vs 1100%). Rules of thumb from p.29: F above 13.91 / 9.08 for one X, three instruments; bias is relative to OLS. Fictional example: first-stage effect 0.1 in one sample and 0.2 in another, reduced form 1 in both, giving 10 vs 5.
- Exam-style question: "A researcher drops projects with F<10. Why does this still leave biased published results?" (p.29).
- Common mistakes: relying on significance alone (p.28); thinking weak means invalid (it is valid but predicts little); believing a weak instrument is fine because bias goes toward zero (the chapter says bias relative to OLS).
- Checks: how to test (joint F of instruments in first stage); what Anderson-Rubin intervals do (honest, not fix) (p.33).

### iv-late-compliers
- Pretest: "Whose effect does IV estimate?"
- Intuition: weights equal responsiveness. Use the book's table (p.23-24): Jakeila, Kyle, Li, LATE -4 vs ATE -6.67; Li weight 0. Monotonicity: Macy defier (p.26). Different instruments give different LATEs (p.24).
- Exam-style question: given a three-person table, compute the weighted average; say who is a complier, never-taker; state why an instrument for a third child (same-sex siblings) may violate monotonicity (p.26-27).
- Common mistakes: reading IV as ATE; thinking compliers are identifiable individuals; ignoring monotonicity.
- Checks: classify people from first-stage effects (positive / zero / negative); explain why two valid instruments can give different estimates (p.32).

### iv-imperfect-compliance
- Pretest: "In a trial where some assigned to treatment don't take it, what does comparing assigned groups estimate?"
- Intuition: intent-to-treat is diluted (p.12-13); IV with random assignment as Z gives effect of taking treatment. Fictional numbers: assigned group outcome 10 vs control 6, but only 50% of assigned take treatment (0% in control); ITT = 4; IV = 4/0.5 = 8.
- Exam-style question: compute the ratio from the numbers above and name the group it applies to (compliers).
- Common mistakes: dividing by the wrong share; calling ITT the treatment effect.
- Checks: why validity is believable here (random assignment, p.13).

## Unclear

- Equation 19.4 (p.26): the printed term is "-.25 x (-4)" but the numerator "(-1 + -2 + 2)" requires -.25 x (-8) = +2, and the text says Macy's effect is -8. The "-4" appears to be a typo; the final -2 is consistent with -8. Flag in any lesson; use the -8 reading.
- The chapter does not use the terms "exclusion restriction", "exogeneity" (as an IV assumption label) or "Wald estimator"; it uses "validity" and the ratio Cov(Z,Y)/Cov(Z,X). Lessons must map to course notation and say so.
- Chapter has no asset-pricing or corporate-finance example; the finance-flavored example is insurance take-up (Cai et al.) and macro-development studies. Check Assignment 2's own context for the finance example.
- Stock-Yogo cutoffs are quoted only for one endogenous variable with three or four instruments (p.28-29); the common single-instrument rule F>10 is not stated in this chapter.
- Page 6 (Figure 19.2) is image only and was not viewed; description relies on p.4-5 prose.
- Pages 15, 17, 24, 26, 34 formulas are consistent between extraction and images checked (17, 26, 34, 9); 15, 24, 30 taken from extraction text only.
