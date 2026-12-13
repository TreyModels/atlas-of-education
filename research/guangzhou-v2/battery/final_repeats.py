"""Unified final run, part 2: fresh cohorts.

(a) ban:   the first 64 kept settings (by draw number), 9 fresh cohorts of 40,000: base vs nored (BAN_RED = 0).
(b) full:  all 342 kept settings, 10 fresh cohorts of 151,000 (real cohort size): base vs boardlag.
Fresh cohort seeds are extra_seed(i, k), k = 1..K (as in the earlier repeat checks).
Usage: python3 final_repeats.py WORKERS [ban|full|both] (default both). Writes final_repeat_ban.csv and final_repeat_full.csv.
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor
from final_common import HERE, gz_v5, metrics, kept_ids, main_setting, extension_values, extra_seed

KEEP = ('S', 'Sstar', 'T', 'poor40', 'rich40')


def run_job(job):
    i, k, n, arms = job
    _, kw = main_setting(i)
    sk = extra_seed(i, k)
    row = {'draw': i, 'k': k, 'n': n}
    for tag, mod in arms.items():
        m = metrics(gz_v5.run(n=n, seed=sk, **{**kw, **mod}), tag)
        row.update({f'{tag}_{x}': m[f'{tag}_{x}'] for x in KEEP})
    return row


def go(pool, jobs, name):
    t = time.time(); rows = []
    for j, r in enumerate(pool.map(run_job, jobs, chunksize=2)):
        rows.append(r)
        if j % 200 == 0:
            print(name, f'{j}/{len(jobs)} {time.time() - t:.0f}s', flush=True)
    with (HERE / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(name, 'done', len(rows), 'in', round(time.time() - t), 's', flush=True)


if __name__ == '__main__':
    workers = int(sys.argv[1])
    ids = sorted(kept_ids())
    ban = [(i, k, 40_000, {'base': {}, 'nored': {'BAN_RED': 0.0}}) for i in ids[:64] for k in range(1, 10)]
    full = [(i, k, 151_000, {'base': {}, 'boardlag': {'BOARD_LAG': extension_values(i)['BOARD_LAG']}}) for i in ids for k in range(1, 11)]
    part = sys.argv[2] if len(sys.argv) > 2 else 'both'
    with ProcessPoolExecutor(workers) as pool:
        if part in ('ban', 'both'):
            go(pool, ban, 'final_repeat_ban.csv')
        if part in ('full', 'both'):
            go(pool, full, 'final_repeat_full.csv')
