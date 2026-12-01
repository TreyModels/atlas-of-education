"""Revision 2.3, analysis C: naive regression estimates of tutoring effects versus the model's true effect.

For every accepted setting of draws_fit4.csv (735; the task asked for a sample of 200, all are cheap) run gz_v5 as the
fit arm and estimate on the synthetic pupils the regressions that observational studies use:
  (i)   OLS of gaokao score gk (academic pupils) on any post-gate tutoring (term or holiday), controls: log wealth, zhongkao score
  (ii)  same without the zhongkao control
  (iii) OLS of zhongkao score on pre-gate tutoring, control: log wealth (all pupils)
All scores are divided by the tutoring-free SD of the same exam (sd_gk0, sd_zk0), the unit in which TUT_STD defines the
effects, so a coefficient of 0.05 is 0.05 SD. True effect = mean over tutored pupils of the effect the model added
(POST_EFF*episodes*eff_mult; PRE_EFF*eff_mult). Extra arms per setting: INSURE=0 (no fear-of-falling demand), flat
tails (post-gate take-up weight 1 instead of 2.0 in the bottom and top fifth and 0.5 in the middle, via a patched copy of
the gz_v5 source; gz_v5.py is not edited) and both together ('clean'). Output naive_vs_true.csv and naive_vs_true_summary.json.
"""
import json, types
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd


def sp(x, y):
    """Spearman rank correlation (no scipy)."""
    return float(np.corrcoef(pd.Series(x).rank(), pd.Series(y).rank())[0, 1])

import gz_v5, sweep
from fit_reality_v4 import setting

ROOT = Path(__file__).resolve().parent
OLD = "tail = np.where((sr < .2) | (sr > .8), 2.0, 0.5)"
src = (ROOT / 'gz_v5.py').read_text(); assert OLD in src
flat = types.ModuleType('gz_flat'); exec(compile(src.replace(OLD, "tail = np.ones(n)"), 'gz_flat', 'exec'), flat.__dict__)


def ols(y, cols):
    X = np.column_stack([np.ones(len(y))] + cols); b = np.linalg.lstsq(X, y, rcond=None)[0]; return float(b[1])


def estimate(d, kw):
    n = len(d['gk']); tr = (np.argsort(np.argsort(d['tal'])) + .5) / n
    mult = 1 + kw['TUT_TAL_SLOPE'] * (2 * tr - 1)                       # EFF_SLOPE = 0 in the fit
    a = d['acad']; any_post = (d['term'] | d['hol'])
    epis = d['term'].astype(float) + d['hol']
    sg, sz = d['sd_gk0'], d['sd_zk0']
    tp = a & any_post
    true_post = float(np.mean(kw['POST_EFF'] * epis[tp] * mult[tp])) if tp.any() else np.nan
    gy = d['gk'][a] / sg; w = d['logw'][a]; z = d['zk'][a] / sz; t = any_post[a].astype(float)
    pre = d['pre']; true_pre = float(np.mean(kw['PRE_EFF'] * mult[pre])) if pre.any() else np.nan
    sr = d['sr'][tp]
    return dict(true_post=true_post, est_i=ols(gy, [t, w, z]), est_ii=ols(gy, [t, w]),
                true_pre=true_pre, est_iii=ols(d['zk'] / sz, [pre.astype(float), d['logw']]),
                tutored_share=float(any_post[a].mean()), tail_share_of_tutored=float(((sr < .2) | (sr > .8)).mean()),
                bottom_tail_share_of_tutored=float((sr < .2).mean()))


def one(i):
    p, q, r, s, seed, kw = setting(i)
    out = dict(draw=i, INSURE=kw['INSURE'], POST_EFF=kw['POST_EFF'], PRE_EFF=kw['PRE_EFF'], TUT_TAL_SLOPE=kw['TUT_TAL_SLOPE'], RHO_DEMAND=kw['RHO_DEMAND'])
    out.update(estimate(gz_v5.run(n=sweep.N, seed=seed, **kw), kw))
    for tag, mod, k2 in (('ins0', gz_v5, {**kw, 'INSURE': 0.0}), ('flat', flat, kw), ('clean', flat, {**kw, 'INSURE': 0.0})):
        e = estimate(mod.run(n=sweep.N, seed=seed, **k2), k2)
        out.update({f'{tag}_{k}': e[k] for k in ('true_post', 'est_i', 'est_ii')})
    return out


if __name__ == '__main__':
    R = pd.read_csv(ROOT / 'draws_fit4.csv'); idx = [int(i) for i in R[R.accepted == 1].draw]
    with ProcessPoolExecutor(4) as pool:
        D = pd.DataFrame(list(pool.map(one, idx, chunksize=8)))
    D.to_csv(ROOT / 'naive_vs_true.csv', index=False)
    S = {'n': len(D)}
    q = lambda x: [round(float(v), 4) for v in np.nanquantile(x, [.5, .05, .95])]
    for tag, est, true in (('i_gk_on_post_with_zk', 'est_i', 'true_post'), ('ii_gk_on_post_no_zk', 'est_ii', 'true_post'),
                           ('iii_zk_on_pre', 'est_iii', 'true_pre')):
        b = D[est] - D[true]
        S[tag] = dict(true=q(D[true]), naive=q(D[est]), bias=q(b), share_true_positive=float((D[true] > 0).mean()),
                      share_naive_le0_given_true_pos=float(((D[est] <= 0) & (D[true] > 0)).sum() / (D[true] > 0).sum()),
                      share_naive_lt_true=float((D[est] < D[true]).mean()), median_ratio_naive_over_true=float((D[est] / D[true]).median()))
    for tag in ('ins0', 'flat', 'clean'):
        for est in ('est_i', 'est_ii'):
            b = D[f'{tag}_{est}'] - D[f'{tag}_true_post']
            S[f'{tag}_{est}'] = dict(naive=q(D[f'{tag}_{est}']), true=q(D[f'{tag}_true_post']), bias=q(b),
                                     share_naive_le0_given_true_pos=float(((D[f'{tag}_{est}'] <= 0) & (D[f'{tag}_true_post'] > 0)).sum() / (D[f'{tag}_true_post'] > 0).sum()))
    D['bias_i'] = D.est_i - D.true_post; D['bias_ii'] = D.est_ii - D.true_post
    for c in ('INSURE', 'POST_EFF', 'RHO_DEMAND', 'TUT_TAL_SLOPE', 'tail_share_of_tutored', 'bottom_tail_share_of_tutored'):
        S['spearman_bias_i_' + c] = sp(D[c], D.bias_i); S['spearman_bias_ii_' + c] = sp(D[c], D.bias_ii)
    lo, hi = D.INSURE <= D.INSURE.quantile(1 / 3), D.INSURE >= D.INSURE.quantile(2 / 3)
    for nm, m in (('INSURE_low_third', lo), ('INSURE_high_third', hi)):
        S[nm] = dict(n=int(m.sum()), bias_i=q(D.bias_i[m]), bias_ii=q(D.bias_ii[m]), naive_i=q(D.est_i[m]), naive_ii=q(D.est_ii[m]),
                     share_i_le0=float(((D.est_i <= 0) & (D.true_post > 0))[m].mean()), share_ii_le0=float(((D.est_ii <= 0) & (D.true_post > 0))[m].mean()),
                     bottom_tail_share_of_tutored=float(D.bottom_tail_share_of_tutored[m].median()))
    (ROOT / 'naive_vs_true_summary.json').write_text(json.dumps(S, indent=1)); print(json.dumps(S, indent=1))
