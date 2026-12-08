"""Merge full_results_*.csv shards into full_results.csv and check that every draw 0..20479 appears exactly once with no errors."""
import csv
from common import HERE
rows = []
for path in sorted(HERE.glob('full_results_*_*.csv')):
    with path.open() as f:
        rows.extend(csv.DictReader(f))
ids = sorted(int(r['draw']) for r in rows)
assert ids == list(range(20480)), f'coverage problem: {len(ids)} rows, {len(set(ids))} unique'
errors = [r['draw'] for r in rows if r['error']]
assert not errors, f'draws with errors: {errors[:20]}'
rows.sort(key=lambda r: int(r['draw']))
with (HERE / 'full_results.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('merged', len(rows), 'draws, no errors')
