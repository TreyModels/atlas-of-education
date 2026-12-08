"""Big server, part 3: merge full_results.csv (draws 0..20479) with big_results_*_*.csv shards.

Usage: python3 merge_big.py END     (END = 204800 for the standard big run)
Checks every draw 0..END-1 appears exactly once with no errors. Writes big_all.csv (large: keep it on the server).
"""
import csv, sys
from common import HERE
end = int(sys.argv[1])
paths = [HERE / 'full_results.csv'] + sorted(HERE.glob('big_results_*_*.csv'))
rows = []
for path in paths:
    with path.open() as f:
        rows.extend(csv.DictReader(f))
ids = sorted(int(r['draw']) for r in rows)
assert ids == list(range(end)), f'coverage problem: {len(ids)} rows, {len(set(ids))} unique, expected {end}'
errors = [r['draw'] for r in rows if r['error']]
assert not errors, f'draws with errors: {errors[:20]}'
rows.sort(key=lambda r: int(r['draw']))
with (HERE / 'big_all.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('merged', len(rows), 'draws, no errors')
