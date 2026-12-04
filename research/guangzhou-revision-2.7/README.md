# Revision 2.7 stress test: does S* > 1 survive boarding and a compensating channel? (4 Dec 2026)

No new sweep. Three switches added to `gz_v5.py`, all off by default (defaults reproduce Revision 2.6: 100/100 PASS, `rev27_gate.txt`).
- `BOARD_FADE`: boarders' home head start fades at least as fast as school/tutoring gains (max(DECAY_HOME, DECAY)). Boarders live at school Sunday evening to Friday, phones handed in (Trey, fieldwork).
- `BOARD_PEER`: boarders' top-band peer premium x (1 + BOARD_PEER); rich and poor boarders alike.
- `COMP_EFF`: compensating channel after 15 (striver effort, school/teacher support): COMP_EFF x (1 - wealth rank) SD for academic pupils. Open guess; tested at 0.05-0.50 SD.

Paired arms on the 342 kept Revision 2.6 settings, same cohort seeds (`rev27_test.py 100 8`, ~4 min on 8 cores). Results `rev27_results.csv`, `rev27_summary.json`.

| Arm | S* median (5-95%) | S* > 1 | S median | S > 1 | poorer / richer able |
|---|---|---|---|---|---|
| Revision 2.6 | 1.36 (1.15-1.69) | 100% | 1.05 | 63% | 56.7 / 82.8 |
| Boarders' home fades at school rate | 1.30 (1.12-1.59) | 100% | 1.01 | 53% | 58.6 / 82.3 |
| Boarders' peer premium x2 | 1.36 | 100% | 1.05 | 63% | 56.8 / 82.4 |
| Compensating 0.10 SD | 1.31 | 100% | 1.01 | 51% | 58.1 / 82.4 |
| Compensating 0.20 SD | 1.25 | 99% | 0.96 | 37% | 59.9 / 81.7 |
| Compensating 0.30 SD | 1.20 | 95% | 0.92 | 24% | 61.4 / 81.1 |
| Compensating 0.50 SD | 1.11 (0.92-1.35) | 79% | 0.85 | 7% | 64.6 / 79.8 |
| Boarding fade + peers x2 + compensating 0.20 | 1.20 | 97% | 0.93 | 27% | 61.3 / 80.5 |

Reading: peers do not move the gap (the model's peer effect rewards top-band position, which is set by score, not wealth). Faster home fade for boarders cuts S* by about a fifth of its excess and makes the equal-score result a coin flip. S* stays above 1 in most settings unless a channel favouring the poorest pupils is worth about 0.5 SD, larger than the 0.29 SD mean effect of structured tutoring programmes in 89 RCTs (Nickow et al. 2024).
