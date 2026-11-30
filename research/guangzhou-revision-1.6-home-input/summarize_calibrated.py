"""Summarize draws_calibrated.csv into summary_calibrated.json (the numbers used in the Revision 2.0 draft)."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
R = list(csv.DictReader((ROOT / 'draws_calibrated.csv').open()))
c = lambda k: np.array([float(r[k]) for r in R])
q = lambda x: [round(float(v), 4) for v in np.quantile(x, [.5, .05, .95])]
out = {'n_settings': len(R)}
for k in ['T', 'S', 'Sstar', 'poor40', 'rich40', 'poor10', 'rich10', 'poor40_top5', 'rich40_top5',
          'R2zk', 'R2gk', 'pre_share', 'post_share']:
    out[k] = q(c('cal_' + k))
out['gap40'] = q(c('cal_rich40') - c('cal_poor40'))
out['S_below_1'] = float((c('cal_S') < 1).mean())
out['gradient_shrinks'] = float((c('cal_R2gk') < c('cal_R2zk')).mean())
# Tutoring's learning effect: calibrated minus same purchases with zero effect
out['tutoring_effect'] = dict(poor40_pp=q(100 * (c('cal_poor40') - c('notut_poor40'))),
                              rich40_pp=q(100 * (c('cal_rich40') - c('notut_rich40'))),
                              gap_pp=q(100 * ((c('cal_rich40') - c('cal_poor40')) - (c('notut_rich40') - c('notut_poor40')))),
                              share_of_gap=q(((c('cal_rich40') - c('cal_poor40')) - (c('notut_rich40') - c('notut_poor40')))
                                             / (c('cal_rich40') - c('cal_poor40'))))
# One-way sensitivity: thirds of each key input's range
keys = ['DECAY', 'HOME', 'TEACH_ZONE', 'TEACH_SD', 'SCHOOL_VA', 'NOISE', 'PRE_EFF', 'POST_EFF', 'HOME_HS',
        'BOARD_HOME', 'TAL_WEALTH', 'NONHUKOU', 'ART_SHARE', 'REBAND_PERF', 'PEER', 'TOP_TEACH']
out['thirds'] = {}
for k in keys:
    x = c(k); cuts = np.quantile(x, [1/3, 2/3]); rows = []
    for lo, hi, name in ((-np.inf, cuts[0], 'low'), (cuts[0], cuts[1], 'mid'), (cuts[1], np.inf, 'high')):
        m = (x >= lo) & (x < hi) if hi != np.inf else x >= lo
        rows.append(dict(band=name, range=[round(float(x[m].min()), 3), round(float(x[m].max()), 3)],
                         poor40=round(float(np.median(c('cal_poor40')[m])), 4),
                         rich40=round(float(np.median(c('cal_rich40')[m])), 4),
                         S=round(float(np.median(c('cal_S')[m])), 4), T=round(float(np.median(c('cal_T')[m])), 4)))
    out['thirds'][k] = rows
# DECAY subset suggested by fade-out evidence
m = c('DECAY') >= .5
out['decay_ge_0.5'] = dict(n=int(m.sum()), poor40=q(c('cal_poor40')[m]), rich40=q(c('cal_rich40')[m]),
                           S=q(c('cal_S')[m]), T=q(c('cal_T')[m]))
# Partial rank correlations, all varied inputs
inputs = [k for k in json.loads((ROOT / 'ranges.json').read_text())] + ['HOME_HS', 'BOARD_HOME']
rank = lambda x: (np.argsort(np.argsort(x)) + .5) / len(x)
X = np.column_stack([rank(c(k)) for k in inputs])
def prcc(y):
    y = rank(y); res = {}
    for j, k in enumerate(inputs):
        Z = np.column_stack([np.ones(len(y)), np.delete(X, j, 1)])
        rx = X[:, j] - Z @ np.linalg.lstsq(Z, X[:, j], rcond=None)[0]
        ry = y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]
        res[k] = round(float(np.corrcoef(rx, ry)[0, 1]), 3)
    return dict(sorted(res.items(), key=lambda kv: -abs(kv[1]))[:10])
out['prcc'] = {k: prcc(c('cal_' + k)) for k in ['poor40', 'S', 'T']}
(ROOT / 'summary_calibrated.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps({k: v for k, v in out.items() if k not in ('thirds',)}, indent=1))
for k, rows in out['thirds'].items():
    print(k, ' | '.join(f"{r['band']} {r['range'][0]}-{r['range'][1]}: poor {r['poor40']:.3f} rich {r['rich40']:.3f} S {r['S']:.2f} T {r['T']:.2f}" for r in rows))
