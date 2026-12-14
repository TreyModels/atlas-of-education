# Guangzhou papers: sentence-level audit (Astra final, 14 Dec 2026)

Lean / US tax code style: every citation, cross-reference, file and number was resolved against what exists.
Auditors: sonnet-a, sonnet-b, sonnet-c (one per paper); coordinator Claude Opus. Database: gz_audit.sqlite.

## Coverage

| Paper | Sentences checked | Fault | Needs Trey | False alarm |
|---|---|---|---|---|
| 2026a | 539 / 539 | 14 | 0 | 8 |
| 2026b | 2452 / 2452 | 17 | 1 | 10 |
| 2026c | 664 / 664 | 7 | 0 | 4 |

Every main result recomputes from the run-level files (F13 splits, F14/F14r incl. the chi-squared counts
290/210/1 and grade rank 237/22/0, Table 2/F9c, Shapley F1). The faults are mostly references to outputs that
were never archived, or point to places that do not exist.

## Needs Trey

| # | Paper | Sev | Category | Sentence | Claim | Fix |
|---|---|---|---|---|---|---|
| 61 | b | low | other | b-p0607-s00 | B8 / Table B8 row 1: '19.75% at one Guangzhou school' attributed to Liu et al. (2024). | Confirm 19.75% against the full text of Liu et al. (2024) or cite the note. |

## Faults

