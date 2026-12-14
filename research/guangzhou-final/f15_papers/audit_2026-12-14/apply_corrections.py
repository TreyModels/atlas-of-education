"""Apply the 14 Dec audit corrections to Astra's clean papers as tracked changes (author Claude) and as clean copies.

Base: final_2026-12-14/Clean/2026{a,b,c}_clean.docx (Astra's accepted text). Output: corrected_2026-12-14/{Tracked,Clean}/.
Each edit names its finding ID. Every old string must occur exactly once in the document text, inside one paragraph.
Usage: python3 -I apply_corrections.py
"""
import html, re, shutil, subprocess, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
F15 = HERE.parent
OUT = F15 / "corrected_2026-12-14"
AUTHOR, DATE = "Claude", "2026-12-14T00:00:00Z"

EDITS = {
    "a": [
        (50, " (and roughly 18% in the earlier PISA 2015 cycle that included Guangdong)",
             " (and 18% of science-score variance for Beijing, Shanghai, Jiangsu and Guangdong in the earlier PISA 2015 cycle; OECD, 2016, p. 8)"),
        (51, "(dibao, ¥47,772).", "(dibao, ¥47,772: ¥1,327 per person per month; Guangzhou Civil Affairs Bureau, 2026)."),
        (40, "retained 329 of the original 342 settings when", "retained 354 settings, 329 of them among the original 342, when"),
        (41, "r² = 18.8% (2022 mathematics, n = 72), bracketing the frozen 8%–17% window",
             "r² = 18.8% (2022 mathematics, n = 72). These preliminary national figures from small samples straddle the frozen 8%–17% window; a later design-based export gives an R² on log income of only 0.014–0.033 for the 2016 tests at ages 12 to 15 (Menefee, 2026b, Section F14a)"),
        (44, "the median gap fell from 57.58 to 25.28 points (Menefee, 2026b, Table F13b)",
             "the median gap fell from 57.58 to 25.28 points (Menefee, 2026b, Section F13b)"),
        (45, "The median placement gap among pupils in the top tenth fell from 34.90 to 13.99 points.",
             "The median 40/40 placement gap among pupils in the top tenth fell from 34.90 to 13.99 points."),
        (46, "the median S is 0.96 with strong fade-out and 1.10 with weak fade-out.",
             "the median S is 0.96 with strong fade-out (DECAY above 0.7) and 1.10 with weak fade-out (DECAY below 0.3)."),
        (47, "it stays within a conventional survey-error benchmark in 85% of settings",
             "it stays within a conventional, post-hoc survey-error benchmark in 85% of settings"),
        (48, "Yang (2026) CFPS Calibration B (income gap)", "Yang (2026) CFPS Calibration B (CIEFR quartile ratio dropped)"),
        (43, "Source: Menefee (2026b), Table F9a.",
             "Source: Menefee (2026b), Table F9a; T medians from the same runs, regenerated on 14 December 2026."),
        (49, "Every simulated quantity was executed directly in Python and verified against archived checksums;",
             "The simulations were executed directly in Python, and the archived admission metrics were reproduced in all 342 retained settings;"),
    ],
    "b": [
        (4, "calibration-screen Shapley checks (Sections D2–D3)", "calibration-screen Shapley checks (Tables D2–D3)"),
        (5, "The audit is archived separately in Guangzhou_additional_analyses_2026-12-12.zip.",
            "The original archive, Guangzhou_additional_analyses_2026-12-12.zip, has not been located. An independent reconstruction dated 14 December 2026 (research/guangzhou-final/f9_f10_reconstructed/) reproduces Table F9a, the F9b medians and counts, and the F10 results, and re-execution on 14 December 2026 returned the same outputs; it checks baseline gaps rather than these five metrics. Two separate fresh replays, the F14 baseline arm and the boarding-channel check (Section F7), reproduce T, S, S*, poor40 and rich40 exactly in all 342 settings."),
        (7, "The accompanying archive Guangzhou_additional_analyses_2026-12-12.zip includes both the F9 audit and F10 standardisation script and per-setting results.",
            "The original archive, Guangzhou_additional_analyses_2026-12-12.zip, has not been located; the independent reconstruction of 14 December 2026 (research/guangzhou-final/f9_f10_reconstructed/: F9a.py, F9bc.py and F10.py with their per-setting outputs) reproduces the F9 and F10 results and returned the same outputs when re-executed on 14 December 2026."),
        (53, "The script and per-setting outputs are in the separate F10 archive identified in Section G1.",
             "The script and per-setting outputs are in the independent reconstruction identified in Section G2."),
        (54, "Under research/guangzhou-regression/, decompose.py reads audit_reference.csv and uses the frozen guangzhou-wp-2026-12-04 source. The README gives replay instructions. The script checks decomposition.csv (one row per setting and demand specification) and summary.csv against regenerated results at absolute tolerance 10⁻¹².",
             "That package (research/guangzhou-regression/) has not been located. The per-setting shortfalls and residuals for each demand specification are in Guangzhou_Seasonal_Audit.zip (guangzhou-final/full.csv and demand.csv), and the independent reconstruction of 14 December 2026 (f9_replay.csv) reproduces the decomposition."),
        (42, "extreme-decile baseline rates (44.3% and 89.7%) from rev26_results_0_20480.csv;",
             "extreme-decile baseline rates (44.3% and 89.7%) from rev26_results_0_20480.csv; destinations of able pupils in the poorest and richest tenths (35.1% and 9.1% in the next tenth) from decile_destinations_summary.json (8 December 2026, research/guangzhou-final/decile_destinations/);"),
        (56, "(the three unimplemented policy levers are inactive)", "(the three policy levers, coded but off by default, are inactive)"),
        (57, "base_t,i = clip(term_share_i·tw_i/mean(tw) + INSURE·term_share_i·gap_i, 0, 1) (day pupils 3× boarders under BOARD_LINK);",
             "base_t,i = clip(term_share_i·tw_i/mean_acad(tw) + INSURE·term_share_i·gap_i, 0, 1) (day pupils 3× boarders under BOARD_LINK; mean_acad is the mean over academic pupils); base_h,i = clip(HOL_SHARE·tw_i/mean_acad(tw) + INSURE·HOL_SHARE·gap_i, 0, 1);"),
        (61, "19.75% at one Guangzhou school; 20.1% nationally in 2025",
             "19.75% (96 of 486 parents of primary and secondary pupils at one Guangzhou school; academic tutoring after Double Reduction; Liu et al., 2024, Table 3); 20.1% nationally in 2025"),
        (58, "His imputation rule, residual missing excluded (sensitivity only)", "Reconstructed rule, residual missing excluded (sensitivity only, not his code)"),
        (59, "and the modified simulator (gz_v5r.py) will accompany the public replication release.",
             "and the modified simulator (gz_v5r.py) are in the repository on branch claude/guangzhou-v2 and will accompany the public replication release."),
        (62, "+14.35 / +4.83", "+14.35 / +4.82"),
        (36, "paired extreme-decile counterfactuals (poor10 under no-tutoring and no-home),",
             "paired extreme-decile counterfactuals (poor10 and the rich10 − poor10 gap under no-tutoring and no-home; regenerated on 14 December 2026 in research/guangzhou-final/regenerated_2026-12-14/),"),
        (63, "(scripts and aggregate outputs available from the author; the frozen release is unchanged)",
             "(scripts and aggregate outputs are archived under research/guangzhou-final/: F7 and F8 in break_even_boarding_2026-12-06/, F7b and D3 in cfps_boarding_filter_2026-12-07/, and D2, regenerated on 14 December 2026, in regenerated_2026-12-14/; the frozen release is unchanged)"),
    ],
    "c": [
        (39, "0.6 standard deviations within a conventional survey-error benchmark", "0.6 standard deviations within a conventional, post-hoc survey-error benchmark"),
        (39, "0.6 SD stays within a conventional survey-error benchmark", "0.6 SD stays within a conventional, post-hoc survey-error benchmark"),
        (37, "Any senior-high tutoring among academic pupils is 34.2% against", "Any senior-high tutoring among academic pupils is 34.1% (34.2% without the ban) against"),
        (38, "15% to 16% of respondents say their school does not publish ranks.",
             "15% to 16% of respondents say their school does not publish class ranks, and 26% to 29% report no published grade rank."),
    ],
}
INSERT_BIB = {  # finding id, unique prefix of an existing reference, 'before'|'after', new reference text
    "a": [(50, "OECD. (2019). PISA 2018 results", "before",
           "OECD. (2016). PISA 2015 results in focus. OECD Publishing. https://www.oecd.org/pisa/pisa-2015-results-in-focus.pdf"),
          (51, "Guangzhou Admissions Office. (2026e)", "after",
           "Guangzhou Civil Affairs Bureau. (2026, May 29). 穗民〔2026〕78号 [Notice setting the Guangzhou minimum livelihood guarantee at ¥1,327 per person per month]. Guangzhou Municipal People's Government.")],
}
DELETE_BIB = {  # finding id, unique prefix of the reference paragraph
    "b": [(15, "Bray, M. (2014). The impact of shadow education"), (16, "Bray, M. (2017). Schooling and its supplements"),
          (17, "Bray, M., Kobakhidze, M. N., Liu, J., & Zhang, W. (2016)"), (18, "Chan, C., & Bray, M. (2014)"),
          (23, "Liu, H. (2024). Meritocracy"), (28, "Zhang, W., & Bray, M. (2018)")],
    "c": [(29, "Bray, M. (1996). Counting the full cost"), (30, "Bray, M. (1999b). The private costs")],
}

