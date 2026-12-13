# F14r results: can performance-based tutoring demand rescue large tutoring effects? (13 Dec 2026)

**Setup.** Spec `SPEC_F14R.md` (Amendment 1), frozen on the Bridge before the run. 342 frozen settings × 6 pre-exam
effects × 12-21 demand rules, 33,858 runs on AutoDL 745, NumPy 2.5.5.

**Gates: all pass.**

| Gate | Result |
|---|---|
| Frozen metrics reproduced | 342/342 |
| Expected take-up held | 33,858/33,858 |
| No-selection rows equal F14-B on all 58 shared columns | 2,052/2,052 |

**Fit measure.** The class-rank fit to CFPS 2022 is the two-contrast loss from SPEC_F14 §A; lower is better. The
"profiled" loss is the best fit over demand rules at a given effect size. All figures are medians over the 342 settings.

| Pre-exam effect (SD) | Best fit, any linear rule (optimistic) | Same, families can't foresee exam luck | Best fit, push-ahead only (no remedial) | Gap at best fit (pp) | Pre-exam regression bias at best fit |
|---|---|---|---|---|---|
| 0 | 2.5 | 2.4 | 2.5 | 25.1 | 0.00 |
| 0.15 | 3.1 | — | 3.7 | 26.2 | −0.15 |
| 0.30 | 3.0 | — | 7.3 | 27.0 | −0.17 |
| 0.60 | 3.1 (rule −0.75) | 3.1 | 19.3 | 27.8 | −0.43 |
| 1.00 | 4.8 (71% at the most remedial rule) | 6.4 | 38.9 | 27.4 | −0.64 |
| 1.50 | 14.5 (99% at the most remedial rule) | — | 61.8 | 27.5 | −0.68 |

The rule values in brackets are the median best demand rule; −1 is the most remedial allowed.

**Bottom suppression** (the weakest pupils buy less, everyone else flat) fits best of all at zero effect: loss 0.7. Its
fit worsens quickly as the effect grows (3.4 at 0.15; 7.3 at 0.30).

**Reading (interpretation):**

1. **Remedial buying rescues effects up to about 0.6 SD.** If weaker pupils buy more tutoring, the CFPS class-rank
   pattern is consistent with effects up to about 0.6 SD. It is not consistent with 1.5 SD. At 1.0 SD the fit needs the
   most remedial rule allowed, and it fits worse than at zero effect. The F14 conclusion ("large effects don't fit")
   therefore holds above about 0.6-1.0 SD. Below that, it depends on the purchasing rule.
2. **The best fit overall is a small or zero effect with the weakest pupils buying less** (bottom suppression), which is
   the pattern Astra spotted in CFPS 2022.
3. **Remedial selection hides tutoring effects from regressions.** Where remedial buying is needed to fit, a standard
   regression of exam score on tutoring and wealth understates the true effect by 0.4-0.7 SD. A large true effect and a
   small or negative observational estimate can coexist. This is new evidence for the shadow-education paper's
   argument.
4. **The headline gap stays put:** 25-28 points under every best-fitting demand rule and effect size. Remedial rules
   also flatten the rich/poor take-up ratio (3.9 → 3.0). It stays inside the Revision 2.6 band in 72-100% of
   settings.

**Caveats:**

- Selection is on true prior performance. The main runs also let families foresee exam-day luck. With independent prior noise,
  the fit is the same at 0.6 SD (3.1). It is worse at 1.0 SD: 6.4 against 4.8, with 1.5% of settings fitting as well as
  at zero, against 9.6%.
- "Yang-sized" means 1.0-1.5 SD in this model's exam units. A written conversion of Yang's estimate into exam SD per
  episode has not yet been done (Astra and Review A both flagged this).
