"""Merge cfps_results_*_*.csv; require every draw 0..N-1 exactly once and no errors.
Usage: python3 cfps_merge.py [N]  (default 20480)"""
import csv
import sys
from pathlib import Path

import cfps_common as C

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20480
rows = []
for path in sorted(C.HERE.glob('cfps_results_*_*.csv')):
    if path.name in ('cfps_results_0_20480.csv',):
        continue
    with path.open() as f:
        rows.extend(csv.DictReader(f))
ids = sorted(int(r['draw']) for r in rows)
assert ids == list(range(N)), f'coverage problem: {len(ids)} rows, {len(set(ids))} unique'
errors = [r['draw'] for r in rows if r['error']]
assert not errors, f'draws with errors: {errors[:20]}'
rows.sort(key=lambda r: int(r['draw']))
out = C.HERE / 'cfps_results_0_20480.csv'
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print('merged', len(rows), 'draws, no errors ->', out)
