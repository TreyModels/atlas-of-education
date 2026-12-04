"""Merge rev25_results_*_*.csv into rev25_results.csv; check that every draw 0..N-1 appears once with no errors.
Usage: python3 merge_rev25.py [N]   (default 20480)"""
import csv, sys
from rev25_common import HERE
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20480
rows = []
for path in sorted(HERE.glob('rev25_results_*_*.csv')):
    with path.open() as f:
        rows.extend(csv.DictReader(f))
ids = sorted(int(r['draw']) for r in rows)
assert ids == list(range(N)), f'coverage problem: {len(ids)} rows, {len(set(ids))} unique'
errors = [r['draw'] for r in rows if r['error']]
assert not errors, f'draws with errors: {errors[:20]}'
rows.sort(key=lambda r: int(r['draw']))
with (HERE / 'rev25_results.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('merged', len(rows), 'draws, no errors')
