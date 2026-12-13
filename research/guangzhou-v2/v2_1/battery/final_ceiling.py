"""Revision 2.4 final, part A: tutoring-ceiling adversarial run (PRE_EFF and POST_EFF doubled to 0-0.30 SD).

New file only. For each kept setting: gate (the unchanged main model must reproduce the saved 2.6 metrics to
1e-12), then a high-ceiling base arm (both tutoring effects doubled) and three paired removals on the same
seed. Refit check: the high-ceiling base arm is passed through the 2.6 acceptance rule (the three fit targets
plus the quartile gradient target) and the local-demand screen; the result is `hi_accepted4`.

Usage: python3 final_ceiling.py WORKERS. Writes final_ceiling.csv, final_ceiling_gate.txt,
final_ceiling_summary.json.
"""
import csv
import json
import math
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor

from final_common import HERE, gz_v5, metrics, N_PUPILS, kept_rows, main_setting, local_demand
from rev26_common import accepted, quartile_ratios, GRAD_TARGET, v4

KEEP = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')
GATE_KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40')
ARMS = {
    'hi_base': {},
    'hi_nohome': {'HOME': 0.0},
    'hi_notut': {'PRE_EFF': 0.0, 'POST_EFF': 0.0},
    'hi_nopre': {'PRE_EFF': 0.0},
}


def same(a, b):
    a, b = float(a), float(b)
    return (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-12


def one(i):
    seed, kw = main_setting(i)
    p = v4.setting(i)[0]
    assert kw['PRE_EFF'] <= 0.15 and kw['POST_EFF'] <= 0.15, (i, kw['PRE_EFF'], kw['POST_EFF'])
    hi = {**kw, 'PRE_EFF': 2.0 * kw['PRE_EFF'], 'POST_EFF': 2.0 * kw['POST_EFF']}
    row = {'draw': i, 'PRE_EFF_hi': hi['PRE_EFF'], 'POST_EFF_hi': hi['POST_EFF']}
    ref = REF[int(i)]
    d0 = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    m0 = metrics(d0, 'base')
    row['gate_ok'] = int(all(same(m0['base_' + k], ref['rev26_' + k]) for k in GATE_KEYS))
    base_d = None
    for tag, mod in ARMS.items():
        d = gz_v5.run(n=N_PUPILS, seed=seed, **{**hi, **mod})
        m = metrics(d, tag)
        row.update({f'{tag}_{k}': m[f'{tag}_{k}'] for k in KEEP})
        if tag == 'hi_base':
            base_d = d
    pre_ratio = float(quartile_ratios(base_d)['pre_ratio'])
    row['hi_pre_ratio'] = pre_ratio
    ac = accepted({f'hi_base_{k}': row[f'hi_base_{k}'] for k in KEEP}, 'hi_base')
    row['hi_accepted4'] = int(bool(ac) and GRAD_TARGET[0] <= pre_ratio <= GRAD_TARGET[1]
                              and local_demand(p) < 0.9)
    return row


def q(v):
    v = sorted(v)
    n = len(v)
    return {'n': n, 'median': st.median(v), 'p10': v[int(.10 * (n - 1))], 'p90': v[int(.90 * (n - 1))]}


def summarise(rows, old, label):
    if not rows:
        return {'label': label, 'n': 0}
    bt = [r['hi_base_T'] for r in rows]
    nt = [r['hi_notut_T'] for r in rows]
    nh = [r['hi_nohome_T'] for r in rows]
    bs = [r['hi_base_S'] for r in rows]
    ns = [r['hi_notut_S'] for r in rows]
    nsh = [r['hi_nohome_S'] for r in rows]
    old_bt = [float(old[int(r['draw'])]['base_T']) for r in rows]
    old_nt = [float(old[int(r['draw'])]['notut_T']) for r in rows]
    old_nh = [float(old[int(r['draw'])]['nohome_T']) for r in rows]
    old_bs = [float(old[int(r['draw'])]['base_S']) for r in rows]
    old_ns = [float(old[int(r['draw'])]['notut_S']) for r in rows]
    old_nsh = [float(old[int(r['draw'])]['nohome_S']) for r in rows]
    tut_T = [b - t for b, t in zip(bt, nt)]
    home_T = [b - h for b, h in zip(bt, nh)]
    tut_S = [b - t for b, t in zip(bs, ns)]
    home_S = [b - h for b, h in zip(bs, nsh)]
    return {
        'label': label, 'n': len(rows),
        'tutoring_narrowing_T': q(tut_T), 'home_narrowing_T': q(home_T),
        'tutoring_narrowing_S': q(tut_S), 'home_narrowing_S': q(home_S),
        'share_tutoring_narrowing_gt_home_T': float(sum(a > b for a, b in zip(tut_T, home_T)) / len(rows)),
        'share_tutoring_narrowing_gt_home_S': float(sum(a > b for a, b in zip(tut_S, home_S)) / len(rows)),
        'median_pre_plus_post_share': float(st.median([r['hi_base_pre_share'] + r['hi_base_post_share'] for r in rows])),
        'original_ceiling': {
            'tutoring_narrowing_T': q([b - t for b, t in zip(old_bt, old_nt)]),
            'home_narrowing_T': q([b - h for b, h in zip(old_bt, old_nh)]),
            'tutoring_narrowing_S': q([b - t for b, t in zip(old_bs, old_ns)]),
            'home_narrowing_S': q([b - h for b, h in zip(old_bs, old_nsh)]),
            'share_tutoring_narrowing_gt_home_T': float(sum(b - t > b - h for b, t, h in zip(old_bt, old_nt, old_nh)) / len(rows))}}


if __name__ == '__main__':
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    REF = {int(r['draw']): r for r in kept_rows()}
    t = time.time()
    ids = sorted(REF)
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, ids, chunksize=4))
    good = sum(r['gate_ok'] for r in rows)
    gate = f'high-ceiling gate: base arm reproduces saved 2.6 metrics: {good}/{len(rows)} ' + ('PASS' if good == len(rows) else 'FAIL')
    (HERE / 'final_ceiling_gate.txt').write_text(gate + '\n')
    print(gate)
    with (HERE / 'final_ceiling.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('finished', len(rows), 'settings in', round(time.time() - t), 's')
    old = {int(r['draw']): r for r in csv.DictReader((HERE / 'final_arms.csv').open())}
    refit = [r for r in rows if r['hi_accepted4'] == 1]
    out = {'n': len(rows), 'gate_pass': good == len(rows), 'refit_count': len(refit),
           'all': summarise(rows, old, 'all 342'),
           'refit': summarise(refit, old, 'hi_accepted4 == 1')}
    (HERE / 'final_ceiling_summary.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1)[:6000])
