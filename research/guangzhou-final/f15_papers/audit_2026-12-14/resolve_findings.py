"""Record the 14 Dec 2026 resolution of every finding in gz_audit.sqlite.

resolution: closed (corrected in corrected_2026-12-14/), false_alarm, open.
evidence_basis: original (archived output from the time of the claim), reconstructed (independent 14 Dec
reconstruction), unresolved (no archived or reconstructed evidence), not_applicable (text-only fix or false alarm).
Idempotent. Usage: python3 -I resolve_findings.py
"""
import sqlite3
from pathlib import Path
db = sqlite3.connect(Path(__file__).with_name("gz_audit.sqlite"))
cols = [r[1] for r in db.execute("PRAGMA table_info(findings)")]
for c in ("resolution", "evidence_basis", "resolution_note"):
    if c not in cols:
        db.execute(f"ALTER TABLE findings ADD COLUMN {c} TEXT")

# Finding 50: restore the auditor's original evidence (overwritten in error on 14 Dec, recovered from the sonnet-a transcript).
db.execute("""UPDATE findings SET claim=?, evidence=?, fix=? WHERE finding_id=50""", (
    "and roughly 18% in the earlier PISA 2015 cycle that included Guangdong",
    "No citation and no bibliography entry for PISA 2015 (the only OECD entry is 2019, PISA 2018 vol. II). The figure is not in 2026b either. The 2026-12-04 paper audit already noted the OECD B-S-J-Z figure could not be checked.",
    "Cite the OECD PISA 2015 volume and table that gives the 18% (and say B-S-J-G), or delete the clause."))

