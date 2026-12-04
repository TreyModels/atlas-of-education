"""Assemble the paper template: main text + notes (templates) + appendices and references patched from the previous draft.
Every patch must match exactly once (asserted). Writes paper_full.tmpl.md; render_paper.py fills the tokens.
"""
from pathlib import Path
H = Path(__file__).resolve().parent
prev = (H / 'paper_previous.md').read_text()
tail = prev[prev.index('## Appendix A.'):]

P = [
    ("as of Revision 2.6 (commit 15bb774, 365 lines; `run()` begins at line 102). Line numbers refer to that commit; Revision 2.7 adds three switches, all off in the main results, which shift later lines.",
     "as of commit 15bb774 (365 lines; `run()` begins at line 102). Line numbers refer to that commit; three later switches, all off in the main results (Appendix A7), shift later lines."),
    ('"SD" is a standard deviation of skill or score. Rows marked † changed in Revision 2.5 or 2.6.', '"SD" is a standard deviation of skill or score.'),
    (" (pack §4.3)", ""),
    ("¥163,000/yr (2.4: ¥200,000)", "¥163,000/yr"),
    ("0.48–0.58 (2.4: 0.70)", "0.48–0.58"),
    ("0.2–1.0 (Revision 2.5: 1.0)", "0.2–1.0"),
    ("of the 151,000 cohort estimate used in earlier revisions", "of a 151,000 cohort estimate"),
    ("| Informant/secondary; model value high for 2026 |",
     "| Informant/secondary. The source does not make clear whether the general-class figures are per semester or per year; if per semester (¥44,000–¥100,000 a year), the model value lies inside the range; if per year, it is high |"),
    ("strong (Rev. 2.5: 5–95% width 39% of start)", "strong (5–95% width {{FN/fit_narrowing_pct_of_prior_width/HOL_SHARE|f0}}% of start)"),
    ("0 (0–0.2 in Revision 2.4 arm)", "0 (0–0.2 as an extension, Section 6.8)"),
    ("| Pre-zhongkao tutoring, top / bottom wealth quartile (Revision 2.6) |", "| Pre-zhongkao tutoring, top / bottom wealth quartile |"),
    ("- **Rule or official statistic (9):** `n`, `MED_INCOME`, `INC_SIGMA`, `KG_SHARE`, `ACAD`, `QUOTA`, `ELITE`, `ZHIBIAO`, `BOARD_SHARE`.",
     "- **Rule or official statistic (10):** `n`, `MED_INCOME`, `INC_SIGMA`, `KG_SHARE`, `ACAD`, `QUOTA`, `ELITE`, `ZHIBIAO`, `ZB_FLOOR` (official formula, approximated), `BOARD_SHARE`."),
    ("Numbers are from the Revision 2.3 fitted runs (735 settings) unless stated.", "Numbers are from the main design (342 settings)."),
    ("In the model, tutoring accounts for about 9% of the rich–poor gap, and the typical able poorer pupil loses 1.3 points of chance to others' tutoring.",
     "In the model, tutoring accounts for about {{FN/tutoring_share_of_gap/median|p0}}% of the rich–poor gap, and if no one's tutoring taught anything the typical able poorer pupil's chance would rise by {{FN/poor40_change_if_tutoring_taught_nothing_pts/median|f1}} points."),
    ("the equal-score ratio rises by a median 0.025 and the gap widens by about 1.2 points (S rises in 94.2% of settings)",
     "the equal-score ratio rises by a median {{AB/slower_home_fade_S_rise/median|f3}} and the gap widens by about {{AB/slower_home_fade_gap_widening_pts/median|f1}} points (S rises in {{AB/slower_home_fade_share_S_higher|p1}}% of settings)"),
    ("medians 1.05, 1.37 and 1.73 in Revision 2.3 (1.047, 1.361 and 1.727 in Revision 2.5).",
     "medians {{R26/levels/rev26_acc4/S/median|f3}}, {{R26/levels/rev26_acc4/Sstar/median|f3}} and {{R26/levels/rev26_acc4/T/median|f3}}."),
    ("the index for local pupils is 0.28 at the university gate against a merit benchmark of 0.16, an excess of 0.12, positive in all 877 settings of the Revision 2.3 inequality run (`summary_inequality.json`).",
     "the index for local pupils is {{AB/conc_uni_local/median|f2}} at the university gate against a merit benchmark of {{AB/conc_merit_local/median|f2}}, an excess of {{AB/conc_excess_local/median|f2}}, positive in {{AB/share_excess_positive|p0}}% of the 342 settings (`final_appendix_b.json`)."),
    ("it cannot be reversed (Section 7.6).", "it cannot be reversed (Sections 5.5 and 6.5)."),
    ("| Revision 2.3 adds a reduced form (`DYN_COMP`);", "| The model has a reduced form (`DYN_COMP`);"),
    ("so S\\* > 1 is built in (Section 7.6);", "so S\\* > 1 is built in (Sections 5.5 and 6.5);"),
    ("including four of the five that matter most for the results (home advantage, compounding, exam-day luck, the neighbourhood teacher gap). The fifth, fade-out, is now anchored at one end.",
     "including five of the six that matter most for the equal-score result in the sensitivity analysis (compounding, exam-day luck, home advantage, the ability–wealth link, the neighbourhood teacher gap; Section 6.10). The sixth and largest, fade-out, is anchored at one end only."),
]
for old, new in P:
    assert tail.count(old) == 1, ('patch must match once', old[:80], tail.count(old))
    tail = tail.replace(old, new)
