# Brief for the cloud session (paste into a new Claude Code session on claude.ai/code, repo TreyModels/atlas-of-education)

Run the Lean 4 pilot in research/guangzhou-final/lean_2026d/ (read PROJECT.md, NOTES_A.md, NOTES_B.md first).

Setup: git fetch origin claude/guangzhou-v2 && git checkout claude/guangzhou-v2; create branch claude/lean-2026d and push
there (git push -u origin claude/lean-2026d, retry 4x with backoff). Never push to main. Install elan if missing; in
lean_2026d run lake update && lake exe cache get && lake build. Keep .lake/ out of git.

Staffing (Trey's request): you coordinate; spawn Sonnet subagents at high reasoning effort for proofs, one per
workstream; they may delegate mechanical work (data export, running scripts, grepping, lemma-name hunting) to Haiku.

State on 14 Dec 2026 (local MacBook workers, no Mathlib there):
- Certificates.lean + CertificatesData.lean: CHECKED with plain Lean 4.36 (decide +kernel; axioms propext,
  Classical.choice, Quot.sound): class rank 342/342/342/290/210/1, grade 342/342/302/237/22/0, 30/342 paired at 0.6 SD,
  exists (draw 13404) but not forall (52 failing draws) at 0.6 SD. Wire into the Lake build; confirm unchanged.
- Admissions.lean: UNCHECKED draft (no sorry). Build and repair. Tie measurement done: admitted = nominal in 342/342,
  zero duplicate scores. Only gz_v5.py line 375 (university) is a >= threshold rule; public and elite seats are
  count-based argsort (unstable sort; ties would not break by id). Formalise both rules and state which the papers use.
- Regression.lean: UNCHECKED draft (needs Mathlib). Build and repair. Note the nonnegative-weight condition
  (Dt_i*D_i >= 0) can fail for a binary D; add the general case (gain term can be negative) or state the restriction.

Next after the drafts build: Shapley axioms for the six-mechanism decomposition (efficiency, null player, symmetry,
declared denominator), then a claim/dependency register keyed to audit_2026-12-14/gz_audit.sqlite.

Rules: zero sorry in anything called proved; #print axioms for every main theorem; floats only as exact rational
certificates; no manuscript edits; no CFPS microdata (only f15_papers/evidence/cfps/cfps_export_v14.json). Plain English,
no em dashes; thresholds descriptive.

Done: lake build passes on claude/lean-2026d; lean_2026d/PILOT_REPORT.md lists each theorem in plain English with
axioms and status, and anything in the papers the formalisation shows to be imprecise (file and line).
