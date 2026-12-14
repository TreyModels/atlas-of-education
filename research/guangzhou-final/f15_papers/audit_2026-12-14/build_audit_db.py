"""Build the shared audit database for the three Guangzhou papers (Astra final, 14 Dec 2026).

Lean/tax-code style: every sentence is a row; every citation, cross-reference, file name and
number is extracted and resolved against what actually exists (bibliography entries, headings,
table/figure captions, files in the repo). Unresolved items become candidate findings
(verdict 'unreviewed') that the auditing agents classify as fault / intended / false_alarm.

Usage: python3 -I build_audit_db.py   (writes gz_audit.sqlite next to this script; refuses to overwrite
an existing DB that already has agent findings unless --force)
"""
import html, json, os, re, sqlite3, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
F15 = HERE.parent
REPO = F15.parents[2]
DB = HERE / "gz_audit.sqlite"
PAPERS = {
    "a": ("2026a", "Does the Sorting Machine Find Talent?"),
    "b": ("2026b", "Technical Companion"),
    "c": ("2026c", "Shadow Education Inside the Sorting Machine"),
}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"

SCHEMA = """
CREATE TABLE papers(paper_id TEXT PRIMARY KEY, label TEXT, title TEXT, file_clean TEXT, file_tracked TEXT,
  n_paragraphs INT, n_sentences INT);
CREATE TABLE abstracts(paper_id TEXT PRIMARY KEY, text TEXT);
CREATE TABLE paragraphs(para_id TEXT PRIMARY KEY, paper_id TEXT, idx INT, section TEXT, style TEXT,
  kind TEXT, table_idx INT, row INT, col INT, text TEXT);
CREATE TABLE sentences(sent_id TEXT PRIMARY KEY, paper_id TEXT, para_id TEXT, section TEXT, idx INT,
  kind TEXT, text TEXT, status TEXT DEFAULT 'unchecked', checked_by TEXT, checked_at TEXT, note TEXT);
CREATE TABLE anchors(paper_id TEXT, kind TEXT, label TEXT, para_id TEXT, text TEXT);
CREATE TABLE doc_tables(paper_id TEXT, table_idx INT, caption TEXT, row INT, col INT, text TEXT);
CREATE TABLE equations(eq_id INTEGER PRIMARY KEY, paper_id TEXT, para_id TEXT, source TEXT, text TEXT);
CREATE TABLE bibliography(bib_id TEXT PRIMARY KEY, paper_id TEXT, entry_idx INT, first_author TEXT,
  year TEXT, key TEXT, raw TEXT, n_citations INT DEFAULT 0);
CREATE TABLE citations(cite_id INTEGER PRIMARY KEY, sent_id TEXT, paper_id TEXT, raw TEXT, author TEXT,
  year TEXT, key TEXT, resolved_bib_id TEXT);
CREATE TABLE crossrefs(xref_id INTEGER PRIMARY KEY, sent_id TEXT, paper_id TEXT, raw TEXT, target_paper TEXT,
  kind TEXT, label TEXT, resolved INT);
CREATE TABLE file_refs(fref_id INTEGER PRIMARY KEY, sent_id TEXT, paper_id TEXT, name TEXT, n_repo_matches INT,
  repo_paths TEXT);
CREATE TABLE numbers(num_id INTEGER PRIMARY KEY, sent_id TEXT, paper_id TEXT, raw TEXT, value REAL);
CREATE TABLE repo_files(path TEXT PRIMARY KEY, name TEXT, bytes INT);
CREATE TABLE model_ranges(param TEXT, spec TEXT, source TEXT);
CREATE TABLE sources(path TEXT PRIMARY KEY, what TEXT);
CREATE TABLE findings(finding_id INTEGER PRIMARY KEY, paper_id TEXT, sent_id TEXT, agent TEXT,
  category TEXT, verdict TEXT, severity TEXT, claim TEXT, evidence TEXT, fix TEXT,
  created_at TEXT DEFAULT (datetime('now')));
CREATE INDEX s_p ON sentences(paper_id, status); CREATE INDEX c_k ON citations(key);
CREATE INDEX n_v ON numbers(value); CREATE INDEX f_p ON findings(paper_id, verdict);
CREATE VIEW unresolved AS
  SELECT 'citation' AS what, sent_id, paper_id, raw AS item FROM citations WHERE resolved_bib_id IS NULL
  UNION ALL SELECT 'crossref', sent_id, paper_id, raw FROM crossrefs WHERE resolved = 0
  UNION ALL SELECT 'file', sent_id, paper_id, name FROM file_refs WHERE n_repo_matches = 0
  UNION ALL SELECT 'uncited_bib', NULL, paper_id, raw FROM bibliography WHERE n_citations = 0;
CREATE VIEW progress AS SELECT paper_id, status, count(*) n FROM sentences GROUP BY 1, 2;
"""

