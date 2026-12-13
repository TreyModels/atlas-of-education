# Review of `cfps_aggregates_v21.py` (2026-12-13)

Scope: independent review of `cfps_aggregates_v21.py` (276 lines), checked against Yang's
`data_processing_submission.py` (DP) and `calibration_estimation_submission.R` (R). No real CFPS file was opened,
listed or searched for. All tests below used SYNTHETIC .dta files that I generated in the session scratchpad
(`review_fake/`, 4,000 fake households a year, Chinese value labels, Stata 118). Line numbers refer to the script
unless they carry a DP: or R: prefix.

Verdict: **do not run as is.** Three blockers: the intensity is off by the equivalence scale, the parent tiers use
the wrong code scheme for 2020/2022, and the output allows exact recovery of suppressed cells. Several silent
failure modes also need fixing first. All the fixes are small.

---

## BLOCKER

**1. Intensity numerator is not equivalised (line 196).** `share = spend / inc_eq` = wd503r × eq_size / fincome1.
Yang divides equivalised tutoring spending by equivalised income: `tutor_share = tutor_expenditure_std /
hh_inc_net_real2010_eqpc_std` (R:435), where `edu_tutor_real2010_eqpc = edu_tutor / eq_size` (DP:700-709). The eq
sizes cancel, so his share is tutoring spending divided by household net income. The script's share is therefore
eq_size (about 2 to 2.5 for a family with a teenager) times Yang's, and is not comparable with 0.035. On the
synthetic data the script reports 0.094 against about 0.042 for spend / household income.
Fix: `kid['share'] = np.where(kid['tut'] == 1, spend / kid['inc'], np.nan)`.

**2. Parent education tiers use the pre-2018 code scheme on 2020/2022 codes (lines 127-129).** Yang remaps
2018+ `cfps20xxedu` before he builds tiers (DP:542-571: 0→1, 3→2, 4→3, 5→4, 6→5, 7→6, 8→7, 9→8, 10→1, then
9→1), and only then applies `<=4 → 0, 5 → 1, >=6 → 2` (R:126). Read through Yang's map, the 2020/2022 codes
are 6 = junior college (大专), 7 = bachelor's, 8 = master's, 9 = doctorate and 10 = no schooling needed. The
script applies the tier rule to the raw codes, so it puts senior high (5) into the junior-college tier and
junior college (6) into bachelor+, and it drops doctorates (9) and code 10 as NaN. Output (c) would be wrong in
both upper tiers.
Fix: `tier = 0 if c in {0,1,2,3,4,5,10}; 1 if c == 6; 2 if c in {7,8,9}; else NaN` for 2020/2022. Confirm against
the value labels first (see finding 5).

**3. Complementary-cell disclosure (lines 205-229, 174-185).** Each cell with n ≥ 30 is checked on its own, but
the script prints exact `n` together with unweighted rates for nested cells: national ⊃ guangdong ⊃
guangdong_urban, and 12-18 = 12-15 + 16-18. Subtracting one from another gives cells with n < 30 exactly.
Demonstrated on the synthetic output (2022): guangdong/age_16_18 (n 85) minus guangdong_urban/age_16_18 (n 68)
gives a Guangdong-rural 16-18 cell with **n = 17 and exactly 10 takers**. The same subtraction works on the
12-15 / 16-18 split and on the A-section household counts.
Fix: (i) complementary suppression. Suppress a child cell, or the parent cell, whenever parent n minus child n
is under 30. Do the same for 12-18 against 12-15 and 16-18. (ii) Round every published `n` to the nearest 10 and
every rate or share to 3 decimals. (iii) Drop `participation_unweighted` from cells that are not national,
because the weighted rate does not allow exact back-out.

