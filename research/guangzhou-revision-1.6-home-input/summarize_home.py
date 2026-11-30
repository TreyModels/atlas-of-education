"""Summarize draws_home.csv into summary_home.json and print it."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
R = list(csv.DictReader((ROOT / 'draws_home.csv').open()))
c = lambda k: np.array([float(r[k]) for r in R])
dist = lambda x: dict(zip(['p05', 'median', 'p95'], np.round(np.quantile(x, [.05, .5, .95]), 4).tolist()))
out = {}
for k in ['T', 'S', 'Sstar', 'poor40', 'rich40', 'poor10', 'rich10', 'R2zk', 'R2gk']:
    out[k] = {'rev1.4': dist(c('pub_' + k)), 'rev1.6': dist(c('new_' + k))}
out['share_S_below_1'] = {'rev1.4': float((c('pub_S') < 1).mean()), 'rev1.6': float((c('new_S') < 1).mean())}
out['share_gradient_shrinks'] = {'rev1.4': float((c('pub_R2gk') < c('pub_R2zk')).mean()),
                                 'rev1.6': float((c('new_R2gk') < c('new_R2zk')).mean())}
h = c('HOME_HS')
out['by_HOME_HS'] = [dict(lower=lo, upper=lo + .25, n=int(((h >= lo) & (h < lo + .25)).sum()),
                          S=float(np.median(c('new_S')[(h >= lo) & (h < lo + .25)])),
                          poor40=float(np.median(c('new_poor40')[(h >= lo) & (h < lo + .25)])),
                          rich40=float(np.median(c('new_rich40')[(h >= lo) & (h < lo + .25)])),
                          T=float(np.median(c('new_T')[(h >= lo) & (h < lo + .25)])))
                     for lo in (0, .25, .5, .75)]
# Partial rank correlations over all 34 inputs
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
    return dict(sorted(res.items(), key=lambda kv: -abs(kv[1])))
out['prcc_top8'] = {k: dict(list(prcc(c('new_' + k)).items())[:8]) for k in ['S', 'T', 'poor40']}
(ROOT / 'summary_home.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
