"""Amendment 4: Paper C under selection into post-gate tutoring on expected gain.

TAKEUP_GAIN g tilts each academic pupil's term/holiday take-up probability by (1 + g (2 r - 1)), r = rank of the
pupil's tutoring-gain multiplier (eff_mult: talent and wealth slopes) among academic pupils. g > 0: pupils who gain
more take more tutoring (selection on gains); g < 0: the reverse. Same draws otherwise.
For every kept-B setting and g in {-1, -0.5, 0, 0.5, 1}: observational OLS coefficient (as F9c) vs (a) the F9c
assigned-gain measure and (b) the exact mean post-gate gain of tutored academic pupils in gaokao-SD units.
Usage: python paperc_takeup.py WORKERS -> results/paperc_takeup.csv, results/paperc_takeup.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from final_common import HERE, V, kept_ids  # v2 shim

GS = (-1.0, -0.5, 0.0, 0.5, 1.0)


def one(i):
    _, _, _, _, seed, kw = V.setting(i)
    rows = []
    for g in GS:
        k2 = {**kw, 'TAKEUP_GAIN': g}
        d = V.run(seed, **k2)
        beta, f9c = V.shortfall(d, k2)
        a = d['acad']; D = (d['term'] | d['hol'])
        exact = float(d['post_gain_v6'][a & D].mean() / d['sd_gk0']) if (a & D).any() else float('nan')
        rows.append({'draw': i, 'g': g, 'beta_obs': beta, 'gain_f9c': f9c, 'gain_exact': exact,
                     'takeup': float(D[a].mean()), 'gap': 100 * (V.metrics(d, 'b')['b_rich40'] - V.metrics(d, 'b')['b_poor40'])})
    return rows


if __name__ == '__main__':
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = [r for rr in pool.map(one, sorted(kept_ids()), chunksize=1) for r in rr]
    df = pd.DataFrame(rows); df.to_csv(HERE / 'paperc_takeup.csv', index=False)
    out = {'numpy': np.__version__, 'by_g': []}
    for g, x in df.groupby('g'):
        out['by_g'].append({'g': g, 'n': int(len(x)), 'takeup_median': float(x.takeup.median()),
                            'beta_median': float(x.beta_obs.median()), 'gain_exact_median': float(x.gain_exact.median()),
                            'below_f9c': f"{int((x.beta_obs < x.gain_f9c).sum())}/{len(x)}",
                            'below_exact': f"{int((x.beta_obs < x.gain_exact).sum())}/{len(x)}",
                            'gap_median': float(x.gap.median())})
    (HERE / 'paperc_takeup.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))
