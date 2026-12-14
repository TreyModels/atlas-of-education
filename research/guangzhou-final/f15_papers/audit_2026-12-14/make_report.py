"""Write AUDIT_REPORT.md from gz_audit.sqlite (faults and needs_trey, by severity)."""
import sqlite3
c = sqlite3.connect("gz_audit.sqlite")
L = ["# Guangzhou papers: sentence-level audit (Astra final, 14 Dec 2026)", "",
     "Lean / US tax code style: every citation, cross-reference, file and number was resolved against what exists.",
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
for title, cond in [("Needs Trey", "verdict='needs_trey'"), ("Faults", "verdict='fault'")]:
    L += [f"## {title}", "", "| # | Paper | Sev | Category | Sentence | Claim | Fix |", "|---|---|---|---|---|---|---|"]
    for r in c.execute(f"SELECT finding_id, paper_id, coalesce(severity,''), category, coalesce(sent_id,''), claim, coalesce(fix,'') FROM findings WHERE {cond} ORDER BY {order}, paper_id, finding_id"):
        cell = lambda x: str(x).replace("|", "/").replace("\n", " ")[:300]
        L.append("| " + " | ".join(cell(x) for x in r) + " |")
    L.append("")
open("AUDIT_REPORT.md", "w").write("\n".join(L))
print("\n".join(L[:16]))