RUN = re.compile(r"<w:r(?:\s[^>]*)?>.*?</w:r>", re.S)
PARA = re.compile(r"<w:p(?:\s[^>]*)?>.*?</w:p>", re.S)
_id = [900000]


def nid():
    _id[0] += 1
    return _id[0]


def run_parts(r):
    m = re.match(r"(<w:r(?:\s[^>]*)?>)(.*)</w:r>$", r, re.S)
    head, body = m.group(1), m.group(2)
    rpr = re.match(r"\s*(<w:rPr>.*?</w:rPr>|<w:rPr/>)", body, re.S)
    rpr_s = rpr.group(1) if rpr else ""
    rest = body[len(rpr.group(0)):] if rpr else body
    ts = re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>|<w:t\s*/>", rest, re.S)
    only_text = re.fullmatch(r"(\s*(<w:t(?:\s[^>]*)?>.*?</w:t>|<w:t\s*/>)\s*)*", rest, re.S) is not None
    return head, rpr_s, html.unescape("".join(t or "" for t in ts)), only_text


def mk_run(head, rpr, text, deleted=False):
    tag = "w:delText" if deleted else "w:t"
    return f'{head}{rpr}<{tag} xml:space="preserve">{html.escape(text, quote=False)}</{tag}></w:r>'


