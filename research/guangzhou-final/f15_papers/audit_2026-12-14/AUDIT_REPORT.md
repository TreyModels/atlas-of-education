# Guangzhou papers: sentence-level audit (Astra final, 14 Dec 2026)

Lean / US tax code style: every citation, cross-reference, file and number was resolved against what exists.
Original audit by sonnet-a, sonnet-b, sonnet-c; resolutions 14 Dec 2026 by Claude Opus.
Auditors: sonnet-a, sonnet-b, sonnet-c (one per paper); coordinator Claude Opus. Database: gz_audit.sqlite.

## Coverage

| Paper | Sentences checked | Fault | Needs Trey | False alarm |
|---|---|---|---|---|
| 2026a | 539 / 539 | 13 | 0 | 9 |
| 2026b | 2452 / 2452 | 18 | 1 | 11 |
| 2026c | 664 / 664 | 6 | 0 | 5 |

Every main result recomputes from the run-level files (F13 splits, F14/F14r incl. the chi-squared counts
290/210/1 and grade rank 237/22/0, Table 2/F9c, Shapley F1). The faults are mostly references to outputs that
were never archived, or point to places that do not exist.

## Resolution (14 Dec 2026)

Corrections were applied to Astra's Clean papers (final_2026-12-14/Clean) by apply_corrections.py: corrected_2026-12-14/Clean
and corrected_2026-12-14/Tracked (author Claude). Accept-all of each tracked file equals the clean file and reject-all equals
Astra's text (checked paragraph by paragraph). EDIT_LOG.tsv lists every edit with its finding ID.

Evidence basis: original = output archived at the time of the claim (recovered from git or the Bridge); reconstructed = Astra's
independent 14 Dec reconstruction, re-executed here with identical outputs; regenerated = rerun on 14 Dec from the frozen design
with a gate that reproduces archived metrics at 1e-12 (research/guangzhou-final/regenerated_2026-12-14/); external_source = primary
document located by Astra on 14 Dec (OECD 2016 p. 8; 穗民〔2026〕78号; Liu et al. 2024 Table 3); unresolved = none of these.

| Resolution | Evidence basis | Findings |
|---|---|---|
| closed | external_source | 3 |
| closed | not_applicable | 17 |
| closed | original | 12 |
| closed | reconstructed | 4 |
| closed | regenerated | 2 |
| false_alarm | not_applicable | 24 |
| false_alarm | original | 1 |