**4. (Conditional on CFPS file layout: verify before trusting any 12-15 number) The duplicate-pid rule can
silently empty the 12-15 tutoring items (line 149).** `concat([person, childproxy]).drop_duplicates('pid',
keep='first')` keeps the person-file record for children who have both a self-report record and a proxy record
(10-15). Any item that exists only on the proxy record (wt1, wd503r, qs601, rswt) becomes NaN for those
children. The script copies Yang's rule here (DP:33-34), so this is a shared risk, not a deviation. I cannot
check where these items sit in the real files. Synthetic test with the items on the proxy record only
(`proxyonly`): every 12-15 cell returns n = 0, and `age_12_18` silently becomes 16-18 only (n 1912 → 822). No
warning is printed. A partial version also occurred by accident (wt1 or rswt missing from the person file only):
participation moved from 0.532 to 0.407, and the weighted rate silently equalled the unweighted one.
Fix: for duplicated pids, coalesce column by column (person value, else childproxy value) rather than keep-first.
Report the participation rate under both rules, and print aggregate coverage: non-missing counts of wt1, wd503r,
qs601 and rswt by age group (12-15, 16-18) and by source file, plus the number of pids found in both files.

## SHOULD-FIX

**5. Code schemes are assumed, never checked.** The script reads with `convert_categoricals=False` (line 48)
and never looks at value labels. The worst case is wt1: if it is coded 1 = yes, 5 = no (the usual CFPS yes/no
coding), `to01` turns every "no" into NaN. Synthetic test: the script's participation is unchanged at 0.532,
because spending fills the gap, while Yang's rule jumps to **1.0**. The script then disagrees silently with the
definition it claims to follow. Fix: print the value labels for wt1, qs601, cfps20xxedu and urban20/22 with
`StataReader.value_labels()`. These are codebook metadata, not records. Also print a frequency table of codes for
each, suppressing counts under 30. Map 5 → 0 if 5 = 否.

**6. Tutoring indicator departs from Yang in three ways (lines 192-195).** (a) Yang's R uses three-valued OR
(R:431-434): with spending not > 0 and wt1 missing, `tutor_any` is NA and is excluded. The script codes that case
as 0. (b) Yang sets -8/-1 to NaN in every column (DP:418). The script leaves wd503r = -8 in place, and it counts
as "not > 0". (c) Yang fills missing tutoring spending with `max(edu_total − edu_school, 0)` (R:136-166). The
script loads wd5total but never uses it. On the synthetic data, (a) and (b) together give 0.532 (n 1912) for the
script against 0.560 (n 1816) under Yang's rule.
Fix: `spend = spend.where(spend >= 0)`. Apply the decomposition. Set `tut = NaN` where `spend > 0` is false and
cls is NaN.

**7. Negative codes enter the intensity (line 196).** Takers identified by wt1 who have wd503r = -8 get a
negative share. Synthetic: 46 such takers, of whom 35 survive the 1-99 % trim, biasing intensity down by about
4 %. Fix: as in finding 6.

**8. The B sample lacks Yang's cleaning filter.** Yang keeps only rows with `w_hh_xs > 0` and provcd non-missing
(DP:535). The script applies this nowhere in section B (synthetic: 87 child rows that Yang would drop). Fix:
filter `kid` on `fswt_natcs{yy}n > 0` and province non-missing. Report the count of rows dropped.

