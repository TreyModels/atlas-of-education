"""Write AUDIT_REPORT.md from gz_audit.sqlite (faults and needs_trey, by severity)."""
import sqlite3
c = sqlite3.connect("gz_audit.sqlite")
L = ["# Guangzhou papers: sentence-level audit (Astra final, 14 Dec 2026)", "",
     "Lean / US tax code style: every citation, cross-reference, file and number was resolved against what exists.",
     "Original audit by sonnet-a, sonnet-b, sonnet-c; resolutions 14 Dec 2026 by Claude Opus.",
     "Auditors: sonnet-a, sonnet-b, sonnet-c (one per paper); coordinator Claude Opus. Database: gz_audit.sqlite.", "",
     "## Coverage", "", "| Paper | Sentences checked | Fault | Needs Trey | False alarm |", "|---|---|---|---|---|"]
for p, in c.execute("SELECT paper_id FROM papers ORDER BY 1"):
    s = c.execute("SELECT sum(status='checked'), count(*) FROM sentences WHERE paper_id=?", (p,)).fetchone()
    v = dict(c.execute("SELECT verdict, count(*) FROM findings WHERE paper_id=? GROUP BY 1", (p,)).fetchall())
    L.append(f"| 2026{p} | {s[0]} / {s[1]} | {v.get('fault',0)} | {v.get('needs_trey',0)} | {v.get('false_alarm',0)} |")
L += ["", "Every main result recomputes from the run-level files (F13 splits, F14/F14r incl. the chi-squared counts",
      "290/210/1 and grade rank 237/22/0, Table 2/F9c, Shapley F1). The faults are mostly references to outputs that",
      "were never archived, or point to places that do not exist.", ""]
order = "CASE severity WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END"
cell = lambda x: str(x).replace("|", "/").replace("\n", " ")[:400]
L += ["## Resolution (14 Dec 2026)", "",
      "Corrections were applied to Astra's Clean papers (final_2026-12-14/Clean) by apply_corrections.py: corrected_2026-12-14/Clean",
      "and corrected_2026-12-14/Tracked (author Claude). Accept-all of each tracked file equals the clean file and reject-all equals",
      "Astra's text (checked paragraph by paragraph). EDIT_LOG.tsv lists every edit with its finding ID.", "",
      "Evidence basis: original = output archived at the time of the claim (recovered from git or the Bridge); reconstructed = Astra's",
      "independent 14 Dec reconstruction, re-executed here with identical outputs; regenerated = rerun on 14 Dec from the frozen design",
      "with a gate that reproduces archived metrics at 1e-12 (research/guangzhou-final/regenerated_2026-12-14/); external_source = primary",
      "document located by Astra on 14 Dec (OECD 2016 p. 8; 穗民〔2026〕78号; Liu et al. 2024 Table 3); unresolved = none of these.", "",
      "| Resolution | Evidence basis | Findings |", "|---|---|---|"]
for r in c.execute("SELECT resolution, evidence_basis, count(*) FROM findings GROUP BY 1,2 ORDER BY 1,2"):
    L.append("| " + " | ".join(str(x) for x in r) + " |")
L += ["", "Not tied to one finding: the reconstruction's scripts (F9a.py, F9bc.py, F10.py) were executed on the MacBook on 14 Dec",
      "(with Trey's permission): F10.csv and F9a.csv byte-identical, f9_replay.csv within 5.7e-14. The five-metric 10^-12 claim was",
      "checked against two fresh replays (f14_ab.csv base arm; boarding-channel baseline): max difference 0 in all 342 settings for",
      "T, S, S*, poor40, rich40. F7b and D3 originals re-executed with identical results; D2 regenerated, every cell reproduced.", ""]
for title, cond in [("Open findings", "resolution='open'"), ("Closed findings", "resolution='closed'")]:
    L += [f"## {title}", "", "| # | Paper | Sev | Sentence | Claim | Evidence basis | Resolution note |", "|---|---|---|---|---|---|---|"]
    for r in c.execute(f"SELECT finding_id, paper_id, coalesce(severity,''), coalesce(sent_id,''), claim, evidence_basis, resolution_note FROM findings WHERE {cond} ORDER BY {order}, paper_id, finding_id"):
        L.append("| " + " | ".join(cell(x) for x in r) + " |")
    L.append("")
L += ["## False alarms", "", "| # | Paper | Claim | Note |", "|---|---|---|---|"]
for r in c.execute("SELECT finding_id, paper_id, claim, resolution_note FROM findings WHERE resolution='false_alarm' ORDER BY paper_id, finding_id"):
    L.append("| " + " | ".join(cell(x)[:160] for x in r) + " |")
L.append("")
open("AUDIT_REPORT.md", "w").write("\n".join(L))
print("\n".join(L[:16]))
