# Sentence-by-sentence audit of the Guangzhou papers (14 Dec 2026)

## The model for this audit
Lexifina formalised Title 26 of the US Code (the tax code) in Lean. The checker flagged 257 items. On review, 98 were intended
rules (past periods, enacted but not yet in force), 21 were false alarms, and 138 were genuine drafting faults. 67 of the
138 were cross-references to sections that no longer exist. Do the same here: every claim in a paper must
*resolve* to something that exists and says what the sentence says. Flags are classified honestly as fault, intended or
false alarm. A clean "this resolves" is the normal outcome; do not invent problems.

## The papers (Astra final, 14 Dec 2026)
- a = 2026a "Does the Sorting Machine Find Talent?"
- b = 2026b "Technical Companion" (model spec, parameter tables B1-B8, equations C1-C2, checks D-G)
- c = 2026c "Shadow Education Inside the Sorting Machine"

Files: `research/guangzhou-final/f15_papers/final_2026-12-14/Clean/2026{a,b,c}_clean.docx` (also Tracked/, and Changes.txt).
The papers cite each other (Menefee, 2026a/b/c), so cross-paper consistency is in scope.

## The shared database
`research/guangzhou-final/f15_papers/audit_2026-12-14/gz_audit.sqlite`. Use the helper (run from that folder):
`python3 -I audit.py sql "SELECT ..."` (read-only), `next`, `done`, `finding`, `classify`, `progress`. See its docstring.

Tables: `papers`, `abstracts` (all three; read them first), `paragraphs`, `sentences` (your unit of work; `status`),
`anchors` (sections/tables/figures that exist), `doc_tables` (every table cell with caption), `equations` (Table C1/C2),
`bibliography` (per paper, with `n_citations`), `citations` (in-text, `resolved_bib_id`), `crossrefs` (`resolved`),
`file_refs` (file names in text, matched against `repo_files`), `numbers` (every numeral, by sentence; use it to find the
same number in other papers), `model_ranges` (parameter ranges from ranges.json), `sources` (data files that back the
numbers), `findings` (write here), views `unresolved` and `progress`.

Linter findings (`agent='linter'`, `verdict='unreviewed'`) are mechanical candidates. Classify every one for your paper.

## Procedure (resume-safe: the DB is the state; if you restart, continue from `next`)
1. Read the three abstracts and your paper's headings (`SELECT text FROM paragraphs WHERE paper_id=? AND kind='heading'`).
2. Classify your paper's linter findings with `classify` (fault / intended / false_alarm / needs_trey, with evidence).
3. Go through `next --paper X --n 40` in order until none remain. For each sentence, check whichever apply:
   - **Numbers**: trace to a source (run-level CSV / summary JSON / CFPS aggregate export / changelog that names the source),
     or to a table elsewhere in the papers. Recompute when cheap (python3 -I, pandas, read-only). Check arithmetic inside the
     sentence (x of 342 = y%; differences; "about a tenth"). Rounding to the stated precision is fine.
   - **Citations**: the bib entry exists, author/year match; if the sentence attributes a specific figure or claim to a
     source you can check (e.g. Yang 2026 text in evidence/yang), check it.
   - **Cross-references**: the section/table/figure exists in the target paper AND says what is claimed (numbers match).
     A reference to something that no longer exists or was renumbered = dangling/obsolete. Release tags, commits and
     file names count too (`repo_files`, `git log`, `git tag`).
   - **Parameters/equations**: values and ranges agree between text, Tables B1-B8, C1, `model_ranges` and gz_v5.py.
   - **Cross-paper**: the same quantity (e.g. 342, 25.7, 44.3/89.7, 0.072 SD, Shapley shares, 290/342) is stated the same
     way in all papers; same population/sample definitions (40/40 vs 10/10, 264 vs 342 settings, boarding 84.6%).
   - **Overclaim**: wording stronger than the evidence (e.g. "rules out", "proves", "validated", causal language for
     descriptive comparisons). Thresholds are descriptive in this programme.
   - Tables: verify a table as a unit (via `doc_tables`) and mark its cells done with `done --para-range`.
4. Write a `finding` only for a problem (fault or needs_trey), with: exact claim, evidence (file + column/key + value, or
   SQL), and a proposed fix in plain words. Severity: high = wrong number/claim a reader would rely on or a dangling
   reference in a main result; medium = inconsistency or untraceable number; low = wording/style.
5. Mark sentences `done` as you go (batches are fine). Do not leave a batch unmarked.
6. Finish with a short report: counts by verdict and category, the top 10 faults, and anything needing Trey.

## Hard rules
- Read-only on the papers and data. Do not edit any .docx, CSV, JSON or code. Do not touch git (no commit/push/checkout).
- CFPS: use only the aggregate export `cfps_export_v14.json`. Never open CFPS microdata (.dta/.sav/raw), never look in
  ~/Downloads, never run any `cfps_*` script.
- Never run the simulator (gz_v5.py, gz_v5r.py, f14*.py sweeps). Model runs happen only on AutoDL. Reading code is fine.
- Do not post to the Atlas Bridge or GitHub; the coordinator (Claude Opus) does that.
- Plain English in findings. No em dashes.
- Agents: sonnet-a, sonnet-b, sonnet-c. Write only findings for your own paper, but you may (and should) cite other papers'
  sentences as evidence for cross-paper findings.
