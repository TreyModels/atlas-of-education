# ANALYTIC: when are richer pupils ahead at equal scores? (Revision 2.3)

Script `analytic_benchmark.py`; outputs `analytic_grid.csv`, `analytic_settings.csv`, `analytic_summary.json`. The phase diagram of `phase_map.py` overlays the boundary derived here.

## 1. The linear-Gaussian two-gate model

Wealth `w` (standardised log wealth, SD 1). Talent `tau`, Var(tau | w) = 1 - rho^2, with E[tau | w] = rho*w (rho = 0 means talent independent of wealth).

* Skill at 15: `S15 = tau + h*w` (h = slope of the head start on wealth).
* Zhongkao score: `zk = S15 + eps`, eps ~ N(0, sigma^2), independent of everything else.
* Skill at 18: `S18 = (1+g)*tau + (1-delta)*h*w + gamma*S15 + eta`, eta independent noise.
  * g: growth of talent after 15. delta in [0, 1]: share of the head start that fades. gamma >= 0: weight on skill already accumulated (dynamic complementarity; self-productivity).

Define the reliability of the score given wealth, `lambda = Var(tau | w) / (Var(tau | w) + sigma^2)` (with rho = 0, `lambda = Var(tau)/(Var(tau) + Var(eps))`).

## 2. Result 1: at equal score

Given w, (tau, zk) is jointly Gaussian with zk | w ~ N((rho + h) w, Var(tau | w) + sigma^2), so

    E[tau | zk, w] = rho*w + lambda * (zk - (rho + h) w),
    E[S15 | zk, w] = E[tau | zk, w] + h*w = lambda*zk + (1 - lambda)(rho + h) w.

Then

    E[S18 | zk, w] = (1+g) E[tau | zk, w] + (1-delta) h w + gamma E[S15 | zk, w].

Differentiate in w at fixed zk:

    dE[S18 | zk, w]/dw = (1+g)[rho - lambda(rho + h)] + (1-delta) h + gamma (1-lambda)(rho + h)
                       = h [ (1-delta) + gamma (1-lambda) - (1+g) lambda ]  +  rho (1-lambda)(1 + g + gamma).

With rho = 0 this is exactly the requested

    dE[S18 | zk, w]/dw = h [ (1-delta) + gamma (1-lambda) - (1+g) lambda ].

Conditional on (zk, w) the final score S18 is Gaussian with a variance that does not depend on w. Any outcome that is an increasing function of S18 (a place that goes to the top of the S18 ranking) therefore has a probability that rises with w exactly when the derivative is positive. **At equal score, richer pupils are ahead if and only if**

    (1 - delta) + gamma (1 - lambda)  >  (1 + g) lambda        (rho = 0).

Reading: three forces. (a) `(1+g) lambda h` pulls towards poorer pupils: at the same score a richer pupil's score contains more head start and less talent (the shrinkage of the score towards the group mean is `lambda h` per unit of wealth), and talent is what keeps growing. (b) `(1-delta) h` pushes towards richer pupils: the head start that survives. (c) `gamma (1-lambda) h` pushes towards richer pupils: skill at 15 compounds, and the part of S15 that the score cannot attribute to talent is the head start, in proportion to 1 - lambda. If the exam were perfectly reliable (lambda = 1) the condition becomes `1 - delta > 1 + g`, which can never hold: poorer pupils would always be level or ahead. With a noisy exam, richer pupils are ahead when little fades (delta small) or much compounds (gamma large).

A talent-wealth correlation (rho > 0), qualitatively: richer pupils have higher prior talent, and a noisy score is shrunk towards each group's own mean. At equal scores a richer pupil's expected talent therefore falls by `lambda h` but also rises by `(1-lambda) rho` relative to the rho = 0 case. The net effect is the extra term `rho (1-lambda)(1+g+gamma)`, which is positive: **a positive talent-wealth correlation pushes the sign towards richer pupils at equal scores**, and the larger the score noise (1 - lambda) and the more skill grows and compounds (g, gamma), the larger the push. (In the full model rho is TAL_WEALTH, median 0.16 in the accepted settings.) It does not enter result 2.

## 3. Result 2: at equal score and equal talent

Conditioning also on tau (and w), S15 = tau + h w is known, so zk adds no information about S15 and

    E[S18 | zk, tau, w] = (1+g) tau + (1-delta) h w + gamma (tau + h w) = (1 + g + gamma) tau + [ (1-delta) + gamma ] h w,

    dE[S18 | zk, tau, w]/dw = h [ (1-delta) + gamma ]  >=  0.

It is non-negative whenever h >= 0, delta <= 1 and gamma >= 0, and strictly positive unless the head start fades completely (delta = 1) and nothing compounds (gamma = 0). **At equal score and talent, richer pupils are ahead whenever any head start survives or compounds.** This is the model's joint ratio S* > 1 (and the `Sstar` > 1 in all 735 accepted settings). The talent-wealth correlation does not enter, because talent is held fixed.

## 4. Check 1: the formulas against a minimal linear simulator (`analytic_grid.csv`)

Simulator: n = 400,000 pupils, the equations of section 1 with eta SD 0.3 and no gates except ranking (top 20% by zk, deciles of zk inside it, rich = top 40% of w, poor = bottom 40%, outcome = top 10% of the cohort on S18 among those passing the gate; the same estimator as `sweep.rates`). Grid: h in {0.1, 0.2, 0.3}, delta in {0, 0.3, 0.6, 0.9}, g in {0.25, 0.5, 0.75}, gamma in {0, 0.25, 0.5, 0.75}, sigma in {0.25, 0.4, 0.6}, rho in {0, 0.2}: 864 cells.

