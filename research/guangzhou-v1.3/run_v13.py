"""v1.3: all 20,480 v1 worlds, each CALIBRATED to tutoring data, then FILTERED on structural targets (TARGETS.md).

Per world i (v1's inputs and cohort seed, F.main_setting(i)):
 1. Calibration targets drawn from the data's range (stream 43): no-ban and post-ban pre-exam take-up, rich/poor
    quartile ratio on survey income, push-ahead ratio by class rank, survey-income reliability, senior-high take-up.
 2. gz_v13 solves pre-exam level, wealth slope, skill selection and ban size (expected values); an outer search scales
    TERM_SHARE and HOL_SHARE together so senior-high take-up among academic pupils hits its target.
 3. Filters: local demand < 0.9 (v1), R2 of zhongkao on wealth 0.08-0.17 (v1), academic-track gap by survey income
    (CFPS 2020/2022, children past junior high). Skill gap at 15 is reported, not filtered (implied by R2zk).
 4. Kept worlds: v1's six-player Shapley of the gap (64 paired runs), no-ban arm, effect grid (PRE_EFF 0.05-1.5).
Usage: python run_v13.py WORKERS [LIMIT] [IDS=all|kept]   -> results/v13_{all|subN}.csv
"""
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
R = HERE.parent
sys.path.insert(0, str(R / 'guangzhou-final'))
sys.path.insert(0, str(HERE))
import final_common as F  # noqa: E402
import gz_v13  # noqa: E402

N = F.N_PUPILS
TARGET_RANGES = {
    'nob': (0.25, 0.40),     # academic take-up before the ban: CFPS 2020 academic 0.251 (Guangdong 2016 0.262); CIEFR 2017 0.381
    'post': (0.18, 0.23),    # after the ban: CFPS Guangdong 0.18, Liu et al. 0.1975, CIEFR 2025 0.201, CFPS national 0.224
    'skill': (1.8, 2.3),     # class rank top 55% / bottom 7.5% (CFPS answer shares): CFPS 2022 1.84, 2020 2.24
    'post_hs': (0.33, 0.50), # senior-high take-up, academic pupils: CFPS academic 0.34-0.35, any 0.44-0.49; Wei 2024 0.396
}
# Rich/poor ratio and the reliability of the income measure come from the same source (review 13 Dec):
#   CFPS 2022: one-year household income, ratio 2.16 -> ratio U(2.0, 2.4), reliability U(0.60, 0.85)
#   CIEFR 2025: ratio 3.97 on a steadier household measure -> ratio U(3.5, 4.5), reliability U(0.80, 0.95)
SOURCES = {'cfps': ((2.0, 2.4), (0.60, 0.85)), 'ciefr': ((3.5, 4.5), (0.80, 0.95))}
# Filters. acad_gap40: CFPS academic senior high among 16-18s who have left junior high, top 40% minus bottom 40%
# income: 2020 0.068 (SE 0.057), 2022 0.079 (SE 0.059); pooled 0.074, SE 0.041; band = pooled +/- 2 SE.
# Filter on local-hukou pupils: national CFPS children mostly study where their hukou is; Guangzhou's migrant barrier
# (non-hukou pupils largely excluded from local academic places) is reported separately (acad_gap40, all pupils).
FILTERS = {'R2zk': (0.08, 0.17), 'acad_gap40_hukou': (-0.008, 0.156)}
LD_MAX = 0.9
MECHS = {'home': {'HOME': 0.0}, 'zone': {'TEACH_ZONE': 0.0}, 'tutoring': {'PRE_EFF': 0.0, 'POST_EFF': 0.0},
         'boarding': {'BOARD_SHARE': 0.0}, 'routes': {'ART_BONUS': 0.0, 'HK_BONUS': 0.0},
         'kindergarten': {'KG_EFF': 0.0, 'KG_ACC_GAP': 0.0}}
NAMES = list(MECHS)
FACT = [math.factorial(k) for k in range(7)]
EFFECTS = (0.05, 0.10, 0.15, 0.30, 0.6, 1.0, 1.5)


def targets(i):
    rng = np.random.default_rng(np.random.SeedSequence([F.v4.SEED, int(i), 43]))
    T = {k: float(rng.uniform(*r)) for k, r in TARGET_RANGES.items()}
    src = 'cfps' if rng.random() < 0.5 else 'ciefr'
    (rlo, rhi), (qlo, qhi) = SOURCES[src]
    T['ratio'] = float(rng.uniform(rlo, rhi)); T['rel'] = float(rng.uniform(qlo, qhi))
    return T, src


