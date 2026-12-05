"""Phase 2 external validation: compare the FROZEN 342-setting ensemble against Yang (2026) / CFPS moments.

No frozen file is modified. Two layers:
  A. Analytic model equivalents computed from the drawn inputs alone (all 20,480 rows of the frozen sweep):
     no-ban and post-ban pre-gate participation, and the top-40 minus bottom-40 participation gap.
     The model's wealth rank wr is uniform by construction, so expectations are integrated on a grid and
     then cross-checked against the saved rev26_pre_share / rev26_pre_q1 / rev26_pre_q4 columns.
  B. Per-pupil equivalents that need one model run per setting (the kept 342 by default, or all 20,480):
     any-stage participation (pre-gate plus post-gate academic) and the admission-sensitivity analogue
     P(uni | top 20% zk) - P(uni | bottom 20% zk), local-hukou pupils.

Usage: python3 cfps_validate.py [WORKERS] [--all]
Writes cfps_validate_settings.csv, cfps_validate.json and cfps_validate.txt next to the caller's CWD.
"""
import csv
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parent.parent
sys.path.insert(0, str(RESEARCH / 'guangzhou-final'))
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting, SRC26  # noqa: E402

GRID = (np.arange(25_000) + 0.5) / 25_000.0  # uniform wealth-rank grid


def clip01(x):
    return np.clip(x, 0.0, 1.0)


def analytic_row(r):
    """Model-equivalent participation moments from the drawn inputs (no model run)."""
    ps = float(r['in_PRE_SHARE'])
    slope = float(r['in_PRE_SLOPE'])
    bred = float(r['in_BAN_RED'])
    bgrad = float(r['in_BAN_GRAD'])
    acad = float(r['in_ACAD'])
    post = float(r['rev26_post_share'])
    wr = GRID
    pre_base = clip01(ps * (1.0 + slope * (2.0 * wr - 1.0)))
    ban_eff = clip01(bred * (1.0 + bgrad * (1.0 - 2.0 * wr)))
    pre_obs = pre_base * (1.0 - ban_eff)
    top40, bot40 = wr >= 0.6, wr < 0.4
    # any-stage participation among ages 12-18: non-academic pupils only have the pre-gate stage;
    # academic pupils can also buy post-gate term/holiday tutoring.
    def any_stage(pre_mean):
        return (1.0 - acad) * pre_mean + acad * (1.0 - (1.0 - pre_mean) * (1.0 - post))
    return {
        'draw': int(r['draw']),
        'noban_pre': float(pre_base.mean()),
        'postban_pre': float(pre_obs.mean()),
        'noban_any': float(any_stage(pre_base.mean())),
        'postban_any': float(any_stage(pre_obs.mean())),
        'noban_gap40': float(pre_base[top40].mean() - pre_base[bot40].mean()),
        'postban_gap40': float(pre_obs[top40].mean() - pre_obs[bot40].mean()),
        'saved_pre_share': float(r['rev26_pre_share']),
        'saved_post_share': float(r['rev26_post_share']),
    }


def run_one(i):
    seed, kw = main_setting(i)
    d = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    local = d['hukou']
    pre = d['pre']
    post = (d['term'] > 0) | (d['hol'] > 0)
    acad = d['acad']
    any_stage = np.where(acad, 1.0 - (1.0 - pre) * (1.0 - post), pre)
    wr = d['wr']
    top40, bot40 = wr >= 0.6, wr < 0.4
    zk = d['zk']
    def adm_sens(mask):
        if mask.sum() == 0:
            return float('nan')
        lo = np.quantile(zk[mask], 0.20)
        hi = np.quantile(zk[mask], 0.80)
        top, bot = mask & (zk >= hi), mask & (zk <= lo)
        if top.sum() == 0 or bot.sum() == 0:
            return float('nan')
        return float(d['uni'][top].mean() - d['uni'][bot].mean())
    m = metrics(d, 'base')
    return {
        'draw': int(i),
        'run_any_participation': float(any_stage.mean()),
        'run_pre_share': float(pre.mean()),
        'run_post_share': float(post[acad].mean()),
        'run_gap40_any': float(any_stage[top40].mean() - any_stage[bot40].mean()),
        'run_gap40_pre': float(pre[top40].mean() - pre[bot40].mean()),
        'adm_sens_local': adm_sens(local),
        'adm_sens_all': adm_sens(np.ones_like(local, dtype=bool)),
        'saved_pre_share': float(m['base_pre_share']),
        'saved_T': float(m['base_T']), 'saved_S': float(m['base_S']), 'saved_Sstar': float(m['base_Sstar']),
        'saved_poor40': float(m['base_poor40']), 'saved_rich40': float(m['base_rich40']),
    }


