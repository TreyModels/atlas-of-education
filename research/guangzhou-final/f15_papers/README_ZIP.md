# Guangzhou papers, updated 13 Dec 2026 (version 2: after Astra's review)

**Open these first.** Every change is a Word tracked change by "Claude", so you can accept or reject each one. Rejecting
all changes restores your original exactly (checked for all three papers).

- `papers/2026a_tracked.docx`, *Sorting Machine*. 6 small insertions:
  - what is built in vs what emerges (§4.2);
  - the national CFPS check (§5.4);
  - robustness to tutoring efficacy and purchasing rules (§5.4);
  - one Calibration B wording fix.

  The abstract is unchanged; a possible extra clause is in the changelog.
- `papers/2026b_tracked.docx`, *Technical Companion*:
  - new sections F14 (CFPS checks, efficacy sweep, decomposition by efficacy) and F14r (remedial/performance-based
    purchasing), with gates and tables;
  - F5 rewritten on Yang;
  - earlier text qualified where today's results bear on it.
- `papers/2026c_tracked.docx`, *Shadow Education*:
  - F14 and F14r folded into §§1, 5.1-5.4 and the conclusion;
  - the Yang discussion rewritten, fair and collegial;
  - new Figure 3 (F14r: rank fit and regression bias by tutoring effect);
  - abstract shortened around the regression identification problem.

**Changelogs** (`changelogs/`): one row per change, each new number traced to its source file and key.

**Yang** (`yang/`):

- `YANG_ASSESSMENT.md`: the tutoring editor's full assessment (high effort), with adjudicated grades in §7.
- `YANG_REVIEW_independent.md`: a second Opus, working blind to the first.
- `YANG_ADJUDICATION.md`: that second Opus resolving the disagreements between the two.
- `cfps_yang_imputation_check.json` / `.py`: the aggregate-only CFPS run of Yang's own fill-in rule. It gives 70% for
  2020 (he reports 68%) and 37% for 2022 (he reports 37.5%). A strict definition gives 35.5% and 39.7%.

**Verification**: `VERIFY_NUMBERS.md`, in two rounds by a fresh Opus that checked every changed sentence against the raw results.

- Round 1: 11 issues, all fixed.
- Round 2, after Astra's pass: 3 issues. Two are fixed. The third, deleting the 83.5% row from Table F5b, was declined: Astra asked for it to be disclosed, and it is labelled a sensitivity.
- Rejecting all changes restores each original exactly (rechecked after the final edits).

**Evidence** (`evidence/`): the F14 and F14r specs and results, the CFPS aggregate export, the outside reviews, and the Figure 3 script and data.

**Run-level data** (`run_level/`, for the replication release Astra asked about): `f14_ab.csv`, `f14_c.csv`, `f14r.csv`, plus the modified simulator `gz_v5r.py` and its builder.

**Astra's view**: circulate this version and keep v1.4 parked. The next empirical question is Guangzhou academic-track entry by household resources.
