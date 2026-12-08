"""Naive regression check on the final model's 342 settings (port of naive_vs_true.py, base arm only).
(i) OLS of gaokao score on any post-gate tutoring, controls log wealth and zhongkao score (academic pupils);
(iii) OLS of zhongkao score on pre-gate tutoring, control log wealth (all pupils). Scores in tutoring-free SD units.
True effect = mean over tutored pupils of the effect the model added. Usage: naive_342.py FINAL_DIR WORKERS OUT.json OUT.csv"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
FINAL = sys.argv[1]; sys.path.insert(0, FINAL)
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting  # noqa: E402
REF = {int(r['draw']): r for r in kept_rows()}

def ols(y, cols):
    X = np.column_stack([np.ones(len(y))] + cols); return float(np.linalg.lstsq(X, y, rcond=None)[0][1])

def one(i):
    seed, kw = main_setting(i)
    d = gz_v5.run(n=N_PUPILS, seed=seed, **kw); m = metrics(d, 'b')
    assert all(abs(m['b_' + k] - float(REF[i]['rev26_' + k])) <= 1e-12 for k in ('S', 'poor40', 'rich40')), 'gate'
    p = d['p']; n = len(d['tal']); tr = (np.argsort(np.argsort(d['tal'])) + .5) / n
    mult = (1 + p['EFF_SLOPE'] * (2 * d['wr'] - 1)) * (1 + p['TUT_TAL_SLOPE'] * (2 * tr - 1))
    if p['TUT_FLOOR'] is not None: mult = np.maximum(mult, p['TUT_FLOOR'])
    a = d['acad']; anyp = d['term'] | d['hol']; epis = d['term'].astype(float) + d['hol']; sg, sz = d['sd_gk0'], d['sd_zk0']
    tp = a & anyp
    true_post = float(np.mean(p['POST_EFF'] * epis[tp] * mult[tp])); true_pre = float(np.mean(p['PRE_EFF'] * mult[d['pre']]))
    est_i = ols(d['gk'][a] / sg, [anyp[a].astype(float), d['logw'][a], d['zk'][a] / sz])
    est_iii = ols(d['zk'] / sz, [d['pre'].astype(float), d['logw']])
    return dict(draw=i, true_post=true_post, est_i=est_i, true_pre=true_pre, est_iii=est_iii)

if __name__ == '__main__':
    ids = sorted(REF)
    with ProcessPoolExecutor(int(sys.argv[2])) as pool: D = pd.DataFrame(list(pool.map(one, ids, chunksize=2)))
    D.to_csv(sys.argv[4], index=False)
    q = lambda x: [round(float(v), 4) for v in np.nanquantile(x, [.5, .05, .95])]
    S = dict(n=len(D), post=dict(true=q(D.true_post), naive=q(D.est_i), share_true_positive=float((D.true_post > 0).mean()), share_naive_le0=float((D.est_i <= 0).mean())),
             pre=dict(true=q(D.true_pre), naive=q(D.est_iii), ratio_median=float(np.median(D.est_iii / D.true_pre)), share_naive_positive=float((D.est_iii > 0).mean())))
    json.dump(S, open(sys.argv[3], 'w'), indent=1); print(json.dumps(S, indent=1))
