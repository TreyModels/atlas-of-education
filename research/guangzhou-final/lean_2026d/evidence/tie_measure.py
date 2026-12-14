"""Step 2: admission counts vs nominal places, and ties at the cutoff, over the 342 kept settings.
Run: OPENBLAS_NUM_THREADS=1 python3 tie_measure.py   (writes tie_measure.csv next to this file)
Uses only simulator output (no CFPS data)."""
import csv, sys
from pathlib import Path
from multiprocessing import Pool
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import final_common as fc

def one(i):
    seed, kw = fc.main_setting(i)
    r = fc.gz_v5.run(n=fc.N_PUPILS, seed=seed, **kw)
    p = r["p"]
    n = p['n']; zk = r['zk']; S = p['SCHOOLS']
    if S is None:
        nom_pub = int(p['ACAD'] * n); nom_priv = np.nan
    else:
        scale = p['ACAD_PLAN'] / S['plan'].sum() * n / p['COHORT']
        nom_pub = int(round(S['plan'][~S['private']].sum() * scale))
        nom_priv = int(round(S['plan'][S['private']].sum() * scale * p['PRIV_FILL']))
    pub, priv, elite, uni = r['public'], r['private'], r['elite'], r['uni']
    nom_el = int(p['ELITE'] * n); nom_uni = int(.10 * n)
    acad = r['acad']; gk = np.where(acad, r['gk_eff'], -np.inf)
    thr = np.sort(gk)[::-1][nom_uni - 1]
    line = zk[pub].min()
    return dict(setting=i, n=n, schools_real=int(S is not None),
        nom_public=nom_pub, got_public=int(pub.sum()),
        nom_private_max=nom_priv, got_private=int(priv.sum()),
        nom_elite=nom_el, got_elite=int(elite.sum()),
        nom_uni=nom_uni, got_uni=int(uni.sum()),
        uni_excess=int(uni.sum()) - nom_uni,
        uni_ties_at_cutoff=int((gk == thr).sum()),
        public_line_ties=int((zk == line).sum()),
        shut_count=int(((~r['hukou']) & (~pub) & (zk >= line)).sum()),
        zk_duplicate_values=int(n - np.unique(zk).size),
        gk_duplicate_values_among_acad=int(acad.sum() - np.unique(gk[acad]).size),
        n_acad=int(acad.sum()), uni_outside_acad=int((uni & ~acad).sum()))

if __name__ == '__main__':
    ids = fc.kept_ids()
    with Pool(6) as pool: rows = pool.map(one, ids)
    with (HERE / 'tie_measure.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    def s(k): return sum(r[k] for r in rows)
    print('settings', len(rows))
    for a, b in [('nom_public','got_public'),('nom_elite','got_elite'),('nom_uni','got_uni')]:
        d = [r[b]-r[a] for r in rows]; print(a, b, 'min/max diff', min(d), max(d), 'settings with diff!=0:', sum(x!=0 for x in d))
    for k in ['uni_ties_at_cutoff','public_line_ties','zk_duplicate_values','gk_duplicate_values_among_acad','uni_outside_acad']:
        print(k, 'min', min(r[k] for r in rows), 'max', max(r[k] for r in rows), 'sum', s(k))
    print('private got vs nominal max (real-schools settings only):', [(r['got_private'], r['nom_private_max']) for r in rows if r['schools_real']][:3])
    print('schools_real settings', s('schools_real'))
