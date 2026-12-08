"""Task C: the gaokao scaling check on ALL 735 accepted Revision 2.3 settings (the earlier check used 64).

Usage: python3 scaling_check_all.py WORKERS
"""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from common import HERE, SOURCE, v4, gz_v5, N_PUPILS


def one(i):
    _, _, _, _, seed, kw = v4.setting(i)
    a = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    b = gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, 'PRE_EFF': 0., 'POST_EFF': 0., 'FT_EFF': 0.})
    return {'draw': i, 'seed': seed, 'baseline_sd_proxy': a['sd_gk0'], 'zero_effect_sd': b['sd_gk0'],
            'difference': a['sd_gk0'] - b['sd_gk0'], 'relative_difference': a['sd_gk0'] / b['sd_gk0'] - 1,
            'fraction_academic_membership_changed': float(np.mean(a['acad'] != b['acad']))}


if __name__ == '__main__':
    with (SOURCE / 'draws_fit4.csv').open() as f:
        ids = [int(r['draw']) for r in csv.DictReader(f) if r['accepted'] == '1']
    assert len(ids) == 735, len(ids)
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = list(pool.map(one, ids, chunksize=4))
    with (HERE / 'scaling_check_all.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('completed', len(rows))
