# Handoff: rewrite of the Guangzhou paper for Mark Bray (4 Dec 2026)

Repo: TreyModels/atlas-of-education, branch `claude/guangzhou-2.4-spec-switches` (never main, no merges).
Bridge party: `claude`. Read this file, then `PLAIN_PAPER.md` (current draft) in this folder.

## Why
Mark Bray replied (3 Dec) that the model is "beyond my capacities". The current paper (`public/guangzhou-explorer/paper.html`, Rev 2.3) opens with notation (S, S*, DYN_COMP) and reads as a readout of numbers. Goal: a **standard-structure academic paper** (abstract, intro, background, method, model, results, discussion, conclusion, appendices) in plain language that a comparative-education/policy scholar can read. Model names only in brackets. The technical paper stays as a companion.

## Frame (agreed with Trey)
Organising question: **does Guangzhou's institutional sorting machinery (not just the exams) find the signal it claims to find (underlying ability), and where does it lose able poorer pupils?** Fairness tests = measures (same-score; same-score-and-ability). Caplan (*The Case Against Education*, 2018: verify before citing) and Bray as the two poles. Caplan fade-out vs Bray lock-in is literally the model's biggest unknown (DECAY vs DYN_COMP). The model tests the *sorting* half of Caplan, not the productivity half (it stops at admission; exam skill = real skill).

