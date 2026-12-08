"""Exploratory Revision 2.4 pilot, paired to 2.3, not new empirical calibration."""
import csv, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'guangzhou-revision-1.6-home-input'
sys.path.insert(0, str(SOURCE))
import fit_reality_v4 as v4
import gz_v5
from sweep_calibrated import metrics

def run(i):
    p, q, r, s, seed, kw = v4.setting(i)
    # The 0.90 feasibility threshold and extension priors are sensitivity choices.
    local_demand = p['ACAD'] * (1 - p['QUOTA']) / (1 - p['NONHUKOU'])
    if local_demand >= .90:
        return {'draw': i, 'seed': seed, 'local_demand': local_demand, 'status': 'excluded'}
    rng = np.random.default_rng(np.random.SeedSequence([v4.SEED, i, 24]))
    nw = rng.uniform(0, .2)
    post = rng.uniform(-.05, .1)
    results = {'draw': i, 'seed': seed, 'local_demand': local_demand,
               'N_WEIGHT': nw, 'POST_EFF_24': post, 'POST_EFF_23': p['POST_EFF'], 'status': 'ok'}
    for name, args in [('baseline', kw), ('v24', {**kw, 'N_WEIGHT': nw, 'POST_EFF': post})]:
        d = gz_v5.run(n=40000, seed=seed, **args)
        out = metrics(d, name)
        results.update(out)
        results[name + '_accepted'] = int(all(lo <= out[name + '_' + k] <= hi for k, (lo, hi) in v4.TARGETS.items()))
    return results

if __name__ == '__main__':
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    t = time.time()
    suffix = sys.argv[2] if len(sys.argv) > 2 else 'pilot'
    start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    with ProcessPoolExecutor(workers) as pool, (ROOT / (suffix + '_results.csv')).open('w', newline='') as f:
        writer = None
        for j, row in enumerate(pool.map(run, range(start, count), chunksize=4)):
            if row['status'] == 'excluded':
                # Feasibility exclusions are recorded separately and never simulated.
                with (ROOT / (suffix + '_excluded.csv')).open('a') as excluded:
                    excluded.write(f"{row['draw']},{row['seed']},{row['local_demand']}\n")
                continue
            if writer is None:
                writer = csv.DictWriter(f, fieldnames=list(row)); writer.writeheader()
            writer.writerow(row)
            if j % 256 == 0:
                f.flush(); print('processed draw', start + j, 'of', count, flush=True)
    (ROOT / (suffix + '_manifest.json')).write_text(json.dumps({'start_inclusive':start, 'end_exclusive':count, 'population': 40000, 'seed_root': v4.SEED, 'source_commit': '32849bdc1ca3252e4024660f51708abe0da53d24', 'elapsed_seconds': time.time()-t, 'purpose': 'exploratory paired sensitivity, not full Revision 2.4 calibration'}, indent=2)+'\n')
    print('completed', count, 'in', round(time.time()-t, 1), 'seconds')