* The OLS coefficient of w in S18 ~ zk + w equals the formula to within 0.001 in every cell (median error 0.0006), and the coefficient of w in S18 ~ zk + tau + w equals h[(1-delta)+gamma] to within 0.0004.
* The sign of the formula equals the sign of the simulated OLS slope in all 864 cells.
* The sign of the formula equals the sign of the simulated S - 1 in all 767 cells with |formula| > 0.02, and in 98.1% of all 864 cells (the 16 exceptions all have |formula| < 0.02, inside sampling error).
* The formula for the equal-score-and-talent slope is non-negative in every cell (minimum 0.01).
* The condition holds in 17% of the grid cells with these parameter ranges.

## 5. Check 2: the sign of S - 1 in the full model, 735 accepted settings

Each accepted setting is rerun once with `gz_v5` (fit arm, identical inputs to `draws_fit4.csv`; its `fit_S` is reproduced exactly) and mapped to the toy by a reduced form. Local pupils only, as for S.

| Mapping | delta | g | gamma | h | rho | lambda |
|---|---|---|---|---|---|---|
| Literal (spec) | DECAY | GROW | GROW*DYN_COMP | HOME | 0 | V/(V+NOISE^2) |
| Reduced form, rho = 0 | wealth-weighted fade of the head start | GROW(1-DYN_COMP) | GROW*DYN_COMP*SD(tal)/SD(S15) | realised wealth slope of the head start | 0 | V/(V+NOISE^2) |
| Reduced form, with rho | same | same | same | same | realised slope of tal on log wealth | same |

V is the residual variance of skill at 15 given wealth in the run. The wealth-weighted fade is `(HOME * DECAY_HOME * (1 - HOME_HS * f) + h_other * DECAY)/h`, where `h_other` is the wealth slope of the teacher and pre-gate tutoring part of the head start and `f = BOARD_SHARE*BOARD_HOME + 1 - BOARD_SHARE`: the share of the head start that fades after the continuing home input of the model. The exact growth terms are GROW*(1-DYN_COMP)*tal + GROW*DYN_COMP*z15, with z15 the standardised skill at 15, which is why the toy g and gamma differ from the literal ones.

Share of the 735 settings where the sign of the analytic derivative equals the sign of S - 1 of the full model (Spearman correlation of the derivative with log S in brackets):

| Mapping | Full model | Full model without tutoring (notut arm) | Without tutoring, full-time study and routes | Also without school effects, quotas and hukou |
|---|---|---|---|---|
| Literal | 35.5% (0.54) | 35.9% | 60.0% | 58.6% |
| Reduced form, rho = 0 | 42.6% | 43.0% | 67.1% | 65.7% |
| Reduced form, with rho | **59.2%** (0.86) | 59.6% | **83.4%** | 81.8% |

S - 1 > 0 in 64.5% of the settings; the analytic derivative with rho is positive in 23.7%.

**Why they differ.** Every mismatch is one-sided: in all 300 mismatches (reduced form with rho) the analytic condition says poorer pupils are ahead while the full model has S > 1. The derivative ranks the settings well (Spearman 0.86 with log S) but sits about 0.08 too low: adding 0.08 to it lifts the match to 87%. The missing rich-favouring terms are in the second gate. Removing modelled tutoring (both stages), full-time study and the art and Hong Kong routes lowers the share of settings with S > 1 from 64.5% to 40.0% and raises the match from 59.2% to 83.4%. The route share (ART_SHARE) is the one input with a clear correlation with mismatch (0.18): wealth-bought bonuses at the second gate give richer pupils a place at equal zhongkao score that the toy has no way to produce. Tutoring purchases act the same way (richer pupils buy more), but their learning effect is small, which is why the notut arm alone barely changes the match (59.6%). The remaining 16% in the stripped arms is concentrated where the derivative is near zero (match 48% in the lowest quartile of |derivative|, 63% in the rest): the toy is linear and Gaussian, the model has quotas, seat caps by hukou, banded classes, a re-banding step, rank-based exam gates and non-Gaussian tails, and S is a ratio of top-tail rates for groups defined by wealth quantiles rather than by a slope. Setting aside schools, quotas and hukou (last column) does not raise the match further, so these gates are not the main source. The literal mapping does worse (35.5%) because it leaves out the talent-wealth correlation and overstates the fade (the wealth-weighted fade is 0.65 of DECAY in the median setting, because the home part fades slowly and continuing input restores some of it).

Result 2 holds in the model: the derivative `h[(1-delta)+gamma]` is non-negative in all 735 settings, and S* > 1 in all 735.

## 6. Central values used for the boundary in `fitted-figure-4-phase.png`

Median over the 735 settings: h = 0.267, lambda = 0.884, rho = 0.160, SD(tal)/SD(S15) = 0.89, GROW = 0.494, delta_eff = 0.645 * DECAY (through-origin fit across settings). The dashed line is `DYN_COMP` at which the derivative with rho is zero (linear in DYN_COMP with these values): at DECAY = 0 it is 0.45 and it reaches 1 at DECAY = 0.41. It lies above and to the left of the smoothed S = 1 line of the simulation, as the one-sided bias of the previous paragraph implies.