def ptext(p):
    return "".join(run_parts(r)[2] for r in RUN.findall(p) if "<w:t" in r)


def edit_para(p, old, new, tracked):
    runs = [(m.start(), m.end(), m.group(0)) for m in RUN.finditer(p)]
    # ignore runs nested inside existing ins/del (none expected in Astra's clean base)
    texts, spans, pos = [], [], 0
    for s, e, r in runs:
        t = run_parts(r)[2] if "<w:t" in r else ""
        spans.append((pos, pos + len(t)))
        texts.append(t)
        pos += len(t)
    full = "".join(texts)
    assert full.count(old) == 1, ("paragraph match", old[:60])
    a, b = full.index(old), full.index(old) + len(old)
    hit = [i for i, (x, y) in enumerate(spans) if x < b and y > a]
    out, last = [], 0
    first_rpr, first_head = None, None
    for k, i in enumerate(hit):
        s, e, r = runs[i]
        head, rpr, t, only = run_parts(r)
        assert only, ("run has non-text content", old[:60])
        x, y = spans[i]
        pre, mid, post = t[: max(a - x, 0)], t[max(a - x, 0): min(b, y) - x], t[min(b, y) - x:]
        if first_rpr is None:
            first_rpr, first_head = rpr, head
        seg = ""
        if pre:
            seg += mk_run(head, rpr, pre)
        if mid:
            if tracked:
                seg += f'<w:del w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}">{mk_run(head, rpr, mid, True)}</w:del>'
        if k == len(hit) - 1 and new:
            ins = mk_run(first_head, first_rpr, new)
            seg += f'<w:ins w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}">{ins}</w:ins>' if tracked else ins
        if post:
            seg += mk_run(head, rpr, post)
        out.append((s, e, seg))
    res, cur = [], 0
    for s, e, seg in out:
        res.append(p[cur:s]); res.append(seg); cur = e
    res.append(p[cur:])
    return "".join(res)


def delete_para(p, tracked):
    if not tracked:
        return ""
    mark = f'<w:del w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"/>'
    if "<w:pPr>" in p:
        if re.search(r"<w:pPr>.*?<w:rPr>", p, re.S) and re.search(r"<w:rPr>.*?</w:pPr>", p, re.S):
            p = re.sub(r"(<w:pPr>.*?<w:rPr>)", r"\1" + mark, p, count=1, flags=re.S)
        else:
            p = p.replace("</w:pPr>", f"<w:rPr>{mark}</w:rPr></w:pPr>", 1)
    else:
        p = re.sub(r"(<w:p(?:\s[^>]*)?>)", r"\1" + f"<w:pPr><w:rPr>{mark}</w:rPr></w:pPr>", p, count=1)

    def wrap(m):
        r = m.group(0)
        if "<w:t" not in r:
            return r
        head, rpr, t, only = run_parts(r)
        return f'<w:del w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}">{mk_run(head, rpr, t, True)}</w:del>'
    return RUN.sub(wrap, p)


