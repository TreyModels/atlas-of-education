"""Inequality indices for the accepted 'fit' arm settings of fit_reality_v2 (new file; reads, never edits, the model).

Conventions: r = fractional rank (rank+0.5)/n of logw within the group; C = 2*cov(y,r)/mean(y) (population cov);
Wagstaff-normalised = C/(1-mean y). Merit benchmark: same number of positions (cohort-wide count) awarded to the top-k by tal.
Local-only indices use the cohort-wide outcome/assignment, restricted to hukou pupils.
C_ability: concentration index of the actual outcome by ability rank (tal rank within group).
Gk rank: gk_eff percentile among all academic pupils in the cohort ((rank+.5)/n_acad); non-academic pupils get 0.
School Gini: over junior schools (jr), of uni (or elite) count / pupils, locals only.
"""
import csv, json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gz_v5, sweep, fit_reality_v2 as F
from sweep_calibrated import metrics

ROOT = Path(__file__).resolve().parent
OUT = ('acad', 'elite', 'uni')


def frac_rank(x):
    return (np.argsort(np.argsort(x, kind='stable'), kind='stable') + .5) / len(x)


def conc(y, r):
    y = y.astype(float); m = y.mean()
    if m == 0: return np.nan, np.nan
    c = 2 * np.mean((y - m) * (r - r.mean())) / m
    return c, c / (1 - m) if m < 1 else np.nan


def gini(x):
    x = np.sort(x); n = len(x); s = x.sum()
    return np.nan if s == 0 else 2 * np.sum(np.arange(1, n + 1) * x) / (n * s) - (n + 1) / n


def slope(y, x):
    x = x - x.mean(); return float(np.sum(x * (y - y.mean())) / np.sum(x * x))


def indices(d):
    loc = d['hukou']; w = d['logw']; tal = d['tal']; res = {}
    rw_all, rw_loc = frac_rank(w), frac_rank(w[loc])
    ra_all, ra_loc = frac_rank(tal), frac_rank(tal[loc])
    for o in OUT:
        y = d[o].astype(bool); k = int(y.sum())
        merit = np.zeros(len(y), bool); merit[np.argsort(-tal, kind='stable')[:k]] = True
        for tag, sel, rw, ra in (('loc', loc, rw_loc, ra_loc), ('all', slice(None), rw_all, ra_all)):
            c, cn = conc(y[sel], rw); cm, cmn = conc(merit[sel], rw); ca, can = conc(y[sel], ra)
            res.update({f'{o}_mean_{tag}': float(y[sel].mean()), f'{o}_C_{tag}': c, f'{o}_Cn_{tag}': cn,
                        f'{o}_Cmerit_{tag}': cm, f'{o}_Cmeritn_{tag}': cmn,
                        f'{o}_excess_{tag}': c - cm, f'{o}_excessn_{tag}': cn - cmn,
                        f'{o}_Cability_{tag}': ca, f'{o}_Cabilityn_{tag}': can})
    # talent capture (cohort-wide top 10% by tal, locals), as sweep.floor_rates
    f = sweep.floor_rates(d)
    res['capture_poor40'], res['capture_rich40'] = f['floor10_poor40'], f['floor10_rich40']
    able = loc & (tal >= np.quantile(tal, .9))
    res['capture_all_local'] = float(d['uni'][able].mean())
    # rank-rank slopes (locals)
    res['slope_zk_wealth'] = slope(frac_rank(d['zk'][loc]), rw_loc)
    acad = d['acad'].astype(bool); gr = np.zeros(len(acad)); gr[acad] = frac_rank(d['gk_eff'][acad])
    res['slope_gk_wealth'] = slope(gr[loc], rw_loc)
    # school Gini (locals)
    J = int(d['jr'].max()) + 1; jl = d['jr'][loc]; cnt = np.bincount(jl, minlength=J); ok = cnt > 0
    res['n_schools'] = int(ok.sum())
    for o in ('uni', 'elite'):
        s = np.bincount(jl, weights=d[o][loc].astype(float), minlength=J)
        res[f'gini_{o}'] = float(gini((s[ok] / cnt[ok])))
    return res


def simulate(i):
    p, q, r, seed, kw = F.setting(i)
    d = gz_v5.run(n=sweep.N, seed=seed, **kw)
    m = metrics(d, 'fit')
    return dict(draw=i, seed=seed, fit_poor40=m['fit_poor40'], fit_rich40=m['fit_rich40'], fit_S=m['fit_S'], **indices(d))


if __name__ == '__main__':
    rows = list(csv.DictReader((ROOT / 'draws_fit2.csv').open()))
    acc = [int(r['draw']) for r in rows if r['accepted'] == '1']
    ref = {int(r['draw']): r for r in rows}
    chk = []
    for i in acc[:3]:
        o = simulate(i)
        chk.append({k: abs(o[k] - float(ref[i]['fit_' + k.split('_')[1]])) for k in ('fit_poor40', 'fit_rich40', 'fit_S')})
    print('repro check max abs diff:', chk); assert all(max(c.values()) < 1e-9 for c in chk)
    with ProcessPoolExecutor(4) as pool:
        res = list(pool.map(simulate, acc, chunksize=4))
    with (ROOT / 'inequality_indices.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
    mism = max(max(abs(r['capture_poor40'] - r['fit_poor40']), abs(r['capture_rich40'] - r['fit_rich40'])) for r in res)
    def st(k):
        a = np.array([r[k] for r in res], float)
        return [float(np.nanmedian(a)), float(np.nanpercentile(a, 5)), float(np.nanpercentile(a, 95))]
    keys = [k for k in res[0] if k not in ('draw', 'seed')]
    s = {'n_settings': len(res), 'format': '[median, p05, p95]', 'repro_max_abs_diff_first3': max(max(c.values()) for c in chk),
         'capture_vs_fit_poor_rich_max_abs_diff': mism,
         'conventions': 'locals unless suffix _all; gk rank among academic pupils, non-academic = 0',
         'quantities': {k: st(k) for k in keys},
         'gate_sequence_local': {m: {o: st(f'{o}_{m}_loc') for o in OUT} for m in ('C', 'Cn', 'excess', 'excessn', 'Cmerit')},
         'gate_sequence_all': {m: {o: st(f'{o}_{m}_all') for o in OUT} for m in ('C', 'excess')},
         'share_excess_uni_gt0_local': float(np.mean([r['uni_excess_loc'] > 0 for r in res])),
         'share_excess_uni_gt0_all': float(np.mean([r['uni_excess_all'] > 0 for r in res]))}
    json.dump(s, (ROOT / 'summary_inequality.json').open('w'), indent=1)
    print(json.dumps({k: s[k] for k in s if k not in ('quantities',)}, indent=1))
    for k in ('slope_zk_wealth', 'slope_gk_wealth', 'gini_uni', 'gini_elite', 'capture_poor40', 'capture_rich40') + tuple(f'{o}_Cability_loc' for o in OUT) + tuple(f'{o}_Cabilityn_loc' for o in OUT):
        print(k, [round(v, 3) for v in s['quantities'][k]])
