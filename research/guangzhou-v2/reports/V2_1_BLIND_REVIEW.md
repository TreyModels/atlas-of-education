# v2.1 blind review (read-only, 13 Dec 2026)

Scope: `reports/V2_1_SPEC.md` (incl. "Plan for amendment 1 (PROPOSED)"), `v2_1/yang_choice.py`, `v2_1/build_gz_v61.py`,
`v2_1/run_v21.py`, `scripts/gz_v6.py`, `scripts/v2_common.py`, Yang's `policy_simulation_submission.py`,
`data_processing_submission.py` (normalisation lines only), the PDF (text extracted with pypdf), `YANG_INVENTORY.md`, the
Guangzhou income files, and the Table B8 screens. Nothing was run except arithmetic on T(.) and reading Yang's own
simulated output (`docking/results/yang_baseline.csv`, `v2_1/yang_steady_baseline.npz`). No CFPS microdata touched.

Paths below are relative to `research/guangzhou-v2/` unless stated. "PS" = `docking/yang_src/sup/policy_simulation_submission.py`.

---

## A. Fidelity of `yang_choice.py` to Yang's decision block

What is correct (checked line by line): constants (`yang_choice.py:10-16` vs PS:17-53); CES `T` (yc:29-30 vs PS:132-134);
budget, two-period consumption and CRRA (yc:62-67 vs PS:306-317); cost incl. black market (yc:61-62 vs PS:158-163);
admission logistic with renormalisation (yc:43-48 vs PS:136-144); child value `gamma*u(c + beta c')` on the
interpolated policy with endpoint clamping (yc:88-89 vs PS:337-352, np.interp clamps by default); exam uses `T(p)`,
child capital uses `T(omega p)` (yc:72,78 vs PS:319-320); rank against a damped realised reference with
`alpha_ref = 0.1` (yc:84-95 vs PS:322-324, 397-399); stopping distance = mean |sorted difference| = W1 for equal n.
`yang_steady_baseline.npz` equals `yang_baseline.csv` sorted by `hp_parent` (hp, c_t, jp verified exactly).

**1. BLOCKER – omega is misread in amendment item 5.** Yang applies omega to the *input inside the CES*:
skill = `h_inh + T(es, omega p)`, exam = `h_inh + T(es, p)` (PS:319-320, 391-395; paper note 4, p.30: "The use of ωp is
a parsimonious reduced-form representation"). The skill gain is therefore `T(omega p) - T(0)`, not
`omega x [T(p) - T(0)]`. With his parameters the carried share is ~0.50, not 0.308: p = 0.03: 0.517; p = 0.105
(his mean taker): 0.499; p = 0.20: 0.485; p = 0.60: 0.458. Plan item 5 ("only omega = 0.308 of it carries forward")
under-carries by ~40 %. Fix: carried skill gain = `[T(omega p*) - T(0)] / [T(p*) - T(0)]` x the exam gain, per
pupil, in both variants (in O this is the shape ratio; in Y it is exact). Note the repo already has a third,
different convention (`guangzhou-cfps-recal/scripts/cfps_common.py`: `OMEGA_EXAM_SHARE = 1/(1+omega) = 0.764`).
Pick the CES one and delete/flag the others.

**2. SHOULD-FIX – "converged baseline" is not converged by Yang's own criterion.** His outer loop stops when
W1(hp_parent, h_child) < 0.01 (PS:486-497), else at 10 generations. In `yang_baseline.csv` that distance is 0.048
(computed from the file). So the npz is "generation 10, his iteration cap", not a steady state. Also the policy in
the npz is the one carried into generation 11 (PS:503-509), not the one used in generation 10. Fix: relabel in
spec and in `yang_choice.py:20-25`; optionally rerun Yang with more generations (his code, unmodified, larger
`max_generations`) and check sensitivity.

**3. SHOULD-FIX – the interpolated child-consumption policy is a zig-zag.** `c_t` sorted by `hp` decreases in 48.8 %
of adjacent steps (computed from the npz) because his policy depends on income `hp x xi`, not on `hp` (PS:271,
503-509). `np.interp` on it makes the child value, and hence the argmax over 500 p values, partly driven by
sampling noise between neighbouring points. Yang has the same artefact (faithful), but v2.1 reports fine
p-distributions and selection on gains (Outputs 5), which are exactly what this noise contaminates. Fix: keep the
faithful version as primary, add a labelled deviation with a smoothed policy (binned mean or isotonic fit of c, c'
on hp) and report both for Outputs 1 and 5.

**4. SHOULD-FIX – families' information set differs from Yang's.** Yang's candidate exam is
`theta*hp + T(p)` (PS:259, 322): the family does not know the child's draw (`sigma_inh` = 0.653, t5, drawn after the
choice, PS:388-389). The port ranks `tal + jteach + kg + home + effect` (yc:75,79): the family knows the child's
ability and school exactly. This changes who tutors and inflates the ability-p correlation reported in
`run_v21.py:48`. b = 0.296 was calibrated (to ΔHL 0.588) under Yang's information set, where it absorbs that
uncertainty (paper note 5, p.30). Fix: either rank on `E[zk | family info]` with a declared ability-uncertainty
term, or state that this is a deviation and that Paper C output (5) is conditional on full ability information.

