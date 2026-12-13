"""v2 break-even (tipping-point) analysis. Declared in V2_SPEC amendment 3 before running.

Break-even points use natural thresholds only: the gap reaching zero, and a mechanism changing rank.

Part 1 (no runs, from the v2 sweep): gap against HOME_WSHARE and against BOARD_SEL among kept-B settings:
  binned medians with bootstrap 90% intervals; the share at which the median gap would reach 0 (linear
  extrapolation if not reached inside [0, 1]); the largest paired boarding effect in any BOARD_SEL band.
Part 2 (runs): tutoring multiplier k in {1, 1.5, 2, 3, 4, 6, 8} applied to PRE_EFF and POST_EFF on every kept-B
  setting (same seed). For each k: gap, one-at-a-time contributions of tutoring (base - notut) and home
  (base - nohome), and whether the setting still passes the v2 calibration (filter B, incl. the CFPS moments,
  which needs the noban run). Break-even k = smallest k at which the median tutoring contribution >= the median
  home contribution, overall and among settings still passing.
Usage: python breakeven_v2.py WORKERS  -> results/breakeven_v2.json, results/breakeven_tutoring.csv
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from final_common import HERE, V, kept_ids  # v2 shim

KS = (1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0)


def gap(m, t):
    return 100.0 * (m[t + '_rich40'] - m[t + '_poor40'])


def one(i):
    p, q, r, s, seed, kw = V.setting(i)
    out = []
    for k in KS:
        kk = {**kw, 'PRE_EFF': kw['PRE_EFF'] * k, 'POST_EFF': kw['POST_EFF'] * k}
        d = V.run(seed, **kk)
        mb = V.metrics(d, 'base')
        row = dict(mb)
        row.update({f'base_{a}': b for a, b in V.quartile_ratios(d).items()})
        row['local_demand'] = V.local_demand(p)
        mm = V.C.moments(d)
        row['m_postban_any'] = mm['any_stage']
        mn = V.C.moments(V.run(seed, **{**kk, 'BAN_RED': 0.0}))
        row['m_noban_any'] = mn['any_stage']; row['m_noban_gap40'] = mn['gap40_any']
        g0 = gap(mb, 'base')
        gt = gap(V.metrics(V.run(seed, **{**kk, 'PRE_EFF': 0.0, 'POST_EFF': 0.0}), 'x'), 'x')
        gh = gap(V.metrics(V.run(seed, **{**kk, 'HOME': 0.0}), 'x'), 'x')
        out.append({'draw': i, 'k': k, 'gap': g0, 'tut_contrib': g0 - gt, 'home_contrib': g0 - gh,
                    'passes_B': int(V.accept_B(row)), 'T': mb['base_T']})
    return out


def bins_boot(x, y, edges, rng):
    res = []
    for a, b in zip(edges[:-1], edges[1:]):
        v = y[(x >= a) & (x <= b)]
        bs = [np.median(rng.choice(v, v.size)) for _ in range(1000)] if v.size else [np.nan]
        res.append({'lo': float(a), 'hi': float(b), 'n': int(v.size), 'median': float(np.median(v)) if v.size else None,
                    'p05': float(np.quantile(bs, .05)), 'p95': float(np.quantile(bs, .95))})
    return res


def part1():
    rng = np.random.default_rng(20261213)
    d = pd.read_csv(V.OUT / 'v2_sweep_0_20480.csv.gz') if (V.OUT / 'v2_sweep_0_20480.csv.gz').exists() \
        else pd.read_csv(V.OUT / 'v2_sweep_0_20480.csv')
    k = d[(d['acc_B'] == 1)]
    g = 100 * (k['base_rich40'] - k['base_poor40']).to_numpy()
    g1 = 100 * (k['v1s_rich40'] - k['v1s_poor40']).to_numpy()
    s = k['in_HOME_WSHARE'].to_numpy(); b = k['in_BOARD_SEL'].to_numpy()
    slope, icpt = np.polyfit(s, g, 1)
    boots = []
    for _ in range(1000):
        j = rng.integers(0, s.size, s.size); sl, ic = np.polyfit(s[j], g[j], 1); boots.append((sl, ic, -ic / sl if sl else np.nan))
    boots = np.array(boots)
    return {
        'n_kept_B': int(len(k)),
        'gap_by_HOME_WSHARE': bins_boot(s, g, np.linspace(0, 1, 6), rng),
        'gap_linear_in_share': {'slope_pp_per_unit_share': float(slope), 'gap_at_share0_pp': float(icpt),
                                'gap_at_share0_p05': float(np.quantile(boots[:, 1], .05)),
                                'gap_at_share0_p95': float(np.quantile(boots[:, 1], .95)),
                                'share_where_gap_zero': float(-icpt / slope) if slope else None},
        'share_of_kept_settings_with_gap_le_0': float(np.mean(g <= 0)),
        'paired_change_by_BOARD_SEL': bins_boot(b, g - g1, np.linspace(-1, 1, 5), rng),
    }


def part2(workers):
    ids = sorted(kept_ids())
    with ProcessPoolExecutor(workers) as pool:
        rows = [r for rr in pool.map(one, ids, chunksize=1) for r in rr]
    df = pd.DataFrame(rows)
    df.to_csv(HERE / 'breakeven_tutoring.csv', index=False)
    summ = []
    for k, g in df.groupby('k'):
        gp = g[g.passes_B == 1]
        summ.append({'k': k, 'n': int(len(g)), 'n_still_passing_B': int(len(gp)),
                     'gap_median': float(g.gap.median()), 'tut_contrib_median': float(g.tut_contrib.median()),
                     'home_contrib_median': float(g.home_contrib.median()),
                     'share_settings_tut_ge_home': float((g.tut_contrib >= g.home_contrib).mean()),
                     'passing_tut_contrib_median': float(gp.tut_contrib.median()) if len(gp) else None,
                     'passing_home_contrib_median': float(gp.home_contrib.median()) if len(gp) else None})
    be = next((x['k'] for x in summ if x['tut_contrib_median'] >= x['home_contrib_median']), None)
    bep = next((x['k'] for x in summ if x['passing_tut_contrib_median'] is not None
                and x['passing_tut_contrib_median'] >= x['passing_home_contrib_median']), None)
    return {'by_k': summ, 'breakeven_k_all': be, 'breakeven_k_still_passing': bep,
            'note': 'None = not reached within k <= 8'}


if __name__ == '__main__':
    out = {'numpy': np.__version__, 'part1': part1()}
    print(json.dumps(out['part1']['gap_linear_in_share'], indent=1), flush=True)
    out['part2'] = part2(int(sys.argv[1]))
    (HERE / 'breakeven_v2.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out['part2'], indent=1))