ABBR = r"(?:et al|e\.g|i\.e|pp|p|vs|cf|Dr|No|Fig|approx|ca|Vol|ed|eds|Eq|St)"


def split_sentences(t):
    t = re.sub(r"\s+", " ", t).strip()
    if not t:
        return []
    protected = re.sub(rf"\b({ABBR})\.", lambda m: m.group(1) + "․", t)
    protected = re.sub(r"\b([A-Z])\.(?=\s?[A-Z]\.|\s[A-Z][a-z]+,)", lambda m: m.group(1) + "․", protected)
    parts = re.split(r"(?<=[.!?])[\)”\"’]?\s+(?=[A-Z0-9(“\"‘])", protected)
    return [p.replace("․", ".").strip() for p in parts if p.strip()]


def para_text(p):
    out = []
    for el in p.iter():
        if el.tag == W + "t" and el.text:
            out.append(el.text)
        elif el.tag == W + "tab":
            out.append("\t")
        elif el.tag == M + "t" and el.text:
            out.append(el.text)
    return html.unescape("".join(out)).strip()


def style_of(p):
    s = p.find(f"{W}pPr/{W}pStyle")
    return s.get(W + "val") if s is not None else ""


def walk_body(body):
    """Yield (kind, element, table_idx, row, col) in document order."""
    t_idx = -1
    for el in body:
        if el.tag == W + "p":
            yield "p", el, None, None, None
        elif el.tag == W + "tbl":
            t_idx += 1
            for r_i, tr in enumerate(el.iter(W + "tr")):
                for c_i, tc in enumerate(tr.findall(W + "tc")):
                    for p in tc.iter(W + "p"):
                        yield "cell", p, t_idx, r_i, c_i


SEC_RE = re.compile(r"^(?:(\d+(?:\.\d+)*)\.?\s+\S|([A-H]\d*[a-z]{0,2})\.\s+\S|Appendix\s+([A-H])\b)")
CAP_RE = re.compile(r"^(Table|Figure)\s+([A-Z]?\d+[a-z]{0,2}|[A-Z]\d*[a-z]{0,2})\b")


def anchors_for(paper, para_id, text, style):
    out = []
    head = style.lower().startswith(("heading", "title")) or (len(text) < 120 and SEC_RE.match(text))
    m = SEC_RE.match(text)
    if head and m:
        lab = next(g for g in m.groups() if g)
        out.append((paper, "section", lab, para_id, text[:120]))
    m = CAP_RE.match(text)
    if m:
        out.append((paper, m.group(1).lower(), m.group(2), para_id, text[:160]))
    return out


CITE_PAREN = re.compile(r"\(([^()]*?\b(?:1[89]|20)\d\d[a-z]?[^()]*)\)")
CITE_ONE = re.compile(r"([A-Z][A-Za-z’'\-]+(?:\s(?:[A-Z][A-Za-z’'\-]+))?)(?:\set al\.|,?\s(?:&|and)\s[A-Z][A-Za-z’'\-]+)?(?:,?\s[A-Z][A-Za-z’'\-]+)*,?\s((?:1[89]|20)\d\d[a-z]?(?:,\s?(?:1[89]|20)\d\d[a-z]?)*)")
CITE_NARR = re.compile(r"([A-Z][A-Za-z’'\-]+)(?:\set al\.|\s(?:&|and)\s[A-Z][A-Za-z’'\-]+)?(?:’s|'s)?\s\(((?:1[89]|20)\d\d[a-z]?(?:,\s?(?:1[89]|20)\d\d[a-z]?)*)[^)]*\)")
XREF = re.compile(r"(Sections?|§|Tables?|Figures?|Appendix|Panel)\s*((?:[A-H]?\d+(?:\.\d+)*[a-z]{0,2}|[A-H]\d*[a-z]{0,2}|F\d+[a-z]{0,2}))(?![\w.]*\d{4})")
TECH_SEC = re.compile(r"\b(?:Section|Table|F)\s?(F\d+[a-z]{0,2}|[A-G]\d+[a-z]?)\b")
FILE_RE = re.compile(r"\b([\w\-.]+\.(?:csv|json|py|md|zip|jsonl|ipynb|txt|R|do))\b")
NUM_RE = re.compile(r"(?<![\w.])[−\-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.])[−\-]?\d+(?:\.\d+)?(?:[eE×]\s?10[⁻\-]?\d+)?%?")
STOP = {"Table", "Figure", "Section", "Appendix", "In", "By", "From", "Since", "After", "Before", "The", "See",
        "CFPS", "Wave", "Panel", "SD", "Guangzhou", "China", "Between", "Until", "Around", "During", "Of", "And"}