**5. NOTE – loop cap mislabelled.** Spec "cap 100 iterations (his 10 generations x 10 inner steps)": his inner loop
caps at 10 per generation and then the parent distribution and policy change (PS:249, 289, 499-509). A 100-step
inner loop at fixed parents is not his procedure. Harmless; relabel. Also he redraws the exam-day shock and track
draws every inner step (PS:388, 410); the port fixes `eps_zk`. Fine for pairing; say so.

**6. NOTE – negative and infeasible parents are carried over.** 1.9 % of the npz parents have hp < 0, 2.9 % have
income < es (all choices infeasible; argmax returns index 0 = p 0, as in Yang). Under the amendment (y = income/U)
this disappears for the budget but not if `hp` is still read from the npz (see 8).

**7. NOTE – stale spec text.** "What changes" (spec lines 18-20, 28-29) still describes the initial-distribution
mapping `hp = exp(0.05 + 0.4 z)`, jp 50/40/10 and the generation-0 policy, superseded by Correction 1. Strike it.
No build script for `yang_steady_baseline.npz` is in the repo; add one (it reproduces exactly, so this is provenance
only).

## B. Units and U

**8. BLOCKER – the plan does not define `hp` once `y = income/U`.** In Yang income and human capital are the same
object (`y = w hp xi`, w = 1, PS:271). `hp` also enters `theta*hp` in the child's expected capital (yc:78) and
the x-axis of the policy interpolation. The plan replaces `y` and drops `xi` but is silent on `hp`. If `hp` stays
`SS_HP[rank]` (national, yc:56-57) while the budget uses Guangzhou `income/U`, the parent is Guangzhou in the budget
and national in the child equation: incoherent. Fix: set `hp = income/U` (and say permanent income = hp, since xi
is dropped), and use `jp` from a declared rule (see 14).

