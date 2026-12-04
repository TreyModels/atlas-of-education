# Guangzhou paper: where it stands and what is next (Fri 4 Dec 2026, evening)

Branch `claude/guangzhou-2.4-spec-switches`, commit be466ad (never main, no merges). Paper: `research/guangzhou-revision-2.5/paper/PAPER_DRAFT.md` (rendered by `research/guangzhou-final/render_paper.py`; every number is a token from saved files; 0 pending). Gemini's prose version: Google Doc "Does the Sorting Machine Find Talent?…" (Drive id 19-WK9j-mvUiMPlHpur5uEyT_lUTiasX95HdZB5QyWJs). Drive snapshot of the repo: My Drive / "Guangzhou paper - GitHub clone".

## Part 1. Edits for Gemini to make in the Google Doc (text only, no new numbers)

1. **Section 6.1, T ratio.** Replace "richer able pupils are 1.72 times as likely" with: compared within ten narrow bands of ability across the top fifth, richer pupils are 1.72 times as likely (the equal-ability ratio T). Section 5.2: T is computed on the top fifth, averaged over ten ability bands, so it is not the quotient of the top-tenth rates (82.8 / 56.7).
2. **Section 6.10, Sobol caveat.** Add: the shares describe the variation produced by the chosen uniform ranges over all 20,480-style combinations (independent inputs, before the fit filter). Wider ranges give larger shares; the ranking, not the exact percentages, is the result.
3. **Section 7.6, Bourdieu.** Narrow the claim. Replace "in prose, that conversion is built into the definition of capital, so the claim can never come out false" with: in many applications the conversion is asserted rather than specified, so the claim cannot come out false as stated. Capital theory itself allows exchange rates and conditions to be studied; the point is that they are rarely sized.
4. **New paragraph (Section 1 or 5.2), what "talent" means.** 300–500 words: starting ability is a modelling benchmark, not a claim that ability exists apart from environment; universities may legitimately select on acquired skill; the fairness test is a counterfactual (would the same pupil, with a different family, reach the same place?), and equal-score parity is a different, predictive standard.
5. **Section 1 / 7.1, theory.** Give Cunha & Heckman (2007) the central role: the real contest is whether early advantages fade or compound between 15 and 18. Keep Caplan as one side of the signalling debate, not the main counterpart; signalling and persistent family advantage can both be true.
6. **Section 2 or 4, predecessors.** Add 2–3 sentences on Reardon et al. (2016, agent-based model of college sorting) and Yang (2026, model of tutoring regulation in China), both already in the references: this paper differs by following one real city's sequential gates with paired counterfactuals.
7. **Section 6.5.** One sentence: equal-score comparisons are predictive parity, not causal fairness; conditioning on a score selects pupils.
8. **Section 4.3, AI disclosure.** Lead with the independent checks (exact analytical benchmark, Lean proof, switches-off reproduction, 216-campus check, cross-model review); drop "Because I am not trained to audit Python line by line."
9. **Section 8.** Bold the lead-in "Alternative-route candidate counts." like the other items. Add: panels give associations; causal estimates need designs (lotteries, discontinuities).
10. **Section 5.3.** Say that several fit targets are national or regional proxies, not Guangzhou figures.
11. **Appendix A, "not yet checked" flags.** Keep them on: r = 0.243 (Liu, Peng & Luo 2020), PISA 2015 ~18%, Yang, Tan & Yang 2025 sample size. Remove only when DeepSeek confirms.
12. **References.** Zhang & Bray (2018) DOI must be 10.1080/03054985.2017.1389710.
13. **Appendix C.** Replace the branch name with "a tagged release (to be archived on Zenodo before circulation)".
14. **Before Mark:** no draft-notes banner; Trey approves.

## Part 2. New math? Yes, one server run, not urgent

Send the paper to Mark as a working paper first. The run answers the referee objection both reviewers raised: "tutoring is not the main story" may only reflect the tutoring ceiling (0.15 SD).

Run (Claude writes the code in `research/guangzhou-final/`, then a DeepSeek server handoff like `bridge-2026-12-04-guangzhou-final-runs.md`):
- **A (needed):** tutoring-ceiling arm: PRE_EFF and POST_EFF ranges raised to 0–0.30 SD on the 342 kept settings (and a refit check: how many settings still pass the four targets). Report narrowing from removing tutoring vs home, and the tutoring share.
- **B (optional):** non-uniform priors (triangular, edge-weighted) re-weighting the existing 20,480 rows; can be done on the Mac from saved CSVs (minutes, no server).
- **C (cheap):** places results with art and HK routes off (arm `noroutes` already exists in `final_stages.py`; add it to `final_arms.py`).
- Pending search (DeepSeek, bridge): Hong Kong births to mainland parents 2007–2009 and Guangzhou share; three "not yet checked" figures.

## Part 3. Model choice
Sonnet (high) for all of the above. Opus only if the tutoring-ceiling code gets tricky.
