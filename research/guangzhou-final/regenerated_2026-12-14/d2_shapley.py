"""Regenerate 2026b Table D2 (six-mechanism Shapley under alternative calibration screens), 14 Dec 2026, MacBook.

Ensembles, from rev26_results_0_20480.csv (screens as in filter_probe.py of 7 Dec 2026 and 2026b Section D2):
  noses : local_demand < .9, pre_share .15-.30, post_share .20-.40, pre_ratio 2.5-6 (wealth-R2 window removed) -> 753
  absgap: as frozen, but pre_q4 - pre_q1 in .207-.345 replaces pre_ratio 2.5-6                               -> 324
Per setting the archived final_shapley.one (all 64 coalitions, same cohort seed) is run unchanged. Settings already
in final_shapley.csv (the frozen 342) are recomputed too and must match it exactly (second gate).
Gate: the base coalition must reproduce the saved rev26 T, S, S*, poor40, rich40 to 1e-12 in every setting.
Share = mean Shapley value / mean total gap, as in Table D2's frozen column.
Usage: OPENBLAS_NUM_THREADS=1 python3 d2_shapley.py WORKERS
"""
import csv, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
GF = HERE.parent
sys.path.insert(0, str(GF))
import final_shapley as fs  # noqa: E402

SRC = GF.parent / 'guangzhou-revision-2.6' / 'rev26_results_0_20480.csv'
NAMES = ['home', 'zone', 'routes', 'tutoring', 'kindergarten', 'boarding']


def rows_all():
    return {int(r['draw']): r for r in csv.DictReader(SRC.open()) if not r.get('error')}


def ensembles(R):
    f = lambda r, k: float(r['rev26_' + k])
    core = lambda r: float(r['local_demand']) < .9 and .15 <= f(r, 'pre_share') <= .30 and .20 <= f(r, 'post_share') <= .40
    ses = lambda r: .08 <= f(r, 'R2zk') <= .17
    ratio = lambda r: 2.5 <= f(r, 'pre_ratio') <= 6
    absgap = lambda r: .207 <= f(r, 'pre_q4') - f(r, 'pre_q1') <= .345
    return {'frozen': sorted(i for i, r in R.items() if core(r) and ses(r) and ratio(r)),
            'noses': sorted(i for i, r in R.items() if core(r) and ratio(r)),
            'absgap': sorted(i for i, r in R.items() if core(r) and ses(r) and absgap(r))}


def one(i):
    if not hasattr(fs, 'REF'):
        fs.REF = rows_all()
    r = fs.one(i)
    keep = ['draw', 'gate_ok', 'total_gap', 'total_T', 'sum_phi_gap'] + [f'shapley_{m}_gap' for m in NAMES]
    out = {k: r[k] for k in keep}
    out['base_T'] = r['c0_T']; out['base_gap'] = r['c0_gap']
    return out


if __name__ == '__main__':
    R = rows_all()
    E = ensembles(R)
    print({k: len(v) for k, v in E.items()})
    assert [len(E[k]) for k in ('frozen', 'noses', 'absgap')] == [342, 753, 324]
    ids = sorted(set(E['noses']) | set(E['absgap']))
    t = time.time()
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        res = {r['draw']: r for r in pool.map(one, ids, chunksize=2)}
    print('ran', len(res), 'settings in', round(time.time() - t), 's')
    bad = [i for i, r in res.items() if not r['gate_ok']]
    old = {int(r['draw']): r for r in csv.DictReader((GF / 'final_shapley.csv').open())}
    mism = [i for i in res if i in old and any(abs(res[i][f'shapley_{m}_gap'] - float(old[i][f'shapley_{m}_gap'])) > 1e-9 for m in NAMES)]
    gate = (f'gate: base coalition reproduces rev26 metrics in {len(res) - len(bad)}/{len(res)}; '
            f'frozen settings matching final_shapley.csv: {sum(1 for i in res if i in old) - len(mism)}/{sum(1 for i in res if i in old)} '
            + ('PASS' if not bad and not mism else f'FAIL {bad[:5]} {mism[:5]}'))
    print(gate)
    (HERE / 'd2_gate.txt').write_text(gate + '\n')
    if bad or mism:
        sys.exit(1)
    with (HERE / 'd2_shapley_per_setting.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['ensemble'] + list(next(iter(res.values()))))
        w.writeheader()
        for k in ('noses', 'absgap'):
            for i in E[k]:
                w.writerow({'ensemble': k, **res[i]})
    import statistics as st
    summ = {}
    for k in ('noses', 'absgap'):
        rs = [res[i] for i in E[k]]
        mt = st.mean(r['total_gap'] for r in rs)
        summ[k] = {'n': len(rs), 'median_T': st.median(r['base_T'] for r in rs), 'median_gap': st.median(r['base_gap'] for r in rs),
                   'shares_pct': {m: 100 * st.mean(r[f'shapley_{m}_gap'] for r in rs) / mt for m in NAMES}}
    (HERE / 'd2_summary.json').write_text(json.dumps(summ, indent=1) + '\n')
    print(json.dumps(summ, indent=1))