DEST = "research/guangzhou-final/decile_destinations/ (Bridge 8 Dec 2026, byte-identical; git ac85759c earlier version)"
RECON = "research/guangzhou-final/f9_f10_reconstructed/ (independent reconstruction, 14 Dec 2026; re-executed on the MacBook 14 Dec: F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14)"
FIVE = "Five-metric agreement (T, S, S*, poor40, rich40) checked against final_arms.csv: f14_ab.csv base arm and boarding_channel_check baseline both max |diff| = 0 in 342/342 (original 12 Dec audit output not located)."
BE = "research/guangzhou-final/break_even_boarding_2026-12-06/ (Bridge attachment 5 Dec 2026, byte-identical)"
R = {
 1:  ("closed", "not_applicable", "Duplicate of 50 (linter). Clause deleted in 2026a."),
 4:  ("closed", "not_applicable", "'Sections D2–D3' -> 'Tables D2–D3' (b-p1886-s02)."),
 5:  ("closed", "reconstructed", "b-p1234-s03 now says the 12 Dec zip is unlocated and cites the reconstruction. " + RECON + ". " + FIVE),
 7:  ("closed", "reconstructed", "b-p1890-s02 now cites the reconstruction and says the original is unlocated. " + RECON),
 15: ("closed", "not_applicable", "Uncited entry deleted from 2026b bibliography."),
 16: ("closed", "not_applicable", "Uncited entry deleted from 2026b bibliography."),
 17: ("closed", "not_applicable", "Uncited entry deleted from 2026b bibliography."),
 18: ("closed", "not_applicable", "Uncited entry deleted from 2026b bibliography."),
 23: ("closed", "not_applicable", "Uncited entry deleted from 2026b bibliography."),
 28: ("closed", "not_applicable", "Uncited entry deleted from 2026b bibliography."),
 29: ("closed", "not_applicable", "Uncited entry deleted from 2026c bibliography."),
 30: ("closed", "not_applicable", "Uncited entry deleted from 2026c bibliography (Bray 1999a remains; letters are shared across the three papers)."),
 35: ("false_alarm", "not_applicable", "Letters are shared across the three companion papers: Admissions Office 2026d and Education Bureau 2026a are in 2026b. Consistent series lettering, no edit."),
 36: ("closed", "regenerated", "Regenerated in research/guangzhou-final/regenerated_2026-12-14/extreme_decile_and_T.py (gate 342/342 vs final_arms.csv at 1e-12): paired median gap change -2.81 (no tutoring), -23.93 (no home). Text correct; 2026b provenance now cites the file."),
 37: ("closed", "original", "2026c now gives 34.1% under the ban and 34.2% without (final_arms / F14 outputs)."),
 38: ("closed", "original", "Added grade-rank share: cfps_export_v14.json code-6 shares 2020/2022 class 14.8%/15.9%, grade 28.7%/26.0%."),
 39: ("closed", "not_applicable", "'post-hoc' added in 2026c abstract and introduction."),
 40: ("closed", "original", "'retained 354 settings, 329 of them among the original 342'."),
 41: ("closed", "original", "'bracketing' replaced; sentence now calls the r² figures preliminary small-sample estimates and gives the design-based 0.014–0.033 from 2026b Section F14a."),
 42: ("closed", "original", "Destinations source restored to " + DEST + ": t10_20_poor10 35.08, t20_40_poor10 18.10, t10_20_rich10 9.14 (the 9.1%), t20_40_rich10 0.98. Cited in 2026b data-provenance sentence."),
 43: ("closed", "regenerated", "Regenerated in research/guangzhou-final/regenerated_2026-12-14/extreme_decile_and_T.py: median T 1.588-1.784 across the eight F9a interventions, baseline 1.725; same cohorts as F9a.csv (gap changes equal to 3e-14). Source line now cites the regeneration."),
 44: ("closed", "not_applicable", "'Table F13b' -> 'Section F13b' (values are in the F13 text and supplement summary.csv: 57.58, 25.28)."),
 45: ("closed", "not_applicable", "Gap labelled '40/40'."),
 46: ("closed", "original", "Fade-out defined: DECAY above 0.7 / below 0.3. Recomputed medians from rev26_results + final_arms: 0.960 (n=85) and 1.102 (n=110)."),
 47: ("closed", "not_applicable", "'post-hoc' added."),
 48: ("closed", "not_applicable", "Row label -> 'Calibration B (CIEFR quartile ratio dropped)', matching the text."),
 49: ("closed", "original", "Checksum claim replaced with 'archived admission metrics were reproduced in all 342 retained settings'. " + FIVE),
 50: ("closed", "external_source", "Source located by Astra (14 Dec): OECD (2016) PISA 2015 Results in Focus, p. 8, Snapshot of equity: B-S-J-G (China) 18% of science variance explained by SES. Clause restored with subject, jurisdictions and citation; OECD (2016) added to the 2026a bibliography."),
 51: ("closed", "external_source", "Source located by Astra (14 Dec): Guangzhou notice 穗民〔2026〕78号, 29 May 2026, ¥1,327 per person per month; x 3 x 12 = ¥47,772. Citation and bibliography entry added to 2026a."),
 52: ("false_alarm", "not_applicable", "Shared lettering across the companion papers (2026d in 2026b; Bray 1999a in 2026c)."),
 53: ("closed", "reconstructed", "F10 now points to the reconstruction in Section G2. " + RECON),
 54: ("closed", "original", "F9c note now says research/guangzhou-regression/ is unlocated and cites Guangzhou_Seasonal_Audit.zip full.csv/demand.csv (mean shortfall 0.0767, residual -0.07577 recomputed) and the reconstruction's f9_replay.csv."),
 55: ("closed", "reconstructed", "F10 values reproduced by the reconstruction's F10.csv (47.71, 88.88, 40.37, 16.19-60.98). " + RECON),
 56: ("closed", "not_applicable", "'unimplemented' -> 'coded but off by default'."),
 57: ("closed", "original", "C1 stage 5 now states the mean over academic pupils and adds the holiday base_h line, matching gz_v5.py lines 309-310."),
 58: ("closed", "not_applicable", "Row relabelled 'Reconstructed rule ... not his code'."),
 59: ("closed", "original", "G1 now says the F14 files and gz_v5r.py are in the repository on claude/guangzhou-v2."),
 60: ("false_alarm", "original", "Table D1 uses population SDs: ratios 0.994, 0.985, 0.915, 1.004, 1.004 round exactly to the printed 0.99, 0.98, 0.91, 1.00, 1.00."),
 61: ("closed", "external_source", "Source located by Astra (14 Dec): Liu et al. (2024) full text (Cardiff University repository), Table 3 p. 8: 96/486 academic tutoring after Double Reduction = 19.75%; primary and secondary pupils at one Guangzhou school. Table B8 cell now states the sample and table."),
 62: ("closed", "original", "+4.83 -> +4.82 (final_shapley.csv mean shapley_zone_gap 4.82497)."),
 63: ("closed", "original", "F7 and F8 from research/guangzhou-final/break_even_boarding_2026-12-06/; F7b and D3 from cfps_boarding_filter_2026-12-07/ (Bridge 7 Dec, re-executed byte-identical / all values reproduced); D2 regenerated in research/guangzhou-final/regenerated_2026-12-14/d2_shapley.py (gate 844/844, every cell reproduced). Evidence basis is original for F7, F7b, F8, D3 and regenerated for D2."),
}
for fid, (res, basis, note) in R.items():
    db.execute("UPDATE findings SET resolution=?, evidence_basis=?, resolution_note=? WHERE finding_id=?", (res, basis, note, fid))
    if res == "false_alarm":
        db.execute("UPDATE findings SET verdict='false_alarm' WHERE finding_id=?", (fid,))
db.execute("UPDATE findings SET resolution='false_alarm', evidence_basis='not_applicable', resolution_note=coalesce(resolution_note,'Linter false alarm (cleared by auditor).') WHERE verdict='false_alarm' AND resolution IS NULL")
db.commit()
left = db.execute("SELECT finding_id FROM findings WHERE resolution IS NULL").fetchall()
print("unassigned:", left)
for r in db.execute("SELECT resolution, evidence_basis, count(*) FROM findings GROUP BY 1,2"): print(r)