def gap(d):
    m = F.metrics(d, 'm')
    return 100.0 * (m['m_rich40'] - m['m_poor40'])


def stats(d, rel, seed):
    m = F.metrics(d, 'm')
    r = {k: m['m_' + k] for k in ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')}
    r['gap'] = 100.0 * (r['rich40'] - r['poor40'])
    si = gz_v13.survey_income(d['logw'], seed, rel)
    lo, hi = np.quantile(si, [0.4, 0.6])
    b, t = si <= lo, si >= hi
    q = np.minimum((np.argsort(np.argsort(si)) * 4) // len(si), 3)
    sk = d['skill15']; z = (sk - sk.mean()) / sk.std()
    pre = d['pre']; acad = d['acad']; srk = d['srk13']
    r['skill_gap40'] = float(z[t].mean() - z[b].mean())
    r['acad_gap40'] = float(acad[t].mean() - acad[b].mean())
    h = d['hukou']; sh = si[h]; lo_h, hi_h = np.quantile(sh, [0.4, 0.6])
    r['acad_gap40_hukou'] = float(acad[h][sh >= hi_h].mean() - acad[h][sh <= lo_h].mean())
    r['acad_share_hukou'] = float(acad[h].mean()); r['acad_share_nonhukou'] = float(acad[~h].mean())
    r['acad_share'] = float(acad.mean())
    r['pre_ratio_survey'] = float(pre[q == 3].mean() / max(pre[q == 0].mean(), 1e-12))
    r['pre_gap40_survey'] = float(pre[t].mean() - pre[b].mean())
    r['pre_ratio_wealth'] = float(pre[d['wr'] >= .75].mean() / max(pre[d['wr'] < .25].mean(), 1e-12))
    if srk is not None:
        r['pre_rank_ratio'] = float(pre[srk >= .45].mean() / max(pre[srk < .075].mean(), 1e-12))
    r['corr_pre_tal'] = float(np.corrcoef(pre, d['tal'])[0, 1])
    sd = d['sd_zk0']
    X = np.column_stack([np.ones(len(pre)), pre.astype(float), d['logw']])
    r['pc_beta_wealth_ctrl'] = float(np.linalg.lstsq(X, d['zk'] / sd, rcond=None)[0][1])
    return r


def post_calibrate(seed, kw, target, tol=0.005):
    """Scale TERM_SHARE and HOL_SHARE by k so post_share hits target: bracket in log k, then Illinois."""
    t0, h0 = kw['TERM_SHARE'], kw['HOL_SHARE']
    ev = [0]

    def f(k):
        ev[0] += 1
        d = gz_v13.run(n=N, seed=seed, **{**kw, 'TERM_SHARE': t0 * k, 'HOL_SHARE': h0 * k})
        return F.metrics(d, 'm')['m_post_share'] - target
    step = lambda k, fk: float(np.clip(k * target / max(fk + target, 1e-3), k / 8, k * 8))
    a, fa = 1.0, f(1.0)
    if abs(fa) < tol:
        return a, fa, ev[0]
    b = step(a, fa); fb = f(b)
    while fa * fb > 0 and abs(fb) >= tol and ev[0] < 8:
        a, fa = b, fb
        b = step(b, fb) if abs(fb) > 0.02 else float(np.clip(b * (1.3 if fb < 0 else 1 / 1.3), 1e-3, 1e3))
        fb = f(b)
    if abs(fb) < tol or fa * fb > 0:
        return b, fb, ev[0]
    while ev[0] < 16:
        c = float(np.exp((np.log(a) * fb - np.log(b) * fa) / (fb - fa)))
        fc = f(c)
        if abs(fc) < tol:
            return c, fc, ev[0]
        if fc * fb < 0:
            a, fa = b, fb
        else:
            fa = fa / 2
        b, fb = c, fc
    return b, fb, ev[0]


def one(i):
    t_start = time.time()
    seed, kw = F.main_setting(i)
    T, src = targets(i)
    row = {'draw': int(i), 'seed': seed, 'ratio_source': src, **{'t_' + k: v for k, v in T.items()}, 'local_demand': F.local_demand(kw),
           'PRE_EFF': kw['PRE_EFF'], 'HOME': kw.get('HOME'), 'status': 'ok'}
    if row['local_demand'] >= LD_MAX:
        row['status'] = 'local_demand'
        return row
    try:
        d = gz_v13.run(n=N, seed=seed, **kw, CAL13=T)
    except ValueError:
        row['status'] = 'ban unreachable'
        return row
    cal = d['cal13']
    row.update({'cal_status': cal['status'], 'cal_iters': cal['iters'], **{'s_' + k: v for k, v in cal['fixed'].items()},
                **{'calerr_' + k: v for k, v in cal['err'].items()}})
    if cal['status'] != 'ok':
        row['status'] = 'calibration missed'
        return row
    base = {**kw, **cal['fixed'], 'HOME_SEL': kw.get('HOME', gz_v13.P['HOME']), 'SRK13': d['srk13']}
    k, err, ev = post_calibrate(seed, base, T['post_hs'])
    row.update({'post_k': k, 'post_err': err, 'post_evals': ev})
    if abs(err) >= 0.005:
        row['status'] = 'post calibration missed'
        return row
    base.update(TERM_SHARE=kw['TERM_SHARE'] * k, HOL_SHARE=kw['HOL_SHARE'] * k)
    db = gz_v13.run(n=N, seed=seed, **base)
    row.update(stats(db, T['rel'], seed))
    passes = {f: lo <= row[f] <= hi for f, (lo, hi) in FILTERS.items()}
    row.update({'pass_' + f: int(v) for f, v in passes.items()})
    row['kept'] = int(all(passes.values()))
    if passes['R2zk']:                              # decomposition for every world passing R2zk, so bands can be varied later
        vals = {}
        for mask in range(64):
            mod = {}
            for bit, name in enumerate(NAMES):
                if mask & (1 << bit):
                    mod.update(MECHS[name])
            dd = db if mask == 0 else gz_v13.run(n=N, seed=seed, **{**base, **mod})
            vals[mask] = gap(dd)
            if mask == 1 << NAMES.index('tutoring'):
                tk = db['pre']
                row['pc_true'] = float((db['zk'][tk] - dd['zk'][tk]).mean() / db['sd_zk0']) if tk.any() else np.nan
        for bit, name in enumerate(NAMES):
            tot = 0.0
            for mask in range(64):
                if mask & (1 << bit):
                    continue
                size = bin(mask).count('1')
                tot += FACT[size] * FACT[5 - size] / FACT[6] * (vals[mask] - vals[mask | (1 << bit)])
            row['shapley_' + name] = tot
        row['gap_all_off'] = vals[63]
        row['shapley_total'] = vals[0] - vals[63]
        row['shapley_sum'] = sum(row['shapley_' + nm] for nm in NAMES)
        dn = gz_v13.run(n=N, seed=seed, **{**base, 'BAN_TARGET': None, 'BAN_RED': 0.0})
        row['gap_noban'] = gap(dn); row['pre_share_noban'] = F.metrics(dn, 'm')['m_pre_share']
        row['gap_nopre'] = gap(gz_v13.run(n=N, seed=seed, **{**base, 'PRE_EFF': 0.0}))
        for e in EFFECTS:
            row[f'gap_eff{e}'] = gap(gz_v13.run(n=N, seed=seed, **{**base, 'PRE_EFF': e}))
    row['secs'] = time.time() - t_start
    return row


if __name__ == '__main__':
    workers = int(sys.argv[1]); lim = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    which = sys.argv[3] if len(sys.argv) > 3 else 'all'
    ids = sorted(F.kept_ids()) if which == 'kept' else list(range(20480))
    if lim:
        ids = list(np.random.default_rng(7).permutation(ids)[:lim])
    else:
        ids = list(np.random.default_rng(7).permutation(ids))       # load balance; order does not affect results
    part = sys.argv[4] if len(sys.argv) > 4 else ''          # 'a:b' = positions a..b of the permutation (split across servers)
    if part:
        a, b = (int(x) for x in part.split(':')); ids = ids[a:b]
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    fn = out / (f'v13_{which}_part{a}_{b}.csv' if part else f'v13_{which}.csv' if not lim else f'v13_{which}_sub{lim}.csv')
    rows = []; t0 = time.time()
    with ProcessPoolExecutor(workers) as pool:
        for n_done, r in enumerate(pool.map(one, ids, chunksize=1), 1):
            rows.append(r)
            if n_done % 250 == 0 or n_done == len(ids):
                pd.DataFrame(rows).to_csv(fn, index=False)
                el = time.time() - t0
                print(f'{n_done}/{len(ids)} {el:.0f}s eta {el / n_done * (len(ids) - n_done) / 60:.1f} min '
                      f'kept {sum(x.get("kept", 0) for x in rows)}', flush=True)
    pd.DataFrame(rows).to_csv(fn, index=False)
    print('DONE', fn.name, round(time.time() - t0), flush=True)