| # | Paper | Sev | Category | Sentence | Claim | Fix |
|---|---|---|---|---|---|---|
| 1 | a | medium | citation_unresolved | a-p0014-s03 | and roughly 18% in the earlier PISA 2015 cycle that included Guangdong | Cite OECD PISA 2015 or delete. |
| 40 | a | medium | number_mismatch | a-p0222-s00 | A separate simplification exercise retained 329 of the original 342 settings when it screened the same 20,480 draws. | Say the reduced model retained 354 settings, 329 of them among the original 342 (rank correlation of placement gaps 0.94). |
| 41 | a | medium | overclaim | a-p0180-s01 | weighted correlations between log household net assets and youth cognitive scores in CFPS 2020 and 2022 yield r2 = 7.1% (n = 264) and 18.8% (n = 72), bracketing the frozen 8%-17% window | State that these are preliminary national figures from small samples (n = 264 and 72), say they straddle rather than validate the window, and add that the 2016 export gives a lower figure (0.014-0.033). Supply the file the 7.1% and 18.8% come from. |
| 42 | a | medium | obsolete_reference | a-p0132-s02 | Beyond the 44.3% ... a median 35.1% rank in the next tenth, 18.1% between the 20th and 40th percentiles, fewer than 1% below the top 40% (richest tenth: 89.7%, 9.1%, 1.0%); also median 0.0% academic exit and Figure 2. The 35.1% is repeated in the abstract (a-p0003-s03) and conclusion (a-p0237-s03). | Restore decile_destinations.py/.csv/summary.json into research/guangzhou-final and cite them in 2026b (F3 or G2); locate or recompute the 9.1%. |
| 45 | a | medium | definition_drift | a-p0137-s03 | The median placement gap among pupils in the top tenth fell from 34.90 to 13.99 points. | Write 'the gap between the richest and poorest 40% of local families' in a-p0137-s03 and in the Figure 2a caption, and give the extreme-tenth pair alongside (57.58 to 25.28) so the abstract's range is visible in 5.1.1. |
| 50 | a | medium | citation_unresolved | a-p0014-s03 | and roughly 18% in the earlier PISA 2015 cycle that included Guangdong | Cite the OECD PISA 2015 table that gives the 18%, with a bibliography entry, or remove the figure. |
| 53 | b | medium | dangling_reference | b-p1303-s06 | F10: 'The script and per-setting outputs are in the separate F10 archive identified in Section G1.' | Point to Section G2, and say where the zip is stored (Bridge attachment with SHA-256, or the release). |
| 54 | b | medium | dangling_reference | b-p1891-s00 | Table F9c note: 'Under research/guangzhou-regression/, decompose.py reads audit_reference.csv ... The README gives replay instructions.' | Name the real location of the F9c package (Atlas-F9c) or remove the path; if it lives only on the Bridge, say so. |
| 36 | c | medium | number_untraceable | c-p0089-s01 | 'trimming the 44.5-point extreme-decile gap by 2.8 points' (no-tutoring arm) and 'cuts the extreme-decile gap by 23.9 points' (c-p0089-s02, no-home arm). | Add a row for the paired extreme-decile gap change (no tutoring, no home) to Table F3 in 2026b, or archive the paired poor10/rich10 output, and cite it; otherwise drop the two figures. |
| 43 | a | low | number_untraceable | a-p0103-s00 | Note: Across all single-assumption interventions, median equal-ability ratio T remains between 1.59 and 1.78 (baseline 1.72). Source: Menefee (2026b), Table F9a. | Add a T column to 2026b Table F9a, or cite the archived additional-analyses file, or drop the T range from the note. |
| 44 | a | low | dangling_reference | a-p0141-s02 | Across the extreme wealth tenths at 84.6% boarding, the median gap fell from 57.58 to 25.28 points (Menefee, 2026b, Table F13b). | Cite 'the text under Table F13b' or add an extreme-tenths column to Table F13b. Astra's Changes.txt says F13b gives the gaps for A to G; only the 40/40 and related gaps are in the table. |
| 46 | a | low | number_untraceable | a-p0145-s04 | In the simulations, the median S is 0.96 with strong fade-out and 1.10 with weak fade-out. | Define strong and weak fade-out (for example DECAY above/below a stated value) and report the matching medians, ideally in 2026b. |
| 47 | a | low | overclaim | a-p0221-s08 | an effect of 0.6 SD ... stays within a conventional survey-error benchmark in 85% of settings ... at 1.5 SD just one of 342 settings meets that post-hoc benchmark. | Introduce the benchmark as 'a post-hoc, lenient benchmark (best of twelve rules below the 95% point of a chi-squared with two degrees of freedom)' at first mention. |
| 48 | a | low | definition_drift | a-p0212-s00 | Table 6 row label: Yang (2026) CFPS Calibration B (income gap) | Relabel as 'Calibration B (CIEFR quartile ratio dropped)'. |
| 49 | a | low | overclaim | a-p0054-s02 | Every simulated quantity was executed directly in Python and verified against archived checksums | Say 'the archived admission metrics were reproduced in all 342 retained settings against saved checksums'. |
| 51 | a | low | number_untraceable | a-p0178-s03 | An estimated 5.03% fall below Guangzhou's minimum livelihood threshold for a three-person household (dibao, ¥47,772). | Add the Guangzhou dibao notice as a reference for the threshold and year. |
| 52 | a | low | style | a-p0042-s01 | Guangzhou Admissions Office references are lettered 2026a, 2026b, 2026c, 2026e (no 2026d). | Re-letter to a, b, c, d and Bray 1999 (or restore the missing entries). |
| 4 | b | low | dangling_reference | b-p1886-s02 | tive calibration-screen Shapley checks (Sections D2–D3), | Write 'Tables D2-D3 (Section D)'. |
| 5 | b | low | dangling_reference | b-p1234-s03 | Guangzhou_additional_analyses_2026-12-12.zip | Replace the reference to Guangzhou_additional_analyses_2026-12-12.zip with the reconstruction package and say it is an independent reconstruction; keep the numbers. |
| 7 | b | low | dangling_reference | b-p1890-s02 | Guangzhou_additional_analyses_2026-12-12.zip | Replace the reference to Guangzhou_additional_analyses_2026-12-12.zip with the reconstruction package and say it is an independent reconstruction; keep the numbers. |
| 15 | b | low | bib_uncited |  | Bray, M. (2014). The impact of shadow education on student academic achievement: Why the research is inconclusive and what can be done about it. Asia Pacific Education Review, 15(3), 381–389. https://doi.org/10.1007/s12564-014-9326-9 | Cite where used or delete from this paper's list (may be shared with 2026a/c). |
| 16 | b | low | bib_uncited |  | Bray, M. (2017). Schooling and its supplements: Changing global patterns and implications for comparative education. Comparative Education Review, 61(3), 469–491. https://doi.org/10.1086/692709 | Cite where used or delete from this paper's list (may be shared with 2026a/c). |
| 17 | b | low | bib_uncited |  | Bray, M., Kobakhidze, M. N., Liu, J., & Zhang, W. (2016). The internal dynamics of privatised public education: Fee-charging supplementary tutoring provided by teachers in Cambodia. International Journal of Educational Development, 49, 291–299. https://doi.org/10.1016/j.ijedudev.2016.04.003 | Cite where used or delete from this paper's list (may be shared with 2026a/c). |
| 18 | b | low | bib_uncited |  | Chan, C., & Bray, M. (2014). Marketized private tutoring as a supplement to regular schooling: Liberal Studies and the shadow sector in Hong Kong secondary education. Journal of Curriculum Studies, 46(3), 361–388. http://hdl.handle.net/10722/196809 | Cite where used or delete from this paper's list (may be shared with 2026a/c). |
| 23 | b | low | bib_uncited |  | Liu, H. (2024). Meritocracy as authoritarian co-optation: Political selection and upward mobility in China. American Political Science Review, 118(4), 1856–1872. https://doi.org/10.1017/S000305542300120X | Cite where used or delete from this paper's list (may be shared with 2026a/c). |
| 28 | b | low | bib_uncited |  | Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring: Access and tracking through shadow education in China. Oxford Review of Education, 44(2), 221–238. https://doi.org/10.1080/03054985.2017.1389710 | Cite where used or delete from this paper's list (may be shared with 2026a/c). |
| 55 | b | low | obsolete_reference | b-p1303-s05 | F10: standardised medians 47.7% and 88.9%, paired median gap 40.4 points (5th-95th 16.2-61.0); unstandardised 44.3/89.7 gap 44.5. | Replace the reference to Guangzhou_additional_analyses_2026-12-12.zip with the reconstruction package and say it is an independent reconstruction; keep the numbers. |
| 56 | b | low | other | b-p0846-s00 | Table E1 row 1: 'three unimplemented policy levers are inactive' (BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT, Table B7 last row). | Say 'three policy levers that are off' instead of 'unimplemented'. |
| 57 | b | low | equation_mismatch | b-p0644-s00 | Table C1 stage 5 gives term-time demand base_t,i with 'tw_i/mean(tw)' but no holiday equation, although HOL_SHARE is listed as an active parameter; mean(tw) is not defined. | Write mean over academic pupils, and add the parallel holiday line with HOL_SHARE and p_hol. |
| 58 | b | low | internal_contradiction | b-p1096-s00 | Table F5b row 4 is labelled 'His imputation rule, residual missing excluded (sensitivity only)' (83.5% / 40.2%). | Relabel row 4 as 'Reconstructed rule, residual missing dropped (sensitivity, not his code)'. |
| 59 | b | low | internal_contradiction | b-p1885-s04 | G1 says f14_ab.csv, f14_c.csv, f14r.csv and gz_v5r.py 'will accompany the public replication release'. | Say these files are in the repo on the working branch but not in the tagged release, and name the branch/commit when they are published. |
| 60 | b | low | number_mismatch | b-p0702-s03 | D1 / Table D1: BAN_GRAD SD ratio 0.99 and 'DECAY 1.00, TEACH_ZONE 1.00, DYN_COMP 0.97'. | Optional: recheck last-digit rounding for BAN_GRAD, POST_EFF and BAN_RED ratios. |
| 29 | c | low | bib_uncited |  | Bray, M. (1996). Counting the full cost: Parental and community financing of education in East Asia. The World Bank in collaboration with UNICEF. | Delete the Bray (1996) entry or cite it where Cambodia/East Asia household financing is discussed. |
| 30 | c | low | bib_uncited |  | Bray, M. (1999b). The private costs of public schooling: Household and community financing of primary education in Cambodia. UNESCO International Institute for Educational Planning (IIEP) in collaboration with UNICEF. https://unesdoc.unesco.org/ark:/48223/pf0000117632 | Delete the 1999b entry and drop the 'a' suffix from Bray (1999a), or cite 1999b. |
| 35 | c | low | citation_mismatch | c-p0292-s00 | Guangzhou Education Bureau (2026b) has no 2026a; Guangzhou Admissions Office series goes 2026a, b, c, e with no 2026d. | Re-letter (Education Bureau 2026 with no letter; Admissions Office 2026a-d) or restore the missing entries, and update the in-text citations to match. |
| 37 | c | low | definition_drift | c-p0209-s04 | Section 5.4 says the model 'under the ban' matches tutoring levels at both stages and gives senior-high tutoring 34.2%; Section 5.3 (c-p0206-s03) gives the frozen ensemble's senior-high tutoring as 34.1%. | State that the senior-high comparisons use the no-ban arm, or change 'Under the ban it matches the level of tutoring at both stages'. Harmonise 34.1 versus 34.2. |
| 38 | c | low | definition_drift | c-p0157-s10 | '15% to 16% of respondents say their school does not publish ranks' presented as a general caveat on CFPS rank reports. | Say 'class rank' and add that 26% to 29% report no published grade rank, or state the range for both. |
| 39 | c | low | overclaim | c-p0003-s07 | Abstract: an effect of 0.6 SD comes 'within a conventional survey-error benchmark in 85% of settings'. | Add 'post-hoc' and 'lenient (best of twelve purchasing rules)' to the abstract sentence. |