**9. BLOCKER – U is not "the one scale that sets affordability".** With CRRA (rho 2.39) levels matter everywhere: U
moves (a) y relative to es = 0.1826 (fixed in Yang units, enters the budget, PS:306), (b) `theta*hp` and therefore
where the child sits on the national policy c(h), (c) the parent/child consumption ratio, which drives the
tutoring margin at least as much as price. Because theta = 0.189 is small and T(es,0) = 1.148 is large, the child's
h_exp barely scales with parent income while parent consumption scales 1:1, so U mainly sets the parent's
marginal utility relative to a nationally-valued child. Also the unit is *defined*, not free: Yang's money is real
2010 prices, OECD-modified equivalised, divided by the 2010 national weighted median of equivalised household
**wage** income (`data_processing_submission.py:781, 797`; paper p.8 and note 10). So U_def = scale_main x
CPI(2010 to 2026, Guangdong) x eq_size(family) x (disposable/wage adjustment). Fix: (i) compute U_def (scale_main
is one aggregate; Trey can print it by running Yang's line 791 on his machine – agents must not); (ii) either fix
U = U_def and calibrate p0 (the price wedge – a price is what a Guangzhou price difference is) to the 20 % target,
or keep calibrating U but report U/U_def per setting as an over-identification check. If calibrated U makes
Guangzhou families poorer than the national median in Yang units, the calibration is absorbing a definitional
mismatch (see 15), not affordability.

**10. SHOULD-FIX – MED_INCOME is the wrong income object for U.** 163,000 is the median of *all* Guangzhou households
(2.22 persons), nominal 2026 disposable income (`guangzhou-revision-2.5/rev25_common.py:19`;
`guangzhou-income/MODEL_CHECK.md`, which itself warns that cohort families are not the average household). Yang's
unit is per equivalent adult, real 2010, wage income. Also `income = MED_INCOME exp(INC_SIGMA logw)` with logw
including the non-hukou shift (`gz_v6.py:122-123`), so its median is not 163,000. With a calibrated U this is all
absorbed silently; with U_def it must be explicit. Fix: state the conversion chain; at minimum divide by the
family equivalence size (2 adults + 1 child under 16 = 1.8).

**11. SHOULD-FIX – support of the policy function.** HP_S spans [-2.47, 22.77]. h_exp = (theta*y + T(omega p)) x
mult is within support for moderate U, but bisection can push U to extremes: small U makes the top clamp at
c(22.77), flattening the child's marginal value and producing spurious falling take-up among the richest; large U
makes most families infeasible (y < es + cost) so they are forced to p = 0. Fix: log, per run, the share of
h_exp outside [HP_S min, max] and above the 99th percentile of HP_S, and the share infeasible at p = 0; bound the
bisection bracket so these stay under a declared ceiling.

**12. SHOULD-FIX – one U by one moment: exactly identified only if monotone, and it is a garbage collector.**
Participation is not guaranteed monotone in U (competitive ranking, infeasibility, clamping, non-converged
equilibria inside the bisection). Calibrated per setting and per variant (Y vs O must differ, since effect sizes
differ), U will co-move with PRE_EFF, NOISE, HOME etc., i.e. absorb effect-size and noise parameters as "income".
Fix: check monotonicity on a coarse U grid before bisecting; use a fixed iteration count or require convergence at
each bisection point; hold U fixed across regimes and Shapley coalitions (the plan does not say this; it must, or
pairing breaks); report the distribution of U across the 297 settings and its correlation with PRE_EFF.

## C. National vs Guangzhou labelling

**13. SHOULD-FIX – the "Guangzhou (primary)" checks and target are not Guangzhou figures.** From the Table B8 source
notes (PAPER_BASELINE_NUMBERS.md lines 335-338): target 0.20 = 19.75 % at *one* Guangzhou school plus 20.1 %
*nationally* (2025); 39.6 % = "first-tier-city senior high, 2018-19" (not Guangzhou-specific); 8-17 % variance share =
PISA B-S-J-Z (Beijing-Shanghai-Jiangsu-Zhejiang); 2.5-6.0 ratio = the CIEFR figure that `cfps_common.py` calls the
"CIEFR pre-ratio" (national survey; year not stated here). Fix: relabel each (one-school local / national 2025 /
first-tier cities / B-S-J-Z / CIEFR national), and run the U calibration at 0.15 and 0.30 (the v1 window) as well
as 0.20.

**14. SHOULD-FIX – things we do have Guangzhou data for that stay national.** (a) Parent education tiers (which
drive a_j in bm): the plan uses "his national tier at the same rank" (jp shares 50/26/24 in his gen-10 file);
Guangzhou 7th-census education attainment is public and could set tier shares by income rank. (b) Gaokao
thresholds: the plan says "no data for a Guangzhou any-college line" – Guangdong publishes 本科/专科 lines and
score-rank tables, which map directly to Yang's j = 1 (junior college) and j = 2 (bachelor+) (paper p.26).
(c) Admission rule at the zhongkao: our gate is deterministic in score; b = 0.296 is a national college-admission
smoothness. Label it as borrowed, or derive families' admission probability from our own NOISE (a probit around
the actual cutoff) as a declared variant.

**15. SHOULD-FIX – the base ensemble is still selected on national CFPS moments.** The 297 settings pass filter B,
which requires CFPS 0.678 (pre-ban any-stage), 0.375 (post-ban) and 0.265 (gradient) bands (`cfps_common.py:64-66,
113-117`; `v2_common.py:47-50`), with PRE_SHARE/BAN_RED/PRE_SLOPE ranges reset to national anchors
(`cfps_common.py:39-43`). The plan calls these "national reference only", yet every other swept input in the 297
was co-selected to fit them under imposed tutoring. Fix: say so in the spec, and report v2.1 results also on the
settings passing the local screens only (`OLD_TARGETS` + local demand, i.e. `_common`), or rescreen.