**9. Yang's gradient will almost always be suppressed (lines 110-124).** Equal-width bins on a right-skewed
income leave G4 and G5 thin. With about 1,900 synthetic children, G4/G5 fell below 30 in both years nationally,
and for every Guangdong cell. Real CFPS (Yang's 2020 N = 2,461) will behave the same way, so output (b) loses its
main statistic. Fix: publish the gradient whenever G1∪G2 and G4∪G5 each have n ≥ 30. That is not a disclosure,
because the statistic averages two bin rates. Report pooled-bin rates as well. Keep per-bin counts rounded to 10.

**10. Error text can carry data values (lines 53, 272).** `str(e)` goes to the screen and into the JSON. Some
pandas/numpy messages embed values, e.g. `pd.cut` "Bin edges must be unique: [...]" (income quantiles) or "could
not convert string to float: '…'". Fix: record only `type(e).__name__` and the line number
(`traceback.extract_tb(e.__traceback__)[-1].lineno`).

**11. Missing columns: some kill a whole year, others fail silently (synthetic tests).**
- pid_a_f missing → `parent_tier(np.nan)` raises AttributeError at line 201-203 → the entire year is lost.
- rswt missing → KeyError at line 197 → the entire year is lost.
- fincome1 missing → B returns n = 0, all None. No error.
- wt1 missing → participation is computed from spending alone (0.532 → 0.407). No error.
- qs601 missing → C returns n = 0. No error.

Fix: one required-column check per file at load. Print "MISSING: <var> in <file>" (a column name, safe), skip
only the dependent statistics, and add per-variable non-missing counts to the JSON.

**12. Unit conversion (a): the outputs needed are not all produced.**
- (i) Yang's `scale_main` is a weighted median over *person rows* (respondents) with household weights (DP:781,
  run on `panel_clean`). It is not taken over households. A's household-level medians are a different statistic.
  Add `median_wage_income_equivalised_person_rows`: merged person rows, `fswt` weight, `w_hh > 0`.
- (ii) Add the weighted median and mean `eq_size` for households with a child aged 12-18, by sample. The
  conversion U_def needs the eq size of the family (blind review item 9). `median_household_size` is head count,
  not eq size.
- (iii) Add an optional `--cpi provincial_cpi.csv` (published NBS series, not microdata). Deflate each
  observation by its province to 2010 = 100, as Yang does (DP:700-709). Then pool 2020 and 2022 for C (Yang's es
  pools 2016-2022). Without this, the C medians are single-year and nominal.
- (iv) Report p25/p40/p60/p75 of C. School spending is heaped, so the median can sit on a heap, and the es anchor
  moves 1:1 with it.

**13. fid key for 2022 (line 55).** `fid20 → fid` is applied in 2022 as well, as Yang does (DP:252-255). If the
2022 files carry `fid22`, the script either fails (no fid; KeyError, year lost) or, if fid20 is also present,
silently merges on the 2020 household id. Split and new households then mis-merge. Fix: prefer `fid{yy}`, fall
back to fid20, and print the key used and the famconf→famecon match rate.

**14. Parent definition (lines 200-203).** The script takes the higher-tier parent (`fmax`). Yang's parent is
father, else mother (`coalesce(pid_f, pid_m)`, R:225). Report both. Parent education is taken only from
respondents in the person file; parents who did not respond are NaN. Report the coverage share.

## NOTE

15. **Medians are real observed values.** `wmed` returns `x[o][cw >= .5][0]`. In the synthetic run the identical
value 55,096.4487 appears in two cells. Round to 3 significant figures or to the nearest 100 yuan.
16. **gap40 (lines 219-223)** uses unweighted income quantiles with weighted rates, and is reported only for
12-18. Use weighted quantiles and add it for 12-15, the pre-zhongkao group that v2.1 actually needs. It is not
Yang's statistic: V2_1_SPEC.md line 59 calls 0.265 "top-40 minus bottom-40", but Yang's 0.265 is the
equal-width top-2 minus bottom-2 bins (R:652-728). Never compare gap40 with 0.265.
17. **Gradient trimming (line 111)** computes the 1/99 % quantiles after dropping rows with missing `tut`. Yang
computes them on all incomes in the sample. The effect is small.
18. **Equivalence scale (lines 93-107)** copies Yang (DP:613-627), quirks included. An age coded -8 counts as a
child (`lt(16)`). Non-coresident famconf members are counted. If the printed branch is "NONE", add the famconf
birth-year variable (probably `tb1y_a_p`; check the codebook) before trusting any equivalised number.
19. **C household classification (lines 232-239).** qs601 = -8 on any child excludes the household. Yang turns
-8 into NaN and ignores that child (DP:418). `first` can also pick wd501b = -8. Coerce negative codes to NaN.
20. **Weight fallback (line 198):** `w = 1` against expansion weights of about 10³ effectively drops those rows.
That matches Yang (R:666-670), but report the share of child rows with a valid `rswt`.
21. **Dead and unused code:** line 189 (`'inc' in df` is never true). `cfps20xxsch` and `wt2` are loaded and
never used. `wd5total` is unused (see finding 6).
22. **`find` (line 43)** takes the alphabetically first match when several releases are present. The file name is
printed, so check it.
23. **Privacy, what is fine:** I traced every `print` (lines 53, 135-137, 251-259, 276) and the JSON dump. Neither
can emit a row-level record. Every rate, mean and median goes through `wmed`/`wmean`/`umean` with n ≥ 30.
Gradient bins below 30 are masked, and the parent shares need n ≥ 30. The remaining gaps are findings 3, 10
and 15.

