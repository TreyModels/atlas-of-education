"""Guangzhou final: selective cut-off sensitivity (5% / 10% / 15% / 20% of the cohort).

The model fixes selective places at the top 10% of the gaokao score among academic pupils
(`uni = gk_acad >= sorted_desc[int(.10*n) - 1]`). This script runs the base arm once per kept setting and then
recomputes `uni` with the same rule at 5/10/15/20%, recomputing metrics with that `uni` — the model file is not
edited. Gate: the 10% recompute must equal the model's own `uni` exactly for all 342 settings, and the base arm
must reproduce the saved 2.6 metrics to 1e-12.

Usage: python3 final_cutoff.py WORKERS. Writes final_cutoff.csv and final_cutoff_summary.json.
"""
import csv
import json
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from final_common import HERE, gz_v5, metrics, N_PUPILS, kept_rows, main_setting

CUTS = (5, 10, 15, 20)
OUTS = ('poor40', 'rich40', 'gap', 'T', 'S', 'Sstar')


def q(v):
    v = sorted(v)
    n = len(v)
    return {'n': n, 'median': st.median(v), 'p10': v[int(.10 * (n - 1))], 'p90': v[int(.90 * (n - 1))]}


def one(i):
    seed, kw = main_setting(i)
    ref = REF[int(i)]
    d = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    m = metrics(d, 'base')
    row = {'draw': i,
           'gate_ok': int(all(abs(m['base_' + k] - float(ref['rev26_' + k])) <= 1e-12
                              for k in ('S', 'Sstar', 'T', 'poor40', 'rich40')))}
    gk_acad = np.where(d['acad'], d['gk_eff'], -np.inf)
    order = np.sort(gk_acad)[::-1]
    n = gk_acad.size
    for pct in CUTS:
        threshold = order[int(pct / 100.0 * n) - 1]
        uni = gk_acad >= threshold
        if pct == 10:
            row['gate_uni10_equal'] = int(np.array_equal(uni, d['uni']))
        d2 = dict(d)
        d2['uni'] = uni
        mm = metrics(d2, f'cut{pct}')
        tag = f'cut{pct}'
        row[f'{tag}_poor40'] = mm[f'{tag}_poor40']
        row[f'{tag}_rich40'] = mm[f'{tag}_rich40']
        row[f'{tag}_gap'] = 100.0 * (mm[f'{tag}_rich40'] - mm[f'{tag}_poor40'])
        row[f'{tag}_T'] = mm[f'{tag}_T']
        row[f'{tag}_S'] = mm[f'{tag}_S']
        row[f'{tag}_Sstar'] = mm[f'{tag}_Sstar']
    return row


if __name__ == '__main__':
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    REF = {int(r['draw']): r for r in kept_rows()}
    ids = sorted(REF)
    t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, ids, chunksize=8))
    good = sum(r['gate_ok'] for r in rows)
    uni_ok = sum(r.get('gate_uni10_equal', 0) for r in rows)
    gate = (f'cut-off gate: base arm reproduces saved 2.6 metrics: {good}/{len(rows)}; '
            f'10% recompute equals model uni: {uni_ok}/{len(rows)}; '
            + ('PASS' if good == len(rows) and uni_ok == len(rows) else 'FAIL'))
    (HERE / 'final_cutoff_gate.txt').write_text(gate + '\n')
    print(gate)
    with (HERE / 'final_cutoff.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('finished', len(rows), 'settings in', round(time.time() - t), 's')
    out = {'n': len(rows), 'gate_pass': good == len(rows) and uni_ok == len(rows), 'cuts_percent': CUTS,
           'by_cut': {f'{pct}%': {o: q([r[f'cut{pct}_{o}'] for r in rows]) for o in OUTS} for pct in CUTS}}
    (HERE / 'final_cutoff_summary.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1)[:4000])