def bib_entries(paras):
    """Paragraphs after a 'References' heading until the next top-level heading."""
    out, on = [], False
    for pid, text, style in paras:
        t = text.strip()
        if re.fullmatch(r"(References|Bibliography|Works cited)\.?", t, re.I):
            on = True
            continue
        if on:
            if not t:
                continue
            if (style.lower().startswith("heading") and not re.search(r"\(\d{4}", t)) or re.match(r"^(Appendix|Supplement)", t):
                on = False
                continue
            out.append((pid, t))
    return out


def bib_key(raw):
    m = re.match(r"\s*([^,(]+?)[,\s(]", raw)
    first = (m.group(1) if m else raw[:20]).strip()
    first = first.split()[-1] if first.lower().startswith(("van ", "de ")) is False and " " in first and not re.search(r"[一-鿿]", first) and len(first.split()) > 2 else first
    y = re.search(r"\((\d{4}[a-z]?|n\.d\.)", raw) or re.search(r"\b((?:19|20)\d\d[a-z]?)\b", raw)
    year = y.group(1) if y else ""
    return first, year, f"{first.split()[-1] if ' ' in first else first} {year}".strip()


def main():
    force = "--force" in sys.argv
    if DB.exists():
        c = sqlite3.connect(DB)
        try:
            n = c.execute("SELECT count(*) FROM findings WHERE agent NOT LIKE 'linter%'").fetchone()[0]
        except sqlite3.Error:
            n = 0
        c.close()
        if n and not force:
            sys.exit(f"{DB} has {n} agent findings; refusing to rebuild without --force")
        DB.unlink()
    con = sqlite3.connect(DB)
    con.executescript("PRAGMA journal_mode=WAL;" + SCHEMA)

    # repo file index (for dangling file references)
    for root, dirs, files in os.walk(REPO):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("node_modules", "__pycache__")]
        for f in files:
            p = Path(root) / f
            try:
                con.execute("INSERT OR IGNORE INTO repo_files VALUES(?,?,?)", (str(p.relative_to(REPO)), f, p.stat().st_size))
            except OSError:
                pass

    all_bib = {}
    for pid_short, (label, title) in PAPERS.items():
        clean = F15 / "final_2026-12-14/Clean" / f"{label}_clean.docx"
        tracked = F15 / "final_2026-12-14/Tracked" / f"{label}_tracked.docx"
        root = ET.fromstring(zipfile.ZipFile(clean).read("word/document.xml"))
        body = root.find(W + "body")
        section, idx, last_caption, raw_paras = "front", 0, {}, []
        for kind, p, t_idx, r, ccol in walk_body(body):
            text = para_text(p)
            st = style_of(p)
            pid = f"{pid_short}-p{idx:04d}"
            k = "body" if kind == "p" else "table_cell"
            if kind == "p" and (st.lower().startswith(("heading", "title")) or (len(text) < 120 and SEC_RE.match(text) and not text.endswith("."))):
                k, section = "heading", text[:100]
            if CAP_RE.match(text):
                k = "caption"
            con.execute("INSERT INTO paragraphs VALUES(?,?,?,?,?,?,?,?,?,?)", (pid, pid_short, idx, section, st, k, t_idx, r, ccol, text))
            for a in anchors_for(pid_short, pid, text, st):
                con.execute("INSERT INTO anchors VALUES(?,?,?,?,?)", a)
            if k == "caption" and text.startswith("Table"):
                last_caption["next"] = text[:200]
            if kind == "cell":
                cap = last_caption.get(t_idx) or last_caption.get("next", "")
                last_caption[t_idx] = cap
                con.execute("INSERT INTO doc_tables VALUES(?,?,?,?,?,?)", (pid_short, t_idx, cap, r, ccol, text))
            for om in p.iter(M + "oMath"):
                et = "".join(x.text or "" for x in om.iter(M + "t"))
                if et.strip():
                    con.execute("INSERT INTO equations(paper_id,para_id,source,text) VALUES(?,?,?,?)", (pid_short, pid, "omml", et))
            raw_paras.append((pid, text, st))
            if text and k != "table_cell":
                for j, s in enumerate(split_sentences(text) if k == "body" else [text]):
                    con.execute("INSERT INTO sentences(sent_id,paper_id,para_id,section,idx,kind,text) VALUES(?,?,?,?,?,?,?)",
                                (f"{pid}-s{j:02d}", pid_short, pid, section, j, k, s))
            elif text and k == "table_cell":
                con.execute("INSERT INTO sentences(sent_id,paper_id,para_id,section,idx,kind,text) VALUES(?,?,?,?,?,?,?)",
                            (f"{pid}-s00", pid_short, pid, section, 0, "table_cell", text))
            idx += 1
        # abstract
        texts = [t for _, t, _ in raw_paras]
        ab = ""
        for i, t in enumerate(texts):
            if t.strip().lower() == "abstract":
                ab = next((x for x in texts[i + 1:] if len(x) > 200), "")
                break
        con.execute("INSERT INTO abstracts VALUES(?,?)", (pid_short, ab))
        # bibliography
        bib_paras = {p for p, _ in bib_entries(raw_paras)}
        for i, (p, raw) in enumerate(bib_entries(raw_paras)):
            first, year, key = bib_key(raw)
            bid = f"{pid_short}-bib{i:03d}"
            con.execute("INSERT INTO bibliography(bib_id,paper_id,entry_idx,first_author,year,key,raw) VALUES(?,?,?,?,?,?,?)",
                        (bid, pid_short, i, first, year, key, raw))
            all_bib.setdefault(pid_short, {}).setdefault(key.lower(), bid)
        if bib_paras:
            con.execute(f"UPDATE sentences SET kind='reference' WHERE para_id IN ({','.join('?'*len(bib_paras))})", tuple(bib_paras))
        con.execute("INSERT INTO papers VALUES(?,?,?,?,?,?,(SELECT count(*) FROM sentences WHERE paper_id=?))",
                    (pid_short, label, title, str(clean.relative_to(REPO)), str(tracked.relative_to(REPO)), idx, pid_short))

    anchors = {(p, k, l.lower()) for p, k, l in con.execute("SELECT paper_id, kind, label FROM anchors")}
    names = {}
    for path, name in con.execute("SELECT path, name FROM repo_files"):
        names.setdefault(name, []).append(path)

    rows = con.execute("SELECT sent_id, paper_id, text, kind FROM sentences WHERE kind NOT IN ('reference','heading','caption')").fetchall()
    for sid, pp, text, kind in rows:
        # citations
        cites = []
        for grp in CITE_PAREN.findall(text):
            for piece in re.split(r";", grp):
                m = CITE_ONE.search(piece)
                if m and m.group(1).split()[0] not in STOP:
                    for y in re.split(r",\s?", m.group(2)):
                        cites.append((piece.strip(), m.group(1).split()[-1] if len(m.group(1).split()) == 1 else m.group(1).split()[0], y))
        for m in CITE_NARR.finditer(text):
            if m.group(1) not in STOP:
                for y in re.split(r",\s?", m.group(2)):
                    cites.append((m.group(0), m.group(1), y))
        seen = set()
        for raw, au, yr in cites:
            key = f"{au} {yr}"
            if key in seen:
                continue
            seen.add(key)
            res = all_bib.get(pp, {}).get(key.lower())
            con.execute("INSERT INTO citations(sent_id,paper_id,raw,author,year,key,resolved_bib_id) VALUES(?,?,?,?,?,?,?)",
                        (sid, pp, raw[:200], au, yr, key, res))
        # cross references
        for m in XREF.finditer(text):
            kind_ = {"sections": "section", "§": "section", "tables": "table", "figures": "figure", "appendix": "section", "panel": "panel"}.get(m.group(1).lower(), m.group(1).lower().rstrip("s"))
            if kind_ == "panel":
                continue
            window = text[max(0, m.start() - 40): m.end() + 5]
            tgt = pp
            mm = re.search(r"Menefee,?\s\(?2026([abc])", text[max(0, m.start() - 60): m.end() + 60])
            if mm:
                tgt = mm.group(1)
            lab = m.group(2).rstrip(".")
            ok = (tgt, kind_, lab.lower()) in anchors or (kind_ == "section" and (tgt, "section", lab.lower()) in anchors)
            # an F-section like F14r may be a heading in b
            if not ok and re.match(r"F\d", lab) and (("b", "section", lab.lower()) in anchors or ("b", "table", lab.lower()) in anchors):
                ok, tgt = True, "b"
            con.execute("INSERT INTO crossrefs(sent_id,paper_id,raw,target_paper,kind,label,resolved) VALUES(?,?,?,?,?,?,?)",
                        (sid, pp, window, tgt, kind_, lab, int(ok)))
        for m in FILE_RE.finditer(text):
            nm = m.group(1)
            hits = names.get(nm, [])
            con.execute("INSERT INTO file_refs(sent_id,paper_id,name,n_repo_matches,repo_paths) VALUES(?,?,?,?,?)",
                        (sid, pp, nm, len(hits), json.dumps(hits[:20])))
        for m in NUM_RE.finditer(text):
            raw = m.group(0)
            try:
                v = float(raw.replace("−", "-").replace(",", "").rstrip("%").split("×")[0].split("e")[0].split("E")[0])
            except ValueError:
                continue
            con.execute("INSERT INTO numbers(sent_id,paper_id,raw,value) VALUES(?,?,?,?)", (sid, pp, raw, v))
    # second-pass resolver: same paper, same year, and a capitalised word of the citation appears in the
    # bibliography entry's author part (text before its year); handles multi-author and organisational authors
    MONTHS = {"January","February","March","April","May","June","July","August","September","October","November","December"}
    bibs = con.execute("SELECT bib_id, paper_id, year, raw FROM bibliography").fetchall()
    for cid, pp, raw, yr in con.execute("SELECT cite_id, paper_id, raw, year FROM citations WHERE resolved_bib_id IS NULL").fetchall():
        words = [w.replace("’s", "").replace("'s", "") for w in re.findall(r"[A-Z][A-Za-z’'\-]+", raw.split(yr)[0])]
        words = [w for w in words if w not in STOP and w not in MONTHS]
        if not words:
            con.execute("DELETE FROM citations WHERE cite_id=?", (cid,))  # e.g. '18 May 2026': a date, not a citation
            continue
        cands = [(b, r) for b, p2, y2, r in bibs if p2 == pp and y2 == yr]
        def score(r):
            auth = r.split("(" + yr)[0]
            return sum(1 for w in words if re.search(r"\b" + re.escape(w) + r"\b", auth))
        best = sorted(((score(r), b) for b, r in cands), reverse=True)
        if best and best[0][0] > 0 and (len(best) == 1 or best[0][0] > best[1][0] or words[0] in bibs[[x[0] for x in bibs].index(best[0][1])][3].split("(")[0]):
            con.execute("UPDATE citations SET resolved_bib_id=? WHERE cite_id=?", (best[0][1], cid))
    con.execute("UPDATE bibliography SET n_citations=(SELECT count(*) FROM citations c WHERE c.resolved_bib_id=bibliography.bib_id)")
    # one sentence row per bibliography entry (do not split references on full stops)
    for pid, text in con.execute("SELECT DISTINCT p.para_id, p.text FROM paragraphs p JOIN sentences s ON s.para_id=p.para_id WHERE s.kind='reference'").fetchall():
        pp, sec = con.execute("SELECT paper_id, section FROM paragraphs WHERE para_id=?", (pid,)).fetchone()
        con.execute("DELETE FROM sentences WHERE para_id=?", (pid,))
        con.execute("INSERT INTO sentences(sent_id,paper_id,para_id,section,idx,kind,text) VALUES(?,?,?,?,?,?,?)", (pid + "-s00", pp, pid, sec, 0, "reference", text))
    con.execute("UPDATE papers SET n_sentences=(SELECT count(*) FROM sentences s WHERE s.paper_id=papers.paper_id)")
    # equations: Table C1/C2 cells that contain a formula
    con.execute("""INSERT INTO equations(paper_id, para_id, source, text)
        SELECT d.paper_id, NULL, substr(d.caption,1,9) || ' r' || d.row || 'c' || d.col, d.text FROM doc_tables d
        WHERE (d.caption LIKE 'Table C1%' OR d.caption LIKE 'Table C2%') AND (d.text LIKE '%=%' OR d.text LIKE '%Φ%' OR d.text LIKE '%·%')""")

    # model parameter ranges from the frozen model
    for rp in names.get("ranges.json", []):
        try:
            d = json.load(open(REPO / rp))
        except Exception:
            continue
        items = d.items() if isinstance(d, dict) else []
        for k, v in items:
            con.execute("INSERT INTO model_ranges VALUES(?,?,?)", (k, json.dumps(v)[:500], rp))

    srcs = {
        "research/guangzhou-final/f14/f14_ab.csv": "F14 A/B run-level (342 draws x arms); gap, gap10, R2zk, poor/rich rates, track_local_probit_gap, reg_*",
        "research/guangzhou-final/f14/f14_c.csv": "F14 C: 2,736 draw x PRE_EFF rows; 64 coalition gaps c{k}_gap and shapley_* columns",
        "research/guangzhou-final/f14/f14_summary.json": "F14 summary medians used in the papers",
        "research/guangzhou-final/f14r/f14r.csv": "F14r: 33,858 rows (draw, PRE_EFF, family lin/lin_indep/bot, value); rank_class22_*, rank_grade22_*, reg_*",
        "research/guangzhou-final/f14r/f14r_summary.json": "F14r summary (profiled losses etc.)",
        "research/guangzhou-final/f15_papers/evidence/cfps/cfps_export_v14.json": "CFPS aggregates only (2016/2020/2022), estimates, SEs, covariance. NEVER microdata.",
        "research/guangzhou-final/f15_papers/originals/Supplement/Guangzhou_Family_Split/guangzhou-final/summary.csv": "F13 splits A-G medians (all/screened/common x boarding)",
        "research/guangzhou-final/f15_papers/originals/Supplement/Guangzhou_Family_Split/guangzhou-final/splits.csv": "F13 run-level per draw x split x boarding",
        "research/guangzhou-final/f15_papers/reviews/astra_2026-12-14/f14r_chi2_bounds.py": "chi-squared 2 df benchmark script (5.99)",
        "research/guangzhou-final/f15_papers/reviews/astra_2026-12-14/replicate_astra_checks.py": "replicates Astra notebook checks",
        "research/guangzhou-final/f15_papers/out/VERIFY_NUMBERS.md": "earlier number verification, rounds 1-2",
        "research/guangzhou-final/f15_papers/out/2026a_CHANGELOG.md": "2026a change log with sources",
        "research/guangzhou-final/f15_papers/out/2026b_CHANGELOG.md": "2026b change log with sources",
        "research/guangzhou-final/f15_papers/out/2026c_CHANGELOG.md": "2026c change log with sources",
        "research/guangzhou-final/f15_papers/final_2026-12-14/Changes.txt": "Astra's summary of final edits",
        "research/guangzhou-final/f15_papers/evidence/yang": "Yang (2026) paper text, inventory, our docking",
        "research/guangzhou-final/f15_papers/yang_check": "aggregate CFPS check of Yang's imputation rule",
    }
    for k, v in srcs.items():
        con.execute("INSERT INTO sources VALUES(?,?)", (k, v))
    for rp in ("rev26_results_0_20480.csv", "final_shapley.csv", "final_arms.csv", "final_cutoff_summary.json", "final_ceiling_summary.json", "draws.csv", "gz_v5.py"):
        for path in names.get(rp, [])[:3]:
            con.execute("INSERT OR IGNORE INTO sources VALUES(?,?)", (path, "archived run output / model (found by name)"))

    # linter pass: candidate findings from unresolved items (agents classify these)
    con.execute("""INSERT INTO findings(paper_id,sent_id,agent,category,verdict,severity,claim,evidence,fix)
        SELECT paper_id, sent_id, 'linter', 'unresolved_'||what, 'unreviewed', NULL, item, NULL, NULL FROM unresolved""")
    con.commit()
    for r in con.execute("SELECT paper_id, kind, count(*) FROM sentences GROUP BY 1,2"):
        print(r)
    print("bib", con.execute("SELECT paper_id, count(*) FROM bibliography GROUP BY 1").fetchall())
    print("anchors", con.execute("SELECT paper_id, kind, count(*) FROM anchors GROUP BY 1,2").fetchall())
    print("citations resolved", con.execute("SELECT paper_id, sum(resolved_bib_id IS NOT NULL), count(*) FROM citations GROUP BY 1").fetchall())
    print("xrefs resolved", con.execute("SELECT paper_id, sum(resolved), count(*) FROM crossrefs GROUP BY 1").fetchall())
    print("file refs", con.execute("SELECT paper_id, sum(n_repo_matches>0), count(*) FROM file_refs GROUP BY 1").fetchall())
    print("equations", con.execute("SELECT paper_id, count(*) FROM equations GROUP BY 1").fetchall())
    print("linter findings", con.execute("SELECT paper_id, category, count(*) FROM findings GROUP BY 1,2").fetchall())
    con.close()


if __name__ == "__main__":
    main()