tail = tail.replace(' † |', ' |')
for a, b in (("| Revision 2.4 arm |", "| Extension (Section 6.8) |"), ("| Revision 2.7 arm |", "| Stress test (Section 6.5) |"),
             ("| Revision 2.7 arm; Open guess |", "| Stress test (Section 6.5); Open guess |")):
    tail = tail.replace(a, b)
assert 'Revision 2.' not in tail[:tail.index('## Appendix C.')], [l for l in tail.splitlines() if 'Revision 2.' in l][:5]

# Appendix C: replace whole section
c0, c1 = tail.index('## Appendix C.'), tail.index('## References')
tail = tail[:c0] + (H / 'appendix_c.md').read_text() + '\n---\n\n' + tail[c1:]

# References
R = [
    ("Knudsen, A. B., et al. (2021).",
     "Knudsen, A. B., Rutter, C. M., Peterse, E. F. P., Lietz, A. P., Seguin, C. L., Meester, R. G. S., Perdue, L. A., Lin, J. S., Siegel, R. L., Doria-Rose, V. P., Feuer, E. J., Zauber, A. G., Kuntz, K. M., & Lansdorp-Vogelaar, I. (2021)."),
    ("Guangzhou Statistics Bureau. (2026, May 10).", "Guangzhou Statistics Bureau. (2026a, May 10)."),
    ("Guangzhou Statistics Bureau. (2026). Quarterly", "Guangzhou Statistics Bureau. (2026b). Quarterly"),
]
for old, new in R:
    assert tail.count(old) == 1, old
    tail = tail.replace(old, new)
NEW = [
    "Baker, D. P., Akiba, M., LeTendre, G. K., & Wiseman, A. W. (2001). Worldwide shadow education: Outside-school learning, institutional quality of schooling, and cross-national mathematics achievement. *Educational Evaluation and Policy Analysis, 23*(1), 1–17. https://doi.org/10.3102/01623737023001001",
    "Bourdieu, P. (1986). The forms of capital. In J. G. Richardson (Ed.), *Handbook of theory and research for the sociology of education* (pp. 241–258). Greenwood.",
    "Bray, M. (2017). Schooling and its supplements: Changing global patterns and implications for comparative education. *Comparative Education Review, 61*(3), 469–491. https://doi.org/10.1086/692709",
    "Kang, C., & Park, Y. S. (n.d.). *To whom does money matter? Distributional effects of private tutoring expenditures on student performance* [Working paper]. Korea Development Institute.",
    "Latour, B. (2005). *Reassembling the social: An introduction to actor-network-theory.* Oxford University Press.",
    "Ryu, D., & Kang, C. (2013). Do private tutoring expenditures raise academic performance? Evidence from middle school students in South Korea. *Asian Economic Journal, 27*(1), 59–83. https://doi.org/10.1111/asej.12002",
    "Stevenson, D. L., & Baker, D. P. (1992). Shadow education and allocation in formal schooling: Transition to university in Japan. *American Journal of Sociology, 97*(6), 1639–1657. https://doi.org/10.1086/229942",
    "Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring: Access and tracking through shadow education in China. *Oxford Review of Education, 44*(2), 221–238. https://doi.org/10.1080/03054985.2017.1389710",
]
head, refs = tail[:tail.index('## References')], tail[tail.index('## References'):]
lines = [l for l in refs.split('\n\n')[1:] if l.strip()]
entries = sorted(lines + NEW, key=lambda s: s.lower().replace('*', ''))
tail = head + '## References\n\n' + '\n\n'.join(entries) + '\n'

out = (H / 'paper_main.tmpl.md').read_text() + '\n' + (H / 'paper_notes.tmpl.md').read_text() + '\n' + tail
(H / 'paper_full.tmpl.md').write_text(out)
print('assembled', len(out.split()), 'words (template)')