## Variable names (item 3)

Every name matches Yang's MAPS for 2020/2022 (DP:377-414): fincome1, fwage_1, fswt_natcs20n/22n,
rswt_natcs20n/22n, provcd20/22, urban20/22, familysize20/22, cfps2020edu/cfps2022edu, wt1, qs601, wd503r, wd501b,
pid_a_f, pid_a_m, age; fid20 → fid. Yang does not say which file each name comes from. Where the script loads
them:
- household variables (fincome1, fwage_1, fswt, familysize) from famecon;
- person variables (rswt, edu, wt1, qs601, age) from person and childproxy;
- prov/urban/wd5xx from both, preferring the person value (lines 156-159). This differs from Yang only when the
  person value is NaN and the famecon value exists.
- pid_a_f/m come from famconf, or from person if present.

The names need no change. The silent-error risks are the coding and layout issues in findings 2, 4, 5 and 13,
not the names.

## Fitness for purpose (item 5)

- (a) Not sufficient as is. See finding 12.
  - **The es anchor is the only within-CFPS bridge to Yang's unit, and it is legitimate.** By construction
    scale_main = median(school_real2010_eqpc | all-public, > 0) / 0.1826.
  - It is weak:
    - Yang pooled 2016-2022, but Trey has only 2020 and 2022. 2020 school spending was hit by COVID and is
      trending, so the implied scale moves with the ratio of the 2020/22 median to the 2016-22 median.
    - The median of a heaped variable is jumpy.
    - The error passes 1:1 into U.
  - Use it, but triangulate:
    - (i) es-implied scale from the pooled, CPI-deflated 2020+2022 C median, with the p40/p60 band;
    - (ii) the person-row median equivalised wage income for 2020/2022 (real 2010), deflated back to 2010 with an
      external real-growth factor (NBS national median per-capita disposable income, published from 2013,
      chained earlier with the mean series). Treat it as an independent estimate of scale_main.
  - Report the two side by side. Their gap is the unit uncertainty. A CPI deflator (Guangdong and national, 2010
    → survey year) and the wage-to-net ratio (A gives both medians) are also required downstream.
- (b) Participation 12-18 and 12-15 by national/Guangdong/urban is produced. Fix findings 1, 4-9 first. The
  gradient needs finding 9, and the 12-15 gap40 needs finding 16. Guangzhou itself is not identifiable;
  Guangdong-urban is the closest cell and will be small, so expect suppression.
- (c) Wrong until finding 2 is fixed. Add the father-else-mother version (finding 14).
- (d) Produced, single-year and nominal. Fix findings 12(iii)-(iv) and 19.

Reproduce: `python3 -I gen_fake.py review_fake/<variant> <variant>` (variants: base, no2022, yes5, proxyonly,
nopidaf, nochildproxy2022), then run the script with `--data review_fake/<variant>`; `harness.py` compares the
tutoring rules. All are synthetic and live in the session scratchpad only.