Not tied to one finding: the reconstruction's scripts (F9a.py, F9bc.py, F10.py) were executed on the MacBook on 14 Dec
(with Trey's permission): F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14. The five-metric 10^-12 claim was
checked against two fresh replays (f14_ab.csv base arm; boarding-channel baseline): max difference 0 in all 342 settings for
T, S, S*, poor40, rich40. F7b and D3 originals re-executed with identical results; D2 regenerated, every cell reproduced.

## Open findings

| # | Paper | Sev | Sentence | Claim | Evidence basis | Resolution note |
|---|---|---|---|---|---|---|

## Closed findings

| # | Paper | Sev | Sentence | Claim | Evidence basis | Resolution note |
|---|---|---|---|---|---|---|
| 1 | a | medium | a-p0014-s03 | and roughly 18% in the earlier PISA 2015 cycle that included Guangdong | not_applicable | Duplicate of 50 (linter). Clause deleted in 2026a. |
| 40 | a | medium | a-p0222-s00 | A separate simplification exercise retained 329 of the original 342 settings when it screened the same 20,480 draws. | original | 'retained 354 settings, 329 of them among the original 342'. |
| 41 | a | medium | a-p0180-s01 | weighted correlations between log household net assets and youth cognitive scores in CFPS 2020 and 2022 yield r2 = 7.1% (n = 264) and 18.8% (n = 72), bracketing the frozen 8%-17% window | original | 'bracketing' replaced; sentence now calls the r² figures preliminary small-sample estimates and gives the design-based 0.014–0.033 from 2026b Section F14a. |
| 42 | a | medium | a-p0132-s02 | Beyond the 44.3% ... a median 35.1% rank in the next tenth, 18.1% between the 20th and 40th percentiles, fewer than 1% below the top 40% (richest tenth: 89.7%, 9.1%, 1.0%); also median 0.0% academic exit and Figure 2. The 35.1% is repeated in the abstract (a-p0003-s03) and conclusion (a-p0237-s03). | original | Destinations source restored to research/guangzhou-final/decile_destinations/ (Bridge 8 Dec 2026, byte-identical; git ac85759c earlier version): t10_20_poor10 35.08, t20_40_poor10 18.10, t10_20_rich10 9.14 (the 9.1%), t20_40_rich10 0.98. Cited in 2026b data-provenance sentence. |
| 45 | a | medium | a-p0137-s03 | The median placement gap among pupils in the top tenth fell from 34.90 to 13.99 points. | not_applicable | Gap labelled '40/40'. |
| 50 | a | medium | a-p0014-s03 | and roughly 18% in the earlier PISA 2015 cycle that included Guangdong | external_source | Source located by Astra (14 Dec): OECD (2016) PISA 2015 Results in Focus, p. 8, Snapshot of equity: B-S-J-G (China) 18% of science variance explained by SES. Clause restored with subject, jurisdictions and citation; OECD (2016) added to the 2026a bibliography. |
| 53 | b | medium | b-p1303-s06 | F10: 'The script and per-setting outputs are in the separate F10 archive identified in Section G1.' | reconstructed | F10 now points to the reconstruction in Section G2. research/guangzhou-final/f9_f10_reconstructed/ (independent reconstruction, 14 Dec 2026; re-executed on the MacBook 14 Dec: F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14) |
| 54 | b | medium | b-p1891-s00 | Table F9c note: 'Under research/guangzhou-regression/, decompose.py reads audit_reference.csv ... The README gives replay instructions.' | original | F9c note now says research/guangzhou-regression/ is unlocated and cites Guangzhou_Seasonal_Audit.zip full.csv/demand.csv (mean shortfall 0.0767, residual -0.07577 recomputed) and the reconstruction's f9_replay.csv. |
| 36 | c | medium | c-p0089-s01 | 'trimming the 44.5-point extreme-decile gap by 2.8 points' (no-tutoring arm) and 'cuts the extreme-decile gap by 23.9 points' (c-p0089-s02, no-home arm). | regenerated | Regenerated in research/guangzhou-final/regenerated_2026-12-14/extreme_decile_and_T.py (gate 342/342 vs final_arms.csv at 1e-12): paired median gap change -2.81 (no tutoring), -23.93 (no home). Text correct; 2026b provenance now cites the file. |
| 43 | a | low | a-p0103-s00 | Note: Across all single-assumption interventions, median equal-ability ratio T remains between 1.59 and 1.78 (baseline 1.72). Source: Menefee (2026b), Table F9a. | regenerated | Regenerated in research/guangzhou-final/regenerated_2026-12-14/extreme_decile_and_T.py: median T 1.588-1.784 across the eight F9a interventions, baseline 1.725; same cohorts as F9a.csv (gap changes equal to 3e-14). Source line now cites the regeneration. |
| 44 | a | low | a-p0141-s02 | Across the extreme wealth tenths at 84.6% boarding, the median gap fell from 57.58 to 25.28 points (Menefee, 2026b, Table F13b). | not_applicable | 'Table F13b' -> 'Section F13b' (values are in the F13 text and supplement summary.csv: 57.58, 25.28). |
| 46 | a | low | a-p0145-s04 | In the simulations, the median S is 0.96 with strong fade-out and 1.10 with weak fade-out. | original | Fade-out defined: DECAY above 0.7 / below 0.3. Recomputed medians from rev26_results + final_arms: 0.960 (n=85) and 1.102 (n=110). |
| 47 | a | low | a-p0221-s08 | an effect of 0.6 SD ... stays within a conventional survey-error benchmark in 85% of settings ... at 1.5 SD just one of 342 settings meets that post-hoc benchmark. | not_applicable | 'post-hoc' added. |
| 48 | a | low | a-p0212-s00 | Table 6 row label: Yang (2026) CFPS Calibration B (income gap) | not_applicable | Row label -> 'Calibration B (CIEFR quartile ratio dropped)', matching the text. |
| 49 | a | low | a-p0054-s02 | Every simulated quantity was executed directly in Python and verified against archived checksums | original | Checksum claim replaced with 'archived admission metrics were reproduced in all 342 retained settings'. Five-metric agreement (T, S, S*, poor40, rich40) checked against final_arms.csv: f14_ab.csv base arm and boarding_channel_check baseline both max /diff/ = 0 in 342/342 (original 12 Dec audit output not located). |
| 51 | a | low | a-p0178-s03 | An estimated 5.03% fall below Guangzhou's minimum livelihood threshold for a three-person household (dibao, ¥47,772). | external_source | Source located by Astra (14 Dec): Guangzhou notice 穗民〔2026〕78号, 29 May 2026, ¥1,327 per person per month; x 3 x 12 = ¥47,772. Citation and bibliography entry added to 2026a. |
| 4 | b | low | b-p1886-s02 | tive calibration-screen Shapley checks (Sections D2–D3), | not_applicable | 'Sections D2–D3' -> 'Tables D2–D3' (b-p1886-s02). |
| 5 | b | low | b-p1234-s03 | Guangzhou_additional_analyses_2026-12-12.zip | reconstructed | b-p1234-s03 now says the 12 Dec zip is unlocated and cites the reconstruction. research/guangzhou-final/f9_f10_reconstructed/ (independent reconstruction, 14 Dec 2026; re-executed on the MacBook 14 Dec: F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14). Five-metric agreement (T, S, S*, poor40, rich40) checked against final_arms.csv: f14_ab.csv base arm and boarding_channel_check ba |
| 7 | b | low | b-p1890-s02 | Guangzhou_additional_analyses_2026-12-12.zip | reconstructed | b-p1890-s02 now cites the reconstruction and says the original is unlocated. research/guangzhou-final/f9_f10_reconstructed/ (independent reconstruction, 14 Dec 2026; re-executed on the MacBook 14 Dec: F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14) |
| 15 | b | low |  | Bray, M. (2014). The impact of shadow education on student academic achievement: Why the research is inconclusive and what can be done about it. Asia Pacific Education Review, 15(3), 381–389. https://doi.org/10.1007/s12564-014-9326-9 | not_applicable | Uncited entry deleted from 2026b bibliography. |
| 16 | b | low |  | Bray, M. (2017). Schooling and its supplements: Changing global patterns and implications for comparative education. Comparative Education Review, 61(3), 469–491. https://doi.org/10.1086/692709 | not_applicable | Uncited entry deleted from 2026b bibliography. |
| 17 | b | low |  | Bray, M., Kobakhidze, M. N., Liu, J., & Zhang, W. (2016). The internal dynamics of privatised public education: Fee-charging supplementary tutoring provided by teachers in Cambodia. International Journal of Educational Development, 49, 291–299. https://doi.org/10.1016/j.ijedudev.2016.04.003 | not_applicable | Uncited entry deleted from 2026b bibliography. |
| 18 | b | low |  | Chan, C., & Bray, M. (2014). Marketized private tutoring as a supplement to regular schooling: Liberal Studies and the shadow sector in Hong Kong secondary education. Journal of Curriculum Studies, 46(3), 361–388. http://hdl.handle.net/10722/196809 | not_applicable | Uncited entry deleted from 2026b bibliography. |
| 23 | b | low |  | Liu, H. (2024). Meritocracy as authoritarian co-optation: Political selection and upward mobility in China. American Political Science Review, 118(4), 1856–1872. https://doi.org/10.1017/S000305542300120X | not_applicable | Uncited entry deleted from 2026b bibliography. |
| 28 | b | low |  | Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring: Access and tracking through shadow education in China. Oxford Review of Education, 44(2), 221–238. https://doi.org/10.1080/03054985.2017.1389710 | not_applicable | Uncited entry deleted from 2026b bibliography. |
| 55 | b | low | b-p1303-s05 | F10: standardised medians 47.7% and 88.9%, paired median gap 40.4 points (5th-95th 16.2-61.0); unstandardised 44.3/89.7 gap 44.5. | reconstructed | F10 values reproduced by the reconstruction's F10.csv (47.71, 88.88, 40.37, 16.19-60.98). research/guangzhou-final/f9_f10_reconstructed/ (independent reconstruction, 14 Dec 2026; re-executed on the MacBook 14 Dec: F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14) |
| 56 | b | low | b-p0846-s00 | Table E1 row 1: 'three unimplemented policy levers are inactive' (BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT, Table B7 last row). | not_applicable | 'unimplemented' -> 'coded but off by default'. |
| 57 | b | low | b-p0644-s00 | Table C1 stage 5 gives term-time demand base_t,i with 'tw_i/mean(tw)' but no holiday equation, although HOL_SHARE is listed as an active parameter; mean(tw) is not defined. | original | C1 stage 5 now states the mean over academic pupils and adds the holiday base_h line, matching gz_v5.py lines 309-310. |
| 58 | b | low | b-p1096-s00 | Table F5b row 4 is labelled 'His imputation rule, residual missing excluded (sensitivity only)' (83.5% / 40.2%). | not_applicable | Row relabelled 'Reconstructed rule ... not his code'. |
| 59 | b | low | b-p1885-s04 | G1 says f14_ab.csv, f14_c.csv, f14r.csv and gz_v5r.py 'will accompany the public replication release'. | original | G1 now says the F14 files and gz_v5r.py are in the repository on claude/guangzhou-v2. |
| 61 | b | low | b-p0607-s00 | B8 / Table B8 row 1: '19.75% at one Guangzhou school' attributed to Liu et al. (2024). | external_source | Source located by Astra (14 Dec): Liu et al. (2024) full text (Cardiff University repository), Table 3 p. 8: 96/486 academic tutoring after Double Reduction = 19.75%; primary and secondary pupils at one Guangzhou school. Table B8 cell now states the sample and table. |
| 62 | b | low | b-p1072-s00 | Table F5, frozen baseline column: Mean Shapley Teachers '+4.83' | original | +4.83 -> +4.82 (final_shapley.csv mean shapley_zone_gap 4.82497). |
| 63 | b | low | b-p1886-s02 | F7/F7b, F8 and D2-D3 scripts and aggregate outputs 'available from the author' | original | F7 and F8 from research/guangzhou-final/break_even_boarding_2026-12-06/; F7b and D3 from cfps_boarding_filter_2026-12-07/ (Bridge 7 Dec, re-executed byte-identical / all values reproduced); D2 regenerated in research/guangzhou-final/regenerated_2026-12-14/d2_shapley.py (gate 844/844, every cell reproduced). Evidence basis is original for F7, F7b, F8, D3 and regenerated for D2. |
| 29 | c | low |  | Bray, M. (1996). Counting the full cost: Parental and community financing of education in East Asia. The World Bank in collaboration with UNICEF. | not_applicable | Uncited entry deleted from 2026c bibliography. |
| 30 | c | low |  | Bray, M. (1999b). The private costs of public schooling: Household and community financing of primary education in Cambodia. UNESCO International Institute for Educational Planning (IIEP) in collaboration with UNICEF. https://unesdoc.unesco.org/ark:/48223/pf0000117632 | not_applicable | Uncited entry deleted from 2026c bibliography (Bray 1999a remains; letters are shared across the three papers). |
| 37 | c | low | c-p0209-s04 | Section 5.4 says the model 'under the ban' matches tutoring levels at both stages and gives senior-high tutoring 34.2%; Section 5.3 (c-p0206-s03) gives the frozen ensemble's senior-high tutoring as 34.1%. | original | 2026c now gives 34.1% under the ban and 34.2% without (final_arms / F14 outputs). |
| 38 | c | low | c-p0157-s10 | '15% to 16% of respondents say their school does not publish ranks' presented as a general caveat on CFPS rank reports. | original | Added grade-rank share: cfps_export_v14.json code-6 shares 2020/2022 class 14.8%/15.9%, grade 28.7%/26.0%. |
| 39 | c | low | c-p0003-s07 | Abstract: an effect of 0.6 SD comes 'within a conventional survey-error benchmark in 85% of settings'. | not_applicable | 'post-hoc' added in 2026c abstract and introduction. |

## False alarms

| # | Paper | Claim | Note |
|---|---|---|---|
| 2 | a | As he explains in Appendix D.2.2, | Linter false alarm (cleared by auditor). |
| 8 | a | Guangzhou Admissions Office. (2026a, June 5). 2026年广州市中考志愿填报准时结束 [2026 zhongkao applications closed on time]. https://gzzk.gz.gov.cn/zkzz/zkxx/zkzx/content/post | Linter false alarm (cleared by auditor). |
| 9 | a | Guangzhou Admissions Office. (2026b, April 27). 广州市招生考试委员会办公室关于做好2026年普通高中名额分配招生工作的通知 [Notice on 2026 quota allocation]. https://gzzk.gz.gov.cn/gkmlpt/content/1 | Linter false alarm (cleared by auditor). |
| 10 | a | Guangzhou Admissions Office. (2026c, February 28). 广州市招生考试委员会办公室关于做好2026年广州市高中阶段学校考试招生报名工作的通知 [Notice on 2026 senior-high admission registration], Attachment 1  | Linter false alarm (cleared by auditor). |
| 11 | a | Guangzhou Admissions Office. (2026e). 2026年广州市高中阶段学校招生报考指南 [2026 Guangzhou senior-high admissions guide]. https://gzzk.gz.gov.cn/attachment/8/8027/8027351/10816 | Linter false alarm (cleared by auditor). |
| 12 | a | Guangzhou Statistics Bureau. (2026a, May 10). 2025年广州市国民经济和社会发展统计公报 [2025 statistical communiqué]. https://tjj.gz.gov.cn/zzfwzq/tjkx/content/post_10804061.html | Linter false alarm (cleared by auditor). |
| 13 | a | Guangzhou Statistics Bureau. (2026b). Quarterly economic releases, Q1–Q3 2026 (per-capita disposable income). Q1: https://tjj.gz.gov.cn/stats_newtjyw/sjjd/conte | Linter false alarm (cleared by auditor). |
| 14 | a | Ministry of Education of the People’s Republic of China. (2026, July 28). 介绍国家助学贷款等学生资助工作情况[图文直播] [Press conference on national student loans and other student  | Linter false alarm (cleared by auditor). |
| 52 | a | Guangzhou Admissions Office references are lettered 2026a, 2026b, 2026c, 2026e (no 2026d). | Shared lettering across the companion papers (2026d in 2026b; Bray 1999a in 2026c). |
| 3 | b | ch is why the exact pipeline behind his Figure 1 matt | Linter false alarm (cleared by auditor). |
| 6 | b | QUESTIONS.md | Linter false alarm (cleared by auditor). |
| 19 | b | Guangdong Provincial Department of Finance, Guangdong Provincial Department of Education, Guangdong Provincial Department of Human Resources and Social Security | Linter false alarm (cleared by auditor). |
| 20 | b | Guangzhou Admissions Office. (2026a, June 5). 2026年广州市中考志愿填报准时结束 [2026 zhongkao applications closed on time]. https://gzzk.gz.gov.cn/zkzz/zkxx/zkzx/content/post | Linter false alarm (cleared by auditor). |
| 21 | b | Guangzhou Education Bureau. (2026a, June 15). 2025年广州市教育事业发展统计公报 [2025 statistical bulletin of education]. https://jyj.gz.gov.cn/gk/zfxxgkml/qt/tjsj/content/pos | Linter false alarm (cleared by auditor). |
| 22 | b | Guangzhou Statistics Bureau. (various years). Guangzhou statistical yearbook (2022 table 8-4; 2024 table 8-5; 2025 tables 8-1 to 8-9). https://tjj.gz.gov.cn/ | Linter false alarm (cleared by auditor). |
| 24 | b | Ministry of Education of the People’s Republic of China. (2026, July 28). 介绍国家助学贷款等学生资助工作情况[图文直播] [Press conference on national student loans and other student  | Linter false alarm (cleared by auditor). |
| 25 | b | New Express [新快报]. (2026, May 20). 广州中考民办学校今年利好多多 [New developments at Guangzhou private schools this year]. https://ep.ycwb.com/epaper/xkb/html/2026-05/20/cont | Linter false alarm (cleared by auditor). |
| 26 | b | Zhang, L. (2024). Can private tutoring improve academic performance? A meta-analysis based on 21 empirical studies. Frontiers of Education in China, 19(3), 335– | Linter false alarm (cleared by auditor). |
| 27 | b | Zhang, R., Huang, X., & Lü, H. (2012). 基于千户调查的广州城乡居民基尼系数分析 [Gini coefficients of Guangzhou urban and rural residents from a thousand-household survey]. 城市观察 [Ur | Linter false alarm (cleared by auditor). |
| 60 | b | D1 / Table D1: BAN_GRAD SD ratio 0.99 and 'DECAY 1.00, TEACH_ZONE 1.00, DYN_COMP 0.97'. | Table D1 uses population SDs: ratios 0.994, 0.985, 0.915, 1.004, 1.004 round exactly to the printed 0.99, 0.98, 0.91, 1.00, 1.00. |
| 31 | c | Guangzhou Admissions Office. (2026a, June 5). 2026年广州市中考志愿填报准时结束 [2026 zhongkao applications closed on time]. https://gzzk.gz.gov.cn/zkzz/zkxx/zkzx/content/post | Linter false alarm (cleared by auditor). |
| 32 | c | Guangzhou Admissions Office. (2026b, April 27). 广州市招生考试委员会办公室关于做好2026年普通高中名额分配招生工作的通知 [Notice on 2026 quota allocation]. https://gzzk.gz.gov.cn/gkmlpt/content/1 | Linter false alarm (cleared by auditor). |
| 33 | c | Guangzhou Admissions Office. (2026c, February 28). 广州市招生考试委员会办公室关于做好2026年广州市高中阶段学校考试招生报名工作的通知 [Notice on 2026 senior-high admission registration], Attachment 1  | Linter false alarm (cleared by auditor). |
| 34 | c | Guangzhou Education Bureau. (2026b). 广州市教育局关于印发2025年广州教育工作总结和2026年工作要点的通知 [2025 Guangzhou education work summary and 2026 work plan]. https://jyj.gz.gov.cn/gk/z | Linter false alarm (cleared by auditor). |
| 35 | c | Guangzhou Education Bureau (2026b) has no 2026a; Guangzhou Admissions Office series goes 2026a, b, c, e with no 2026d. | Letters are shared across the three companion papers: Admissions Office 2026d and Education Bureau 2026a are in 2026b. Consistent series lettering, no edit. |
