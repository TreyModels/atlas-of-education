"""Guangzhou final: Shapley decomposition over six mechanisms (all 2^6 on/off combinations).

Each mechanism is a switch-off dict copied from final_common.arms / final_stages (home, zone, tutoring,
boarding, routes, kindergarten). For every kept setting all 64 coalitions of switched-off mechanisms are run
on the same cohort seed with the main-model kwargs. The Shapley value of mechanism m is its average marginal
contribution to closing the outcome over all orderings:

    phi_m = sum_{C subset of the other mechanisms} |C|! (5-|C|)! / 6! * (value(C) - value(C u {m}))

where value(C) is the outcome with the mechanisms in C switched off. Outcomes: gap = 100 * (rich40 - poor40)
(percentage points), T, S, Ssun (S*). Check per setting: the six Shapley values sum to value(empty) - value(all).

Usage: python3 final_shapley.py WORKERS. Writes final_shapley.csv and final_shapley_summary.json.
"""
import csv
import json
import math
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from final_common import HERE, gz_v5, metrics, N_PUPILS, kept_rows, main_setting

MECHS = {
    'home': {'HOME': 0.0},
    'zone': {'TEACH_ZONE': 0.0},
    'tutoring': {'PRE_EFF': 0.0, 'POST_EFF': 0.0},
    'boarding': {'BOARD_SHARE': 0.0},
    'routes': {'ART_BONUS': 0.0, 'HK_BONUS': 0.0},
    'kindergarten': {'KG_EFF': 0.0, 'KG_ACC_GAP': 0.0},
}
NAMES = list(MECHS)
OUTS = ('gap', 'T', 'S', 'Sstar')
GATE_KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40')
FACT = [math.factorial(k) for k in range(7)]


def outcome(d, tag):
    m = metrics(d, tag)
    return {'gap': 100.0 * (m[tag + '_rich40'] - m[tag + '_poor40']),
            'T': m[tag + '_T'], 'S': m[tag + '_S'], 'Sstar': m[tag + '_Sstar']}


def one(i):
    seed, kw = main_setting(i)
    ref = REF[int(i)]
    vals = {}
    row = {'draw': i}
    for mask in range(64):
        mod = {}
        for b, name in enumerate(NAMES):
            if mask & (1 << b):
                mod.update(MECHS[name])
        d = gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **mod})
        if mask == 0:
            mb = metrics(d, 'base')
            row['gate_ok'] = int(all(abs(mb['base_' + k] - float(ref['rev26_' + k])) <= 1e-12 for k in GATE_KEYS))
        vals[mask] = outcome(d, f'c{mask}')
    for o in OUTS:
        v = {mask: vals[mask][o] for mask in range(64)}
        phis = {}
        for b, name in enumerate(NAMES):
            tot = 0.0
            for mask in range(64):
                if mask & (1 << b):
                    continue
                size = bin(mask).count('1')
                tot += FACT[size] * FACT[5 - size] / FACT[6] * (v[mask] - v[mask | (1 << b)])
            phis[name] = tot
            row[f'shapley_{name}_{o}'] = tot
            row[f'ota_{name}_{o}'] = v[0] - v[1 << b]
        row[f'sum_phi_{o}'] = float(sum(phis.values()))
        row[f'total_{o}'] = float(v[0] - v[63])
    for mask in range(64):
        for o in OUTS:
            row[f'c{mask}_{o}'] = vals[mask][o]
    return row


def q(v):
    v = sorted(v)
    n = len(v)
    return {'n': n, 'median': st.median(v), 'p10': v[int(.10 * (n - 1))], 'p90': v[int(.90 * (n - 1))]}


if __name__ == '__main__':
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    REF = {int(r['draw']): r for r in kept_rows()}
    ids = sorted(REF)
    t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, ids, chunksize=2))
    good = sum(r['gate_ok'] for r in rows)
    gate = f'shapley gate: base arm reproduces saved 2.6 metrics: {good}/{len(rows)} ' + ('PASS' if good == len(rows) else 'FAIL')
    (HERE / 'final_shapley_gate.txt').write_text(gate + '\n')
    print(gate)
    max_err = max(abs(r[f'sum_phi_{o}'] - r[f'total_{o}']) for r in rows for o in OUTS)
    print('max |sum(phi) - (all-on - all-off)| =', max_err)
    with (HERE / 'final_shapley.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('finished', len(rows), 'settings in', round(time.time() - t), 's')
    out = {'n': len(rows), 'gate_pass': good == len(rows), 'max_sum_phi_error': float(max_err),
           'mechanisms': NAMES, 'outcomes': OUTS, 'by_outcome': {}}
    for o in OUTS:
        total = [r[f'total_{o}'] for r in rows]
        block = {'median_total': float(st.median(total))}
        for name in NAMES:
            phi = [r[f'shapley_{name}_{o}'] for r in rows]
            ota = [r[f'ota_{name}_{o}'] for r in rows]
            share = [p / t if abs(t) > 1e-12 else float('nan') for p, t in zip(phi, total)]
            rank_diff = []
            for r in rows:
                sh = sorted(NAMES, key=lambda m: -r[f'shapley_{m}_{o}'])
                ot = sorted(NAMES, key=lambda m: -r[f'ota_{m}_{o}'])
                rank_diff.append(sh.index(name) != ot.index(name))
            block[name] = {'shapley': q(phi), 'one_at_a_time': q(ota),
                           'median_share_of_total': float(st.median(share)),
                           'share_rank_differs_from_one_at_a_time': float(sum(rank_diff) / len(rows))}
        block['median_interaction_remainder'] = float(st.median(
            [sum(r[f'ota_{m}_{o}'] for m in NAMES) - r[f'total_{o}'] for r in rows]))
        out['by_outcome'][o] = block
    (HERE / 'final_shapley_summary.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1)[:4000])
