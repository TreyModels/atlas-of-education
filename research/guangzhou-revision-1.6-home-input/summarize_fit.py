"""Summarize draws_fit.csv: all settings vs those matching the targets (summary_fit.json)."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
R = list(csv.DictReader((ROOT / 'draws_fit.csv').open()))
c = lambda k, m=None: (lambda x: x if m is None else x[m])(np.array([float(r[k]) for r in R]))
acc = c('accepted') == 1
q = lambda x: [round(float(v), 4) for v in np.quantile(x, [.5, .05, .95])]
out = {'settings': len(R), 'accepted': int(acc.sum()),
       'targets': {'pre_share': [0.15, 0.30], 'post_share': [0.20, 0.40], 'R2zk': [0.08, 0.17]}}
for name, m in (('all', np.ones(len(R), bool)), ('fitted', acc)):
    d = {k: q(c('fit_' + k, m)) for k in ['poor40', 'rich40', 'poor10', 'rich10', 'S', 'Sstar', 'T',
                                          'pre_share', 'post_share', 'R2zk', 'R2gk']}
    d['gap40'] = q(c('fit_rich40', m) - c('fit_poor40', m))
    d['S_below_1'] = float((c('fit_S', m) < 1).mean())
    gap_fit = c('fit_rich40', m) - c('fit_poor40', m); gap_0 = c('notut_rich40', m) - c('notut_poor40', m)
    d['tutoring_effect_gap_pp'] = q(100 * (gap_fit - gap_0))
    d['tutoring_effect_poor_pp'] = q(100 * (c('fit_poor40', m) - c('notut_poor40', m)))
    d['tutoring_share_of_gap'] = q((gap_fit - gap_0) / gap_fit)
    out[name] = d
# What the targets pin down: prior (all) vs fitted medians of each input
inputs = list(json.loads((ROOT / 'ranges.json').read_text())) + ['HOME_HS', 'BOARD_HOME']
shift = {k: (round(float(np.median(c(k))), 3), round(float(np.median(c(k, acc))), 3)) for k in inputs}
out['input_median_all_vs_fitted'] = dict(sorted(shift.items(), key=lambda kv: -abs(kv[1][1] - kv[1][0]) /
                                                (np.ptp(c(kv[0])) or 1)))
# Within fitted: fade-out evidence subset and strong (Korean-end) tutoring effects
for name, m in (('fitted_decay_ge_0.5', acc & (c('DECAY') >= .5)),
                ('fitted_strong_tutoring', acc & (c('PRE_EFF') >= .1) & (c('POST_EFF') >= .066))):
    out[name] = dict(n=int(m.sum()), poor40=q(c('fit_poor40', m)), rich40=q(c('fit_rich40', m)),
                     S=q(c('fit_S', m)), tutoring_effect_gap_pp=q(100 * ((c('fit_rich40', m) - c('fit_poor40', m))
                                                                      - (c('notut_rich40', m) - c('notut_poor40', m)))))
(ROOT / 'summary_fit.json').write_text(json.dumps(out, indent=1) + '\n')
for k in ('all', 'fitted'):
    d = out[k]; print(k, {x: d[x] for x in ['poor40', 'rich40', 'gap40', 'S', 'Sstar', 'T', 'post_share', 'pre_share', 'R2zk', 'tutoring_effect_gap_pp', 'tutoring_share_of_gap', 'S_below_1']})
print('pinned down:', list(out['input_median_all_vs_fitted'].items())[:8])
print({k: out[k] for k in ('fitted_decay_ge_0.5', 'fitted_strong_tutoring')})