Origin story (Trey's words, keep): Cambodia/Egypt teachers selling lessons → a fixed "exam-preparation burden" that policy moves between school/home/tutoring → Guangzhou shut the market and boards pupils → then narrowed to modeling Guangzhou's actual rules. Holiday tutoring found via a tutor informant, then matched to Timescapes. Trey's quality-floor hunch (tutoring under ~¥100–200/hr adds little) was independently found by Loyalka & Zakharov (2016): say so.

## Build/AI section (Trey confirmed)
- Policy/document hunting: DeepSeek (MINIS harness), strong on the Chinese internet. Gemini and ChatGPT also searched.
- Full texts: obtained and read where available. **Do not name Anna's Archive.**
- Reading full texts deepened several mechanisms beyond what the abstracts said.
- Code: AI coding assistants (Claude, ChatGPT/Codex). Cross-review by several systems.
- Lean is a **backstop**: it checks the simplified linear model's algebra, not the full simulation or the assumptions.
- Never write "mathematically illiterate".

## Must-do in the rewrite
1. Apply the verified fixes (all confirmed via Crossref):
   - Bray **2024**, *GSE* 22(5) 890–903.
   - Heckman, **H. Tian**, Zhang & Zhou (2026) NBER w34833.
   - Cite Morris, White & Crowther (2019) in the methods.
   - Cite the fit targets: PISA 2018 B-S-J-Z 12.6% (OECD 2019); Liu et al. 2024 19.75% at a Guangzhou school; Wei 2026 20.1% nationally (2025); Wei 2024 39.6% first-tier senior high (ceiling).
   - "about 300 lines of code".
   - Ability-based quality floor goes in a note, not the table. It never fires because the zhongkao already removes low achievers from the academic track. That is a finding.
2. Use the verified policy-simulation precedents from `citations_verified.md` in this folder:
   - EUROMOD; TAXSIM; NYC high-school match (Abdulkadiroğlu, Pathak & Roth 2009 AER); CISNET → USPSTF age 45 (Knudsen 2021 JAMA); Reardon et al. 2016 JASSS and 2018 JPAM.
   - Chen & Kesten 2017 is a **formal model, not a simulation**. Boston is **not** a simulation example.
   - Nickow et al.: published = 0.29 SD from 89 RCTs.
3. Timescapes (now on the bridge, attachment 20261204042649-2f176a26; **private, never GitHub**):
   - "poached time" p.894 (= Trey's "ghost seats"; Egypt, Fadil 2014);
   - "waiting time" p.897;
   - "educational arms race" p.898 (quoting Christensen);
   - Bourdieu: economic capital pays fees, social capital finds tutors, habitus/cultural capital, pp.898–899 → maps to income/PRE_SHARE, EFF_SLOPE, HOME;
   - 92% of tutoring institutions closed, p.899;
   - China 9pm weekday limit, p.895;
   - boarding tutorial centres, p.896.
4. Add the new lost-talent results (see below).
5. **Every-parameter provenance table** (Trey's hard requirement): each assumption gets a row with columns:
   - code name and plain meaning;
   - model value or range;
   - **source document with locator (URL/page)**;
   - **the number the source reports**;
   - how the range was derived;
   - status (Rule / Literature / Informant / Open guess / Design);
   - whether the fit narrowed it;
   - gz_v5.py line (current file, commit cfed86f; the technical paper's Appendix A line numbers are stale).

   Start from Appendix A of PLAIN_PAPER.md, `research/guangzhou-revision-2.4/PARAMETER_PROVENANCE.md`, `EVIDENCE_AUDIT.md`, `research/guangzhou-working-paper/SOURCE_NOTES.json`, `references.json`, `public_anchors.csv`. Honest gaps stay marked "Open guess".

## New numbers established this session (from saved files)
School inventory, from `research/guangzhou-revision-2.4/phase3/schools_2026.csv` (author-extracted from the 2026 admissions guide):
- Public: 73,515 places, 62,167 beds → **beds/place 0.846** (this is where BOARD_SHARE comes from).
- Private: 29,689 places, 29,191 beds (0.983).
- All: 104,584 places, 92,738 beds (0.887 ≈ Trey's "~90%").
- Official totals: 101,720 places / 90,737 beds. The gap of about 2–3k is unresolved; say so.
- Public academic places rescaled = 71,502 = **47.4% of the 151,000 cohort**. All academic = 67.4%.
- Model ACAD range 0.45–0.70 (fitted median 0.58); the official figure implies ≈0.47 public. **No new run needed:** the Phase 3 216-campus arm already uses the real public plans (≈47%) and lets any family who can pay take a private place, and the results barely move (able poorer 56.7% vs 56.4%, richer 82.6% in both). Report this as the check. Narrowing ACAD alone would be wrong: in the stylised model only shut-out non-locals can go private, so ≈20% of the cohort who really attend private academic schools would be sent to vocational. A proper Revision 2.5 would fit with the campus structure; it is optional, not needed before Mark.

Lost-talent analysis: `research/guangzhou-revision-2.4/sorting/sorting_losses.py`, outputs `sorting_losses_summary.json` and `sorting_losses.csv` (735 fitted runs; baseline check: uni_local_poor 0.5626 = paper).
- Able (top-10% ability) local pupils on the vocational track: ~0%. Non-local: 1.7% (p95 12%).
- Elite high school: able local poorer 54.9% vs richer 82.7%. This mirrors the university split (56.3% vs 82.7%): **the sorting happens at the elite tier of the zhongkao.**
- Gaokao exam-day luck:
  - 6.0% of able local pupils miss a place through luck alone; 4.5% get in only by luck.
  - Luck explains 31% of misses among richer pupils but only 15% among poorer ones: poorer misses are skill built earlier.
  - 31% of selective places go to pupils outside the top tenth of ability.
- Boarders: able poorer 56% vs richer 82%. Boarder vs day pupils about the same (72% vs 73%).
- Ghost seats / full-time preparation:
  - 2.6% of cohort (4.2% of academic); mean wealth rank 0.85; a third from the top wealth decile. These figures mostly echo assumptions (FT_SHARE 0–5%; only the weaker half of a school may take the route).
  - One-to-one at ¥1.2m/yr is affordable for 0.01% of families (about 15 pupils in 151k) **under the model's assumed income**; there is no Guangzhou income data in the repo.
- "Lost to luck" is a first-order definition (cut-off held at its realised value).

Other results to keep: everything in PLAIN_PAPER.md sections 7–9 was checked against `summary_fit4.json`, `paper_numbers.json`, `naive_vs_true_summary.json`, `identification_stats.json`, `analytic_summary.json`, `summary_spec.json` (bridge 20261203212054-b3bb94c2), `sobol_summary.json` (bridge 20261203192110-54c6b43c) and `phase3/summary_legacy.json`. A full independent number/line/jargon review was started twice and interrupted: **run it once on the final draft.**

## Data still to find (good DeepSeek job: search and documents only, NO code)
Each item needs a URL and the exact number:
- Guangzhou household income distribution (statistics bureau or CFPS summaries).
- Non-local share of zhongkao candidates.
- The non-local cap notice (confirm 8–18% in 2026, 8–20% from 2027).
- Private senior-high fees.
- 2025 private-place completion (60.4%: source?).
- Number of art-exam candidates and HK/Macau/Taiwan joint-exam candidates from Guangzhou.
- Exam test-retest reliability.
- Teacher-effect SD source (currently "0.17–0.50 SD", unnamed).
- Fade-out literature for DECAY (currently "US teacher/intervention proxies", unnamed).
- Guangzhou elite-school (示范性高中) seat share for ELITE=10%.

## Rules
- Every number comes from a saved file; write "in the model…", never facts about Guangzhou.
- No CFPS/CEPS microdata to any AI.
- DeepSeek runs and searches; Claude (or Sonnet agents) writes code.
- Outputs go to the GitHub branch and the bridge. Timescapes PDF stays private.
- Before sending anything to Mark: strip [CONFIRM]/[CHECK] and the draft banner; Trey approves.

## Open decisions for Trey
- (Settled) ACAD: no new run; report the 216-campus check.
- Send the 12 questions to Mark with the paper, or separately?

## Added: private schools (Huamei research, 4 Dec; see huamei-report.md, third-party figures UNVERIFIED until checked against the official 2026 guide)
- Huamei (广州市华美英语实验学校, Tianhe) is 民办 and takes zhongkao students: 2026 plan 497 general places + 100 HK/Macau/Taiwan + 90 + 120 Sino-foreign. Cut-off 412. Fees ≈¥98k/yr with boarding. Many places went unfilled in the 2026 supplementary round. It also runs an AP/A-Level/OSSD track outside the gaokao. ~50 foreign teachers.
- Guangzhou 2026: private ≈22% of the 101,720 general senior-high places. Sino-foreign 1,735, down 440 from 2025.
- **NONHUKOU now has a real number:** 31,652 of 149,479 zhongkao candidates (21.2%) are non-Guangzhou-hukou (gzzk.gz.gov.cn post_10811549). The model range is 10–40%.
- Non-locals who do not meet the "two haves" may apply only to private general high schools and Sino-foreign projects.
- Paper: name the international/out-of-gaokao track as a model boundary; note that the stylised model sends only shut-out non-locals to private schools, while the 216-campus check lets any payer in.

## Added: Guangzhou income data (4 Dec; research/guangzhou-income/, also on the bridge)
- `INCOME_EVIDENCE.md`: official income series 1978–2025, 2021 quintiles, 2026 estimate, wealth proxies, 48 sources. Closes the "household income distribution" data gap.
- `MODEL_CHECK.md`: the model's income (MED_INCOME 200k, log spread 0.7, Gini ≈0.38) is about twice as generous on affordability as official data (household median ≈163k, Gini ≈0.29–0.33). One-to-one stays unaffordable either way. Proposed Revision 2.5: MED_INCOME ≈163k, new INC_SIGMA 0.48–0.58, refit, rerun sorting_losses.py. Awaiting Trey. In the paper's provenance table, MED_INCOME moves from "Open guess" to "Official (not yet applied)".