def insert_para(anchor, text, tracked):
    ppr = re.search(r"<w:pPr>.*?</w:pPr>", anchor, re.S)
    ppr = ppr.group(0) if ppr else "<w:pPr></w:pPr>"
    first = RUN.search(anchor).group(0)
    head, rpr, _, _ = run_parts(first)
    run = mk_run(head, rpr, text)
    if tracked:
        mark = f'<w:ins w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"/>'
        if "<w:rPr>" in ppr:
            ppr = ppr.replace("<w:rPr>", "<w:rPr>" + mark, 1) if re.search(r"<w:rPr>.*?</w:pPr>", ppr, re.S) else ppr
        else:
            ppr = ppr.replace("</w:pPr>", f"<w:rPr>{mark}</w:rPr></w:pPr>")
        run = f'<w:ins w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}">{run}</w:ins>'
    ptag = re.match(r"<w:p(?:\s[^>]*)?>", anchor).group(0)
    ptag = re.sub(r'\sw14:(paraId|textId)="[^"]*"', "", ptag)
    return f"{ptag}{ppr}{run}</w:p>"


def process(letter, tracked, log):
    src = F15 / "final_2026-12-14/Clean" / f"2026{letter}_clean.docx"
    work = OUT / ("_work_t" if tracked else "_work_c") / letter
    shutil.rmtree(work, ignore_errors=True)
    zipfile.ZipFile(src).extractall(work)
    sk = Path("/Users/treymenefee/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/53c63b64-de89-4d8d-869a-f489cf74811f/e0290fb6-2a33-4eb2-96a4-f839f71d3a36/skills/docx/scripts")
    subprocess.run([sys.executable, str(sk / "merge_runs.py"), str(work)], check=True, capture_output=True)
    xml_path = work / "word/document.xml"
    x = xml_path.read_text()
    for fid, old, new in EDITS.get(letter, []):
        paras = [m for m in PARA.finditer(x) if old in ptext(m.group(0))]
        assert len(paras) == 1, (letter, fid, len(paras), old[:60])
        m = paras[0]
        x = x[: m.start()] + edit_para(m.group(0), old, new, tracked) + x[m.end():]
        log.append((letter, fid, "edit", old, new))
    for fid, prefix, where, text in INSERT_BIB.get(letter, []):
        paras = [m for m in PARA.finditer(x) if ptext(m.group(0)).startswith(prefix)]
        assert len(paras) == 1, (letter, fid, prefix)
        m = paras[0]
        newp = insert_para(m.group(0), text, tracked)
        x = x[: m.start()] + (newp + m.group(0) if where == "before" else m.group(0) + newp) + x[m.end():]
        log.append((letter, fid, "insert_reference", "", text))
    for fid, prefix in DELETE_BIB.get(letter, []):
        paras = [m for m in PARA.finditer(x) if ptext(m.group(0)).startswith(prefix)]
        assert len(paras) == 1, (letter, fid, prefix)
        m = paras[0]
        log.append((letter, fid, "delete_reference", ptext(m.group(0)), ""))
        x = x[: m.start()] + delete_para(m.group(0), tracked) + x[m.end():]
    xml_path.write_text(x)
    kind = "Tracked" if tracked else "Clean"
    dst = OUT / kind / f"2026{letter}_{kind.lower()}.docx"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        dst.unlink()
    subprocess.run(["zip", "-XrDyq", str(dst), "."], cwd=work, check=True)
    return dst


def main():
    log = []
    for letter in "abc":
        for tracked in (True, False):
            process(letter, tracked, log if tracked else [])
    for d in ("_work_t", "_work_c"):
        shutil.rmtree(OUT / d, ignore_errors=True)
    with open(OUT / "EDIT_LOG.tsv", "w") as f:
        f.write("paper\tfinding_id\taction\told\tnew\n")
        for r in log:
            f.write("\t".join(str(v).replace("\t", " ").replace("\n", " ") for v in r) + "\n")
    print(f"{len(log)} edits per mode applied")


if __name__ == "__main__":
    main()
