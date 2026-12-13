"""Re-run the frozen v1 main model (342 settings, guangzhou-final/final_arms.csv) on the current NumPy and compare
with the archived NumPy 1.24.3 results. Reports differences; it does not gate on them.

Also re-checks acceptance: does each of the 342 still pass the frozen screens on the current platform?
Usage: python frozen_check.py WORKERS   -> outputs/frozen_check.json, outputs/frozen_check.csv
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FINAL = HERE.parents[1] / 'guangzhou-final'
sys.path.insert(0, str(FINAL))
from final_common import *  # noqa: E402,F401,F403  (frozen; sets the frozen sys.path)
from rev26_common import accepted, quartile_ratios, GRAD_TARGET  # noqa: E402

KEYS = ['S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk']
ref = pd.read_csv(FINAL / 'final_arms.csv').set_index('draw')


def one(i):
    seed, p = main_setting(int(i))
    d = gz_v5.run(n=N_PUPILS, seed=seed, **p)
    m = metrics(d, 'base')
    ratio = quartile_ratios(d)['pre_ratio']
    ok = bool(accepted(m, 'base') and GRAD_TARGET[0] <= ratio <= GRAD_TARGET[1] and local_demand(p) < .9)
    r = ref.loc[i]
    row = {'draw': int(i), 'still_accepted': ok}
    for k in KEYS:
        row['new_' + k] = m['base_' + k]
        row['diff_' + k] = m['base_' + k] - float(r['base_' + k])
    return row


if __name__ == '__main__':
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = list(pool.map(one, ref.index, chunksize=1))
    df = pd.DataFrame(rows)
    out = HERE.parent / 'outputs'
    out.mkdir(exist_ok=True)
    df.to_csv(out / 'frozen_check.csv', index=False)
    gap_old = 100 * (ref['base_rich40'] - ref['base_poor40'])
    gap_new = 100 * (df.set_index('draw')['new_rich40'] - df.set_index('draw')['new_poor40'])
    summ = {'numpy': np.__version__, 'pandas': pd.__version__, 'n': len(df),
            'still_accepted': int(df['still_accepted'].sum()),
            'max_abs_diff': {k: float(df['diff_' + k].abs().max()) for k in KEYS},
            'n_draws_any_diff_gt_1e-12': int((df[[f'diff_{k}' for k in KEYS]].abs() > 1e-12).any(axis=1).sum()),
            'median_gap_pp_archived': float(gap_old.median()), 'median_gap_pp_now': float(gap_new.median())}
    (out / 'frozen_check.json').write_text(json.dumps(summ, indent=1))
    print(json.dumps(summ, indent=1))
