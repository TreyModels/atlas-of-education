"""Analytic-benchmark sign check and the split-decay (home fades at its own rate) contrast on the 342 settings.

Ports analytic_benchmark.py part 2 and the 'same decay' arm of fit_reality_v4.py to the final model.
Usage: python3 rerun_342_analytic.py FINAL_DIR WORKERS OUT.csv
"""
import sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd

FINAL = sys.argv[1]
sys.path.insert(0, FINAL)
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting  # noqa: E402
sys.path.insert(0, FINAL + '/../guangzhou-revision-1.6-home-input')
import sweep  # noqa: E402

STRIP_ROUTE = dict(PRE_EFF=0.0, POST_EFF=0.0, FT_SHARE=0.0, FT_EFF=0.0, ART_SHARE=0.0, HK_SHARE=0.0)
STRIP_PLAIN = dict(STRIP_ROUTE, SCHOOL_VA=0.0, TOP_TEACH=0.0, PEER=0.0, HS_TEACH_SD=0.0, QUOTA=1.0, NONHUKOU=0.0, NH_WEALTH=0.0, MINBAN_PEN=0.0)


def one(i):
    seed, kw = main_setting(i)
    run = lambda **mod: gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **mod})
    d = run()
    f = sweep.floor_rates(d)
    row = dict(draw=i, S=sweep.rates(d, d['uni'], 'zk'), poor40=f['floor10_poor40'], rich40=f['floor10_rich40'])
    e = run(DECAY_HOME=kw['DECAY']); fs = sweep.floor_rates(e)
    row.update(same_S=sweep.rates(e, e['uni'], 'zk'), same_poor40=fs['floor10_poor40'], same_rich40=fs['floor10_rich40'])
    for k, v in (('noroute', STRIP_ROUTE), ('plain', STRIP_PLAIN)):
        e = run(**v); row[f'S_{k}'] = sweep.rates(e, e['uni'], 'zk')
    loc = d['hukou']; lw = d['logw'][loc]; vw = lw.var()
    cov = lambda x: float(np.cov(x[loc], lw)[0, 1] / vw)
    head_other = d['head'] - kw['HOME'] * d['logw']
    h_home = kw['HOME']; h_oth = cov(head_other); h = h_home + h_oth
    s15 = d['skill15']; V = float(np.var(s15[loc] - cov(s15) * lw))
    sig = kw['NOISE']; lam = V / (V + sig ** 2)
    f_in = 0.846 * kw['BOARD_HOME'] + (1 - 0.846)
    dh = kw['DECAY_HOME']; dh_eff = dh * (1 - kw['HOME_HS'] * f_in)
    row.update(h=h, lam=lam, rho=cov(d['tal']), delta_eff=(h_home * dh_eff + h_oth * kw['DECAY']) / h,
               k=float(d['tal'].std() / s15.std()), GROW=kw['GROW'], DYN_COMP=kw['DYN_COMP'], DECAY=kw['DECAY'],
               ref_S=float(kept_ref[i]))
    return row


kept_ref = {int(r['draw']): r['rev26_S'] for r in kept_rows()}
if __name__ == '__main__':
    t = time.time(); ids = sorted(kept_ref)
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        rows = list(pool.map(one, ids, chunksize=2))
    M = pd.DataFrame(rows)
    assert np.abs(M.S - M.ref_S).max() < 1e-12, 'gate: base S must reproduce rev26'
    M.to_csv(sys.argv[3], index=False); print('done', len(M), round(time.time() - t))
