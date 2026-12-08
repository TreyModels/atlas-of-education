# Paper plan: Guangzhou sorting paper, Revision 2.5 (CER style)

Working title: **Does the sorting machine find talent? A transparent simulation of Guangzhou's route from junior secondary to selective university**

Target register: *Comparative Education Review*. Plain academic prose; model code names only in brackets or appendices. ~9,000 words main text + appendices. Results use Revision 2.5 (`research/guangzhou-revision-2.5/run/`). Every number from a saved file; phrase results as "in the model".

## Status checks before drafting (4 Dec 2026)
- Revision 2.5 ran clean: all gates PASS, 0 nonfinite, 732 settings kept (0.90 screen). No further run needed.
- Literature check without rerun (filter of saved results, rev25 accepted rows):
  - fade-out at the level Jacob, Lefgren & Sims (2010) support (DECAY ≥ 0.67, n=198): able poorer 60.0% vs richer 83.1% reach a selective place;
  - weak fade-out (DECAY < 0.33, n=290): 52.6% vs 82.3%.
  The gap survives the literature's fade-out; it narrows. Report both. (Counts here are rows flagged rev25_accepted, 758, before the 0.90 local-admission screen; final text uses the screened 732.)
- ELITE: relabel as provincial/city-run senior highs (14,260 seats = 14.0% of plan, 9.5% of candidates; PART_C 2j). Not 示范性 (54%). No rerun.
- Kindergarten: 23% figure has no source; use 8.74% (Bureau 2025). Soft-skill channel = hypothesis, not modelled.

## Structure
1. **Abstract** (250 words).
2. **Introduction.** The question on the system's own terms: if a pupil belongs in the top tenth by ability, do they reach a top-tenth place? Caplan (signal) vs Bray (lock-in) as poles. Contribution: a single, open model that joins a scattered literature (tutoring, boarding, hukou, exam noise, fade-out, early childhood) and states what it cannot yet know.
3. **Why simulation.** Simulation as an established policy tool (EUROMOD, TAXSIM, NYC match, CISNET/USPSTF, Reardon et al.). Why Monte Carlo: when the evidence is a set of partial estimates from different places, the honest object is the range of outcomes consistent with all of them. Synthesis role: "if the mechanisms work as these studies report, then…", and the same exercise locates which missing number matters most (Sobol). Open source: anyone with better data replaces a range with a value and reruns.
4. **Guangzhou's sorting machinery.** Kindergarten → junior secondary → zhongkao (quotas, hukou caps, private places, boarding) → senior high → gaokao. Double Reduction (2021). Timescapes concepts (poached time, waiting time, arms race; Bray 2024).
5. **How the model was built.** Origin (Cambodia/Egypt; burden moved between school, home and tutoring). AI-assisted document hunting; full-text reading; code by AI assistants with cross-review; Lean as a backstop on the linear core only. What a "setting" is; 20,480 settings; three fit targets (sources cited); why 732 are kept; what keeping them means.
6. **The model in words, with equations.** One subsection per step, plain sentence then equation. Full equations in Appendix B.
7. **Results.** (a) Fairness tests S, S*. (b) Where able poorer pupils are lost: zhongkao elite tier, not vocational track. (c) Exam-day luck. (d) Boarding. (e) Full-time preparation and one-to-one (income now official). (f) Kindergarten. (g) What drives the answer (Sobol): assumptions about fade-out and lock-in dominate.
8. **Discussion.** Signal vs lock-in; private/international exit as a boundary; habitus and early sorting as hypotheses.
9. **What the model is waiting for.** CFPS/CEPS (longitudinal fade-out by source of advantage; home input by income; tutoring by wealth); test-retest reliability; teacher-effect SD; art/HK candidate counts. For each: which parameter, which result it would move.
10. **Conclusion.**
- **Appendix A: every parameter.** Columns: name and meaning; value/range; source with locator; number the source reports; how the range was derived; status (Rule / Official / Literature / Informant / Open guess / Design); narrowed by fit?; code line. Sources: PARAMETER_PROVENANCE.md, PART_C_SEARCH.md, income MODEL_CHECK.md, plain-paper Appendix A.
- **Appendix B: equations and code map.**
- **Appendix C: data and code availability** (repo, branch, commit, how to rerun).

## Rules
No CFPS/CEPS microdata to any AI. Do not name Anna's Archive. Timescapes PDF private. Do not name Mark in the text. Strip tags before sending.