def q(v, p):
    v = [x for x in v if np.isfinite(x)]
    if not v:
        return float('nan')
    return float(np.quantile(v, p))


def summarise(rows, label):
    out = {'label': label, 'n': len(rows)}
    for k in ('noban_pre', 'postban_pre', 'noban_any', 'postban_any', 'noban_gap40', 'postban_gap40',
              'run_any_participation', 'run_gap40_any', 'run_gap40_pre', 'adm_sens_local', 'adm_sens_all'):
        vals = [r.get(k) for r in rows if r.get(k) is not None]
        if vals:
            out[k] = {'median': q(vals, .5), 'p10': q(vals, .1), 'p90': q(vals, .9),
                      'min': min(vals), 'max': max(vals)}
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    allflag = '--all' in sys.argv
    w = int(args[0]) if args else 40
    allrows = list(csv.DictReader(SRC26.open()))
    ids = [int(r['draw']) for r in allrows] if allflag else [int(r['draw']) for r in kept_rows()]
    by_id = {int(r['draw']): r for r in allrows}
    t0 = time.time()
    arows = [analytic_row(by_id[i]) for i in ids]
    # cross-check the analytic pre_share against the saved column; the saved value is a cohort sample
    # mean, so agreement is expected only up to sampling noise (~sqrt(p(1-p)/N_PUPILS) ~ 0.002)
    chk = [abs(a['postban_pre'] - a['saved_pre_share']) for a in arows]
    lines = []
    lines.append('Phase 2 external validation of the frozen ensemble')
    lines.append('settings: %d  workers: %d  model N=%d' % (len(ids), w, N_PUPILS))
    lines.append('analytic post-ban pre_share vs saved rev26_pre_share: max abs diff %.3e' % (max(chk) if chk else float('nan')))
    print('A: analytic rows done', flush=True)
    t1 = time.time()
    rrows = []
    with ProcessPoolExecutor(max_workers=w) as ex:
        for j, r in enumerate(ex.map(run_one, ids, chunksize=4), 1):
            rrows.append(r)
            if j % 100 == 0 or j == len(ids):
                print('  B: %d/%d runs' % (j, len(ids)), flush=True)
    t2 = time.time()
    merged = {}
    for a, b in zip(arows, rrows):
        assert a['draw'] == b['draw']
        merged[a['draw']] = {**a, **{k: v for k, v in b.items() if k != 'draw'}}
    out = {'n_settings': len(ids), 'all_20480': allflag,
           'analytic_wall_s': t1 - t0, 'run_wall_s': t2 - t1,
           'summary': summarise(list(merged.values()), 'ensemble'),
           'crosscheck_max_abs_diff_pre_share': max(chk) if chk else float('nan'),
           'settings': list(merged.values())}
    (HERE / 'cfps_validate.json').write_text(json.dumps(out, indent=1))
    cols = ['draw', 'noban_pre', 'postban_pre', 'noban_any', 'postban_any', 'noban_gap40', 'postban_gap40',
            'run_any_participation', 'run_pre_share', 'run_post_share', 'run_gap40_any', 'run_gap40_pre',
            'adm_sens_local', 'adm_sens_all', 'saved_T', 'saved_S', 'saved_Sstar',
            'saved_poor40', 'saved_rich40', 'saved_pre_share', 'saved_post_share']
    with (HERE / 'cfps_validate_settings.csv').open('w', newline='') as f:
        wtr = csv.DictWriter(f, fieldnames=cols)
        wtr.writeheader()
        for r in merged.values():
            wtr.writerow({k: r.get(k) for k in cols})
    s = out['summary']
    lines.append(json.dumps({k: v for k, v in s.items() if k != 'label'}, indent=1))
    lines.append('RESULT: v15 rows written (%d settings)' % len(ids))
    txt = '\n'.join(lines) + '\n'
    (HERE / 'cfps_validate.txt').write_text(txt)
    print(txt)


if __name__ == '__main__':
    main()