**16. NOTE – participation objects differ.** Yang's participation = positive spending **or** class participation,
children 12-18, all stages (paper p.27; inventory §6 item 5); his p is one decision for the whole of ages 12-18.
The 0.20 target is pre-zhongkao (one stage). Mapping his single decision to one stage is a declared choice; say it.

## D. Mapping into our model

**17. BLOCKER – Δ_j are college wage premia, applied to high-school tracks.** Δ1 = 0.714 (junior college) and
Δ2 = 0.974 (bachelor+) are wage-regression premia (paper Table 2, p.9; p.26). The coded port values zhongkao tracks
(vocational / academic / elite HS) with them (spec lines 30-34; yc:86). With amendment 4 adding a gaokao choice
that also uses Δ_j, the college premium is counted at both gates and the zhongkao choice ignores the subsequent
gaokao. Fix: nest the decisions. At the zhongkao, child value = Σ_track π_track x E[Σ_j P(j | track)(1 + Δ_j)],
with P(j | track) taken from our own model (e.g. the no-ban run's college outcomes by HS track), or keep one Yang
decision spanning both stages (faithful to his single p).

**18. BLOCKER – amendment 4 (gaokao choice) is under-specified and double-spends the budget.** Yang has one
decision with budget `y - es - cost(p)` (PS:306). Two decisions each against full y double-count resources; the
gaokao choice must subtract pre-gate spending (or the two choices must be one joint choice). Also unspecified: how
two tutoring inputs enter the single-argument CES `T(es, p)` and the child value; the effect size at the gaokao for
variants Y and O (sd_gk0 or POST_EFF? with eff_mult, comp_mult (COMP_INV), QF_CUT?); and how `gk0`
(`gz_v6.py:371`) removes tutoring when it is chosen. Fix: write these down before coding.

**19. BLOCKER – q2 at the gaokao mixes populations and objects.** "q1 = 0.5 within academic pupils" and "q2 = top 10 %
of cohort" are on different rank bases (q2 within academic pupils is ~1 - 0.10/acad share, ~0.85). And the
model's `uni` (top 10 % of cohort, `gz_v6.py:395`) is not "bachelor's degree or above", which Δ2 prices. Paper note
11 (p.30): q1, q2 "do not represent the population shares". With b = 0.296 the logistic is very flat (at κ = 1,
π2 = 0.58 for q2 = 0.9), so setting q to a share does not reproduce that share either at the zhongkao or the
gaokao. Fix: one rank base; map q1/q2 to Guangdong 专科/本科 lines (item 14b); report implied vs actual track
shares for both gates.

**20. SHOULD-FIX – omega and DECAY double-discount the tutoring carry-over.** v2's DECAY is "share of teacher and
tutoring head start fading by senior high" (Table B4; `gz_v6.py:291` `(1 - DECAY) * head_other`). Omega (Yang: exam
vs broad-skill gain) describes the same phenomenon. Applying the CES-implied carry (~0.5, item 1) and then DECAY
(median ~0.47) leaves ~25 % of the exam gain. Fix: choose one for the tutoring part of head_other (e.g. carry =
CES ratio and DECAY applies to teachers/kindergarten only), or show both.

**21. SHOULD-FIX – omega split touches five places, plan names one.** If the exam gain is full and skill gain is
reduced, change: `skill16` (`gz_v6.py:291`), the DYN_COMP base `z15` from `skill15` (`gz_v6.py:283-285`), the
COMP_INV `z_inv` from `skill15` (`gz_v6.py:356`), and `gk0` (`gz_v6.py:371`, which subtracts `(1 - DECAY) *
pre_term`, the full term). Banding (`band1` on `zk`) correctly keeps the full gain. Fix: list all five, with the
DYN_COMP and COMP_INV choice declared.

**22. SHOULD-FIX – replacing the term/holiday rule removes Guangzhou institutions.** Amendment 4 makes TERM_SHARE,
HOL_SHARE, INSURE, RHO_DEMAND, TAKEUP_GAIN, BOARD_LINK and POST_RED_* inert. BOARD_LINK (boarders tutor only at
weekends, BOARD_SHARE 0.846) is one of the few Guangzhou-specific features of v2 and Yang has no time constraint.
Fix: keep a boarding access wedge on the gaokao choice (a cost multiplier or a restricted grid for boarders), and
report which swept inputs become inert (they still selected the 297 settings).

