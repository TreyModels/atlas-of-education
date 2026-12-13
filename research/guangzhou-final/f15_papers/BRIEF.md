# Brief for the paper editors (13 Dec 2026)

Trey Menefee (author; PhD under Mark Bray at HKU) has three circulation papers built on a frozen microsimulation of
Guangzhou's school-to-university sorting. Today we ran new checks against China's national survey (CFPS) and two new
experiments. Your job is to bring one paper up to date with this evidence: carefully, honestly, in the author's voice.

## The three papers (in `originals/`, docx and pdf; PDFs are for reading, edit the docx)

- **2026a**, *Sorting Machine* (main paper). Headline: about 25-point gap in top-university entry between able rich
  and able poor children; ranking of causes home > teachers > tutoring; F13: the gap depends on when "ability" is
  measured (about 35 if early, 14 if late).
- **2026b**, *Technical Companion*. Methods, robustness, numbered experiments F1-F13 (F13 starts near "Who enters the
  top tenth?"). Plain text of the docx is in `originals/companion.txt` if useful.
- **2026c**, *Shadow Education*. The tutoring paper, including its discussion of Yang (2026, *Economies* 14(9), 415).

## What is new today (read the evidence, do not trust this summary)

| Evidence | What it is |
|---|---|
| `evidence/cfps/cfps_export_v14.json` | Aggregate-only CFPS 2016/2020/2022 statistics with bootstrap SEs (min cell 30, counts rounded). National, not Guangzhou. Variable notes inside. |
| `evidence/cfps/HANDBACK_to_Astra_2026-12-13.md` | Plain description of that export. |
| `evidence/f14/RESULTS_F14.md` (+ `SPEC_F14.md`, `f14_summary.json`) | **F14.** The frozen model (342 settings, untouched) compared with CFPS (A); tutoring-efficacy sweep 0-1.5 SD (B); Shapley decomposition by efficacy (C). |
| `evidence/f14r/RESULTS_F14R.md` (+ spec, summary json) | **F14r.** Can performance-based purchasing (remedial: weaker pupils buy more) reconcile large tutoring effects with CFPS class-rank data? |
| `evidence/reviews/` | Outside reviews today (Astra = ChatGPT; A/B = blind Opus). `REVIEW_v14_Astra_2.md` and the Astra-recommended scope ("v1 is the better paper; do bounded F14") explain why we did *not* recalibrate the model. `PLAN_v14.md` is the parked recalibration plan. |
| `evidence/yang/` | Yang's paper (`yang2026.pdf`, text in `yang2026_text.txt`), his replication scripts (`sup/`), our earlier inventory of every number he reports (`YANG_INVENTORY.md`, `YANG_RETRIEVAL_REPORT.md`, `moments_crosswalk.csv`), and our earlier docking of his model (`our_docking_of_yang_model/`). |

Key points the author wants to be able to say (verify each against the evidence before using it):

1. "We checked the model against CFPS" (not "fully calibrated": a recalibration was planned and deliberately parked).
   It matches tutoring levels at both stages. It misses badly on the wealth gradient in academic-track entry (about
   3.5× the national figure; national vs Guangzhou and enrolment vs admission make it not like-for-like). The rich/poor
   take-up ratio under the ban is too steep.
2. Headline robustness: the gap moves under 1 point for tutoring effects between 0 and 0.15 SD. It rises to about 28-32
   only at effects far above the literature. The ranking home > teachers > tutoring holds; tutoring passes teachers at
   about 0.3 SD and passes home in most settings at no tested value.
3. **F14r qualifies F14's rank conclusion.** Under wealth-only purchasing, effects of 0.3 SD and above fit the CFPS
   class-rank pattern worse. With remedial purchasing, effects up to about 0.6 SD fit as well as zero. 1.5 SD does not
   fit under any rule tested. Remedial selection also makes standard regressions understate tutoring's effect by
   0.4-0.7 SD. The best fit overall is a small or zero effect where the weakest pupils buy less.
4. What is assumed vs emergent: the *direction* of advantage is built in (each channel favours the rich, from literature
   ranges); the *size* of the combined gap and the *ranking* of causes emerge from the seat-constrained machinery. The
   wealth screen (keeping settings where wealth explains a realistic share of scores) holds overall family advantage
   roughly fixed. Say this plainly.
5. "Yang-sized" effects (1.0-1.5 SD in this model's exam units) are a label, not a conversion. No written conversion
   from Yang's estimate into exam SD per episode exists yet. Do not claim one.

## Rules (hard)

- Never open `~/Downloads`, never run any `cfps_*.py` script or the export source, never look for microdata. Use only
  the aggregate JSON.
- No model runs, no remote servers, no git commands, no Atlas Bridge posts, no web uploads. Reading files and small
  local scripts to edit the docx are fine.
- Leave `originals/` untouched. Write outputs to `out/` only.
- Edit only your own paper. You may read the others for consistency.
- **Output 1:** `out/<2026x>_tracked.docx`, the paper with every change as a Word tracked change (author "Claude"), so
  the author can accept or reject each one. Use the `anthropic-skills:docx` skill (Skill tool) for how to write tracked
  changes. Check that the file opens (e.g. convert to text or PDF and inspect).
- **Output 2:** `out/<2026x>_CHANGELOG.md`, one row per change: location (section or paragraph), old text (short),
  new text (short), and **the evidence file and key or table row behind every number you add or change**. Also list
  claims in the paper that the new evidence weakens, even if you chose not to change them.
- **Voice.**
  - Match the author's existing prose. Plain English, short sentences, no em dashes.
  - Pass/fail language is descriptive only ("within two standard errors in 58% of settings"), never "validated" or
    "significant".
  - Read numbers coarsely, as the papers already do.
  - Label CFPS numbers national, never Guangzhou.
- **Restraint.**
  - Do not rewrite what still stands. Add or amend where the evidence changes something, and fix any sentence the
    evidence now contradicts.
  - Keep abstracts and headline sentences unless they are now wrong or materially incomplete.
  - Keep new sections proportionate to the paper (main paper: brief; companion: full; tutoring paper: substantial).
- If something in the evidence looks wrong or internally inconsistent, do not paper over it. Note it in the changelog
  under "Problems found".
