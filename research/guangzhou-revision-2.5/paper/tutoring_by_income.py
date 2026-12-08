"""Model tutoring take-up by household-income quintile, rev25 arm, 120 evenly spaced accepted settings (0.90 screen).
Reads ../run/rev25_results.csv for the accepted list; reruns the model (same seeds). Writes tutoring_by_income.json."""
import csv, json, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; R25 = H.parent
sys.path.insert(0, str(R25)); sys.path.insert(0, str(R25.parent / 'guangzhou-revision-1.6-home-input'))
import gz_v5, sweep
from fit_reality_v4 import setting
from rev25_common import draw_rev25, rev25_arms
f = lambda x, k: float(x[k])
acc = [int(x['draw']) for x in csv.DictReader((R25 / 'run' / 'rev25_results.csv').open())
       if x['rev25_accepted'] == '1' and f(x, 'in_ACAD') * (1 - f(x, 'in_QUOTA')) / (1 - f(x, 'in_NONHUKOU')) < 0.9]
pick = acc[::max(1, len(acc) // 120)][:120]
pre, post = [], []
for i in pick:
    p, q, r, s, seed, kw = setting(i)
    d = gz_v5.run(n=sweep.N, seed=seed, **rev25_arms(kw, draw_rev25(i))['rev25'])
    qi = np.minimum((np.argsort(np.argsort(d['income'])) * 5) // len(d['income']), 4)
    a = d['acad']; anyp = (d['term'] > 0) | (d['hol'] > 0)
    pre.append([d['pre'][qi == k].mean() for k in range(5)])
    post.append([anyp[a & (qi == k)].mean() for k in range(5)])
pre, post = np.array(pre), np.array(post)
out = dict(n_settings=len(pick), quintiles='household income, bottom to top',
           pre_gate_share_median=np.median(pre, 0).tolist(), pre_gate_overall_median=float(np.median(pre.mean(1))),
           post_gate_share_among_academic_median=np.median(post, 0).tolist(),
           top_to_bottom_ratio_pre_median=float(np.median(pre[:, 4] / np.maximum(pre[:, 0], 1e-9))))
(H / 'tutoring_by_income.json').write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
