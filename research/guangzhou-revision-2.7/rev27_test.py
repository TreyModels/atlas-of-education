"""Revision 2.7 stress test (no new sweep): does S* > 1 survive boarding and a compensating channel?
1) Gate: all Revision 2.7 switches at defaults reproduce Revision 2.6 exactly (first COUNT settings).
2) Paired arms on the 342 kept Revision 2.6 settings, same cohort seeds.
Usage: python3 rev27_test.py COUNT WORKERS. Writes rev27_gate.txt, rev27_results.csv, rev27_summary.json."""
import csv, json, sys, statistics as st
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'guangzhou-revision-2.6'))
from rev26_common import v4, gz_v5, metrics, N_PUPILS, arms26  # noqa: E402

ARMS = {'base': {},
        'board_fade': {'BOARD_FADE': True},
        'board_peer_0.5': {'BOARD_PEER': 0.5}, 'board_peer_1.0': {'BOARD_PEER': 1.0},
        'comp_0.05': {'COMP_EFF': 0.05}, 'comp_0.10': {'COMP_EFF': 0.10}, 'comp_0.20': {'COMP_EFF': 0.20},
        'comp_0.30': {'COMP_EFF': 0.30}, 'comp_0.50': {'COMP_EFF': 0.50},
        'boarding_both': {'BOARD_FADE': True, 'BOARD_PEER': 1.0},
        'boarding_both_comp_0.20': {'BOARD_FADE': True, 'BOARD_PEER': 1.0, 'COMP_EFF': 0.20}}
OFF = {'BOARD_FADE': False, 'BOARD_PEER': 0.0, 'COMP_EFF': 0.0}

def gate(i):
    *_, seed, kw = v4.setting(i); a = arms26(kw, i)['rev26']
    x = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a), 'b'); y = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a, **OFF), 'b')
    return all(abs(x[m] - y[m]) <= 1e-12 or (x[m] != x[m] and y[m] != y[m]) for m in x)

def one(i):
    *_, seed, kw = v4.setting(i); a = arms26(kw, i)['rev26']; row = {'draw': i}
    for tag, extra in ARMS.items():
        m = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a, **extra), tag)
        row.update({k: m[k] for k in m if k.split('_')[-1] in ('S', 'Sstar', 'T', 'poor40', 'rich40')})
    return row

if __name__ == '__main__':
    count, workers = int(sys.argv[1]), int(sys.argv[2])
    src = HERE.parent / 'guangzhou-revision-2.6' / 'rev26_results_0_20480.csv'
    kept = [int(r['draw']) for r in csv.DictReader(open(src)) if r['rev26_accepted4'] == '1' and float(r['local_demand']) < 0.9]
    with ProcessPoolExecutor(workers) as pool:
        g = list(pool.map(gate, range(count)))
        (HERE / 'rev27_gate.txt').write_text(f'defaults reproduce Revision 2.6: {sum(g)}/{count} ' + ('PASS' if all(g) else 'FAIL') + '\n')
        print(open(HERE / 'rev27_gate.txt').read(), flush=True)
        if not all(g): sys.exit(1)
        rows = list(pool.map(one, kept))
    with open(HERE / 'rev27_results.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    out = {'n_settings': len(rows)}
    for tag in ARMS:
        o = {}
        for m in ('S', 'Sstar', 'T', 'poor40', 'rich40'):
            v = sorted(r[f'{tag}_{m}'] for r in rows if r[f'{tag}_{m}'] == r[f'{tag}_{m}'])
            o[m] = {'median': st.median(v), 'p05': v[int(.05 * (len(v) - 1))], 'p95': v[int(.95 * (len(v) - 1))], 'min': v[0],
                    'share_gt1': sum(x > 1 for x in v) / len(v)}
        out[tag] = o
    json.dump(out, open(HERE / 'rev27_summary.json', 'w'), indent=1)
    for tag in ARMS:
        print(tag, {m: round(out[tag][m]['median'], 3) for m in ('Sstar', 'S', 'poor40', 'rich40')}, 'S*>1 share', round(out[tag]['Sstar']['share_gt1'], 2))
