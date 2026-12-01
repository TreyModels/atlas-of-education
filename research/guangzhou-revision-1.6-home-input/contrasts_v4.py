"""Revision 2.3 contrasts on the accepted settings of draws_fit4.csv (TUT_STD, BOARD_LINK, ROUTE_STD; GROW, DYN_COMP as drawn; all arms paired on the setting's cohort seed).

Per accepted setting (fit_reality_v4.setting) runs:
  base      as drawn
  nored     BAN_RED=0 (no restriction)                 -> (a) Double Reduction restriction at EFF_SLOPE=0
  eff50_nored  BAN_RED=0 at EFF_SLOPE=0.5 (compare eff50) -> (a') restriction with the intensive margin carried into the contrast
  grad0/1   BAN_RED=0.4 with BAN_GRAD=0 / 1            -> (a) evenly borne vs poorer families comply more
  ra_on/off REASSIGN_CLASS True/False, TEACHER_PERSIST=False in both  -> (b) controlled class reassignment
  eff50/75  EFF_SLOPE=0.5 / 0.75 (base is EFF_SLOPE=0); notut = PRE_EFF=POST_EFF=0 -> (c) intensive margin
Also from the base run: (d) non-local pupils, (e) inequality indices (inequality_indices.indices).
Seed robustness: for the first 64 accepted settings, 8 extra cohort seeds, as drawn vs BAN_RED=0.
Writes contrasts_v4.csv, contrasts_v4_seeds.csv, inequality_indices_v4.csv.
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import gz_v5, sweep
from fit_reality_v4 import setting as setting4, SEED
from inequality_indices import indices

ROOT = Path(__file__).resolve().parent
N_SEEDS, N_ROB = 8, 64


def kwargs(i):
    p, q, r, s, seed, kw = setting4(i)
    return seed, kw


def m(d, tag):
    f = sweep.floor_rates(d)
    return {f'{tag}_poor40': f['floor10_poor40'], f'{tag}_rich40': f['floor10_rich40'],
            f'{tag}_S': sweep.rates(d, d['uni'], 'zk'), f'{tag}_T': sweep.rates(d, d['uni'], 'tal')}


def nonlocal_stats(d):
    loc, uni, tal, w = d['hukou'], d['uni'], d['tal'], d['logw']
    nl = ~loc
    able = tal >= np.quantile(tal, .9)                      # cohort-wide top 10% of ability
    nl_med = np.median(w[nl]); l_med = np.median(w[loc])
    groups = {"local": loc, "nonlocal": nl, **dict( nl_poorhalf=nl & (w <= nl_med), nl_richhalf=nl & (w > nl_med),
                  local_poorhalf=loc & (w <= l_med), local_richhalf=loc & (w > l_med))}
    out = {}
    for k, g in groups.items():
        out[f'nlcap_{k}'] = float(uni[able & g].mean()) if (able & g).any() else np.nan
        out[f'nlcap_n_{k}'] = int((able & g).sum())
    out.update({k: v for k, v in sweep.nonhukou_paths(d).items()})
    return out


def one(i):
    seed, kw = kwargs(i)
    run = lambda **mod: gz_v5.run(n=sweep.N, seed=seed, **{**kw, **mod})
    out = dict(draw=i, seed=seed)
    base = run()
    out.update(m(base, 'base'))
    out.update(m(run(BAN_RED=0.0), 'nored'))
    out.update(m(run(BAN_RED=0.4, BAN_GRAD=0.0), 'grad0'))
    out.update(m(run(BAN_RED=0.4, BAN_GRAD=1.0), 'grad1'))
    out.update(m(run(REASSIGN_CLASS=True, TEACHER_PERSIST=False), 'ra_on'))
    out.update(m(run(REASSIGN_CLASS=False, TEACHER_PERSIST=False), 'ra_off'))
    out.update(m(run(EFF_SLOPE=0.5), 'eff50'))
    out.update(m(run(EFF_SLOPE=0.75), 'eff75'))
    out.update(m(run(EFF_SLOPE=0.5, BAN_RED=0.0), 'eff50_nored'))
    out.update(m(run(PRE_EFF=0.0, POST_EFF=0.0), 'notut'))
    out.update(nonlocal_stats(base))
    ind = indices(base)
    return out, dict(draw=i, seed=seed, **ind)


def seeds(i):
    seed0, kw = kwargs(i)
    out = []
    for k, s in enumerate(np.random.SeedSequence([SEED, i, 7]).generate_state(N_SEEDS)):
        s = int(s)
        a = gz_v5.run(n=sweep.N, seed=s, **kw); b = gz_v5.run(n=sweep.N, seed=s, **{**kw, 'BAN_RED': 0.0})
        r = dict(draw=i, k=k, seed=s); r.update(m(a, 'base')); r.update(m(b, 'nored')); out.append(r)
    return out


def write(path, rows):
    with path.open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


if __name__ == '__main__':
    acc = [int(r['draw']) for r in csv.DictReader((ROOT / 'draws_fit4.csv').open()) if r['accepted'] == '1']
    with ProcessPoolExecutor(4) as pool:
        res = list(pool.map(one, acc, chunksize=8))
        write(ROOT / 'contrasts_v4.csv', [a for a, b in res])
        write(ROOT / 'inequality_indices_v4.csv', [b for a, b in res])
        sd = [r for rows in pool.map(seeds, acc[:N_ROB], chunksize=2) for r in rows]
        write(ROOT / 'contrasts_v4_seeds.csv', sd)
    print('done', len(acc))
