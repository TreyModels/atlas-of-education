"""Apply the declared v2 filters to the sweep; write kept sets and a descriptive summary (no pass/fail claims).

Writes outputs/v2_kept_A.csv, v2_kept_B.csv, v2_accept_summary.json.
"""
import json

import numpy as np
import pandas as pd

import v2_common as V

df = pd.read_csv(V.OUT / 'v2_sweep_0_20480.csv')
err = int((df['error'].fillna('') != '').sum())
ok = df[df['error'].fillna('') == '']
gap = lambda d, t='base': 100 * (d[t + '_rich40'] - d[t + '_poor40'])
summ = {'n_rows': int(len(df)), 'n_errors': err}
for tag in ('A', 'B'):
    k = ok[ok['acc_' + tag] == 1]
    k[['draw']].to_csv(V.OUT / f'v2_kept_{tag}.csv', index=False)
    s = {'n_kept': int(len(k))}
    if len(k):
        for col in ('in_HOME_WSHARE', 'in_BOARD_SEL', 'in_HOME', 'in_TAL_WEALTH', 'in_DECAY', 'in_PRE_SLOPE'):
            if col in k:
                s[col] = {q: float(np.quantile(k[col], q)) for q in (0.1, 0.25, 0.5, 0.75, 0.9)}
        # posterior vs prior for the wealth share: kept fraction by fifth of the prior
        bins = np.linspace(0, 1, 6)
        s['kept_rate_by_WSHARE_fifth'] = [float(((ok['in_HOME_WSHARE'] >= a) & (ok['in_HOME_WSHARE'] < b) & (ok['acc_' + tag] == 1)).sum()
                                                / max(1, ((ok['in_HOME_WSHARE'] >= a) & (ok['in_HOME_WSHARE'] < b)).sum()))
                                          for a, b in zip(bins[:-1], bins[1:])]
        s['gap_pp'] = {'median': float(gap(k).median()), 'p10': float(gap(k).quantile(.1)), 'p90': float(gap(k).quantile(.9))}
        s['gap_v1s_same_draws_pp'] = float(gap(k, 'v1s').median())
        s['paired_gap_change_median_pp'] = float((gap(k) - gap(k, 'v1s')).median())
        for m in ('T', 'S', 'Sstar'):
            s[m] = {'v2': float(k['base_' + m].median()), 'v1s': float(k['v1s_' + m].median())}
        s['paperC_obs_below_true'] = f"{int((k['beta_obs'] < k['gain_true']).sum())}/{len(k)}"
    summ[tag] = s
# how often the v1-structure version of each draw passes would need its own run; the corrected CFPS sweep is
# the archived answer (B n=317), reported alongside.
summ['reference_corrected_cfps_B_n'] = 317
(V.OUT / 'v2_accept_summary.json').write_text(json.dumps(summ, indent=1))
print(json.dumps(summ, indent=1))
