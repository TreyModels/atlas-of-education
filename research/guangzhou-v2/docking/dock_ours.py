"""Docking, our side: the same shared outputs from v2 on the 297 kept-B settings, three regimes paired on seed.

  noban     BAN_RED = 0 (pre-2021)                       ~ Yang baseline
  base      calibrated restriction (as drawn)            ~ Yang ban_blackmarket (restriction with leakage)
  fullban   BAN_RED = 1 and post-gate tutoring off       ~ Yang ban_private
Outputs: participation (any stage, CFPS definition), its top-40 minus bottom-40 wealth gap, the unconditional
selective-place gap among local pupils (top/bottom 40% of wealth), and the equal-ability gap (top tenth of starting
ability, the paper's headline). Usage: python dock_ours.py WORKERS -> docking/results/ours_dock.csv/.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'battery'))
from final_common import V, kept_ids  # noqa: E402  (v2 shim)

REG = {'noban': {'BAN_RED': 0.0}, 'base': {},
       'fullban': {'BAN_RED': 1.0, 'TERM_SHARE': 0, 'HOL_SHARE': 0}}


def one(i):
    _, _, _, _, seed, kw = V.setting(i)
    rows = []
    for name, mod in REG.items():
        d = V.run(seed, **{**kw, **mod})
        m = V.C.moments(d); mt = V.metrics(d, 'b')
        w, l, u = d['logw'], d['hukou'], d['uni']
        lo, hi = np.quantile(w[l], [.4, .6])
        rows.append({'draw': i, 'regime': name, 'participation': m['any_stage'], 'part_gap40': m['gap40_any'],
                     'uncond_gap_pp': 100 * (u[l & (w >= hi)].mean() - u[l & (w <= lo)].mean()),
                     'able_gap_pp': 100 * (mt['b_rich40'] - mt['b_poor40'])})
    return rows


if __name__ == '__main__':
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = [r for rr in pool.map(one, sorted(kept_ids()), chunksize=1) for r in rr]
    df = pd.DataFrame(rows)
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    df.to_csv(out / 'ours_dock.csv', index=False)
    summ = {r: {c: float(g[c].median()) for c in ('participation', 'part_gap40', 'uncond_gap_pp', 'able_gap_pp')}
            for r, g in df.groupby('regime')}
    piv = df.pivot(index='draw', columns='regime')
    for c in ('uncond_gap_pp', 'able_gap_pp', 'participation'):
        summ[f'paired_{c}_base_minus_noban'] = float((piv[(c, 'base')] - piv[(c, 'noban')]).median())
        summ[f'paired_{c}_fullban_minus_noban'] = float((piv[(c, 'fullban')] - piv[(c, 'noban')]).median())
    summ['n_settings'] = int(df.draw.nunique()); summ['numpy'] = np.__version__
    (out / 'ours_dock.json').write_text(json.dumps(summ, indent=1) + '\n')
    print(json.dumps(summ, indent=1))
