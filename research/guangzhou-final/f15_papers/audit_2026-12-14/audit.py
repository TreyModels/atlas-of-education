"""Helper for the auditing agents. Writes to gz_audit.sqlite safely (busy timeout, parameterised).

  python3 -I audit.py sql "SELECT ..."                       # read-only query, prints rows (max 400)
  python3 -I audit.py next --paper c [--n 40]                # next unchecked sentences, in document order
  python3 -I audit.py done --agent sonnet-c --ids c-p0004-s00 c-p0004-s01 [--note "..."]
  python3 -I audit.py done --agent sonnet-b --para-range b-p0300 b-p0420   # e.g. a whole table
  python3 -I audit.py finding --agent sonnet-c --paper c --sent c-p0004-s03 --category number_mismatch \
        --verdict fault --severity high --claim "..." --evidence "..." --fix "..."
  python3 -I audit.py classify --id 12 --agent sonnet-c --verdict false_alarm --evidence "..."
  python3 -I audit.py progress
"""
import argparse, sqlite3, sys
from pathlib import Path

DB = Path(__file__).resolve().parent / "gz_audit.sqlite"
CATS = {"dangling_reference", "obsolete_reference", "citation_unresolved", "bib_uncited", "citation_mismatch",
        "number_untraceable", "number_mismatch", "arithmetic", "cross_paper_inconsistency", "definition_drift",
        "parameter_mismatch", "equation_mismatch", "overclaim", "internal_contradiction", "style", "other"}
VERDICTS = {"fault", "intended", "false_alarm", "needs_trey"}
SEV = {"high", "medium", "low"}


def con():
    c = sqlite3.connect(DB, timeout=60)
    c.execute("PRAGMA busy_timeout=60000")
    return c


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    q = sp.add_parser("sql"); q.add_argument("query"); q.add_argument("params", nargs="*")
    n = sp.add_parser("next"); n.add_argument("--paper", required=True); n.add_argument("--n", type=int, default=40)
    d = sp.add_parser("done"); d.add_argument("--agent", required=True); d.add_argument("--ids", nargs="*", default=[])
    d.add_argument("--para-range", nargs=2); d.add_argument("--note")
    f = sp.add_parser("finding")
    for k in ("agent", "paper", "category", "verdict", "claim"):
        f.add_argument("--" + k, required=True)
    for k in ("sent", "severity", "evidence", "fix"):
        f.add_argument("--" + k)
    cl = sp.add_parser("classify"); cl.add_argument("--id", type=int, required=True); cl.add_argument("--agent", required=True)
    cl.add_argument("--verdict", required=True); cl.add_argument("--evidence", required=True)
    cl.add_argument("--severity"); cl.add_argument("--category"); cl.add_argument("--fix")
    sp.add_parser("progress")
    a = ap.parse_args()
    c = con()
    if a.cmd == "sql":
        if not a.query.lstrip().lower().startswith(("select", "with", "pragma table_info")):
            sys.exit("sql is read-only; use finding/classify/done to write")
        cur = c.execute(a.query, a.params)
        print(" | ".join(x[0] for x in cur.description))
        for i, r in enumerate(cur):
            if i >= 400:
                print("... truncated at 400 rows"); break
            print(" | ".join("" if v is None else str(v) for v in r))
    elif a.cmd == "next":
        for r in c.execute("SELECT sent_id, kind, section, text FROM sentences WHERE paper_id=? AND status='unchecked' "
                           "ORDER BY sent_id LIMIT ?", (a.paper, a.n)):
            print(f"{r[0]} [{r[1]}] {{{(r[2] or '')[:50]}}} {r[3]}")
    elif a.cmd == "done":
        if a.para_range:
            cur = c.execute("UPDATE sentences SET status='checked', checked_by=?, checked_at=datetime('now'), note=? "
                            "WHERE para_id BETWEEN ? AND ? AND paper_id=substr(?,1,1)", (a.agent, a.note, *a.para_range, a.para_range[0]))
        else:
            cur = c.executemany("UPDATE sentences SET status='checked', checked_by=?, checked_at=datetime('now'), note=? WHERE sent_id=?",
                                [(a.agent, a.note, i) for i in a.ids])
        c.commit(); print("marked", cur.rowcount)
    elif a.cmd == "finding":
        if a.category not in CATS or a.verdict not in VERDICTS or (a.severity and a.severity not in SEV):
            sys.exit(f"category in {sorted(CATS)}; verdict in {sorted(VERDICTS)}; severity in {sorted(SEV)}")
        cur = c.execute("INSERT INTO findings(paper_id,sent_id,agent,category,verdict,severity,claim,evidence,fix) VALUES(?,?,?,?,?,?,?,?,?)",
                        (a.paper, a.sent, a.agent, a.category, a.verdict, a.severity, a.claim, a.evidence, a.fix))
        c.commit(); print("finding", cur.lastrowid)
    elif a.cmd == "classify":
        if a.verdict not in VERDICTS:
            sys.exit(f"verdict in {sorted(VERDICTS)}")
        c.execute("UPDATE findings SET verdict=?, evidence=?, severity=coalesce(?,severity), category=coalesce(?,category), "
                  "fix=coalesce(?,fix), agent=agent||' > '||? WHERE finding_id=?",
                  (a.verdict, a.evidence, a.severity, a.category, a.fix, a.agent, a.id))
        c.commit(); print("classified", a.id)
    elif a.cmd == "progress":
        for r in c.execute("SELECT paper_id, status, count(*) FROM sentences GROUP BY 1,2"):
            print(*r)
        for r in c.execute("SELECT paper_id, verdict, count(*) FROM findings GROUP BY 1,2"):
            print("findings", *r)


if __name__ == "__main__":
    main()