**23. NOTE – zhongkao gate vs families' π.** q1 = 1 - ACAD ignores the non-hukou cap and private places
(`gz_v6.py:183-188`) and q2 = 1 - ELITE ignores that half of elite seats go by zhibiao quota per junior school with a
30 % floor (`gz_v6.py:205-214`). Families' perceived π are therefore wrong for non-hukou pupils and for strong pupils
in weak junior schools. Acceptable as a simplification; state it.

**24. NOTE – pairing.** The pre-gate imposed draw `pre = rng_jr.random(n) < pre_p` still runs before the override
(`gz_v6.py:152`; override inserted after line 177 by `build_gz_v61.py:8-15`), so the rng_jr stream is consumed
exactly as in v2 and paired comparisons with v2 hold. The amendment drops xi, so no new stream is used. The stale
v2 `pre_p` is still returned (`gz_v6.py:398`); do not use it in v2.1 metrics. Pairing across regimes holds only if
U is fixed across regimes and coalitions (item 12).

**25. NOTE – variant O anchor.** PBAR = 0.105 is Yang's *no-ban* national mean taker spend; v2's PRE_EFF was accepted
under the post-ban base. Under bm Yang's takers spend less (his bm mean p 0.030 / participation 0.334 = 0.090), so
a typical bm taker gets less than PRE_EFF. Fine if stated.

## E. Timing and regimes

**26. SHOULD-FIX – calibrating U under bm makes the ban effect an assumption.** phi = 3.5 and a_j are "scenario
values" (paper Table 1; note 6). Calibrating U to the post-ban 20 % under phi = 3.5 makes the noban prediction (and
the 39.6 % senior-high "check") depend on phi. bm − noban is then set by phi, not data. Fix: report the ban effects
over a phi grid (Yang's Figure 3 varies phi), recalibrating U at each phi, and say the post-ban/pre-ban contrast is
not identified.

**27. SHOULD-FIX – regime coverage is asymmetric and differs from Yang.** In `run_v21.py:56` `fullban` bans pre- and
post-gate tutoring; `bm` bans only pre-gate (post-gate unrestricted, amendment 4). Yang's ban and bm both cover
the whole 12-18 decision. The plan's justification ("Double Reduction targets compulsory education") omits that the
2021 Opinions say senior-high subject-tutoring institutions are managed "with reference to" the same rules. So
fullban − noban mixes coverage with enforcement. Fix: add `fullban_pre` (grid {0} pre only) and/or a `bm_both`
(phi at both gates); label the bm choice as a v2 convention, not Yang's.

**28. NOTE – target timing.** 2025 pre-zhongkao 20 % vs bm and 2018-19 senior-high 39.6 % vs noban are matched to the
right regimes. But one U across 2018-19 and 2025 ignores income growth between them (Guangzhou nominal growth
~3-9 %/yr, INCOME_EVIDENCE line 27); with U_def this is a CPI/growth adjustment, with calibrated U it is silent.
The school year of the 19.75 % figure is not stated in the screen note; confirm it is post-2021.

**29. NOTE – child's future valued under no-ban policy in every regime.** The port uses the baseline policy c(h) for
bm and fullban. Yang's regime results use each regime's own policy (his outer loop). This is defensible for a
one-cohort reform but is a deviation; `docking/results/yang_ban_blackmarket.csv` and `yang_ban_private.csv` allow
a sensitivity run.

## F. Omitted from Yang / added without support

Omitted: outer-loop non-convergence (2); policy noise (3); information set (4); class-participation definition (16);
regime-specific policy (29); Yang's own robustness ranges for omega [0,1], theta [0.15,0.23], q1, q2, phi, agap
(paper §6, Figs 4-8) – the plan fixes all of them at benchmark values; at least omega, b and phi should be swept.

Added without Yang's support: a second decision at the gaokao (18); omega as a gain share (1); q as track shares
(19); Δ_j at high-school tracks (17); a free income scale U (9); dropping xi while keeping his tiers (8, 14).

## Summary of blockers

1 (omega read as gain share), 8 (hp undefined after y = income/U), 9 (U is a defined unit with several roles,
not a free affordability scale), 17 (college Δ_j at HS tracks / double counting), 18 (gaokao choice
under-specified, double budget), 19 (gaokao q2 mixed rank bases and wrong object).
