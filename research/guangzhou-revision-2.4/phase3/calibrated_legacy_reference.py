"""Guangzhou-structured scenario: real 2026 school plans, beds, ownership and cutoff order.

Family-background parameters stay as uncertain as in sweep.py; only institutions are constrained.
"""
import csv, json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import sweep

ROOT = Path(__file__).resolve().parent
_rows = list(csv.DictReader((ROOT / 'schools_2026.csv').open()))
SCHOOLS = {k: np.array([float(r[k]) for r in _rows]) for k in ('plan', 'beds', 'cutoff')}
SCHOOLS['private'] = np.array([r['ownership'] == '\u6c11\u529e' for r in _rows])
sweep.N = 151_000
sweep.RANGES.update(ZHIBIAO=[.5, .6], QUOTA=[.08, .18], SCHOOL_VA=[0, .2], TEACH_SD=[.17, .45],
                    TOP_TEACH=[.10, .20], PEER=[.24, .34], PRIV_FILL=[.6, 1.0])
sweep.gz_v5.P['SCHOOLS'] = SCHOOLS
KEYS = ['floor5_poor40', 'floor5_rich40', 'floor10_poor40', 'floor10_rich40', 'floor20_poor40', 'floor20_rich40',
        'floor10_poor10', 'floor10_rich10', 'S', 'Sstar', 'T', 'academic_share', 'nh_public', 'nh_private',
        'nh_exit', 'nh_vocational', 'hukou_gap', 'displaced_hk']

if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(sweep.simulate, range(sweep.DRAWS), chunksize=4))
    for r in rows:
        r.pop('SCHOOLS', None)
    with (ROOT / 'calibrated.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    base = list(csv.DictReader((ROOT / 'draws.csv').open()))
    q = lambda data, k: dict(zip(['median', 'p05', 'p95'], map(float, np.quantile([float(r[k]) for r in data], [.5, .05, .95]))))
    out = {k: dict(stylised=q(base, k), guangzhou=q(rows, k)) for k in KEYS}
    (ROOT / 'calibrated_summary.json').write_text(json.dumps(out, indent=2) + '\n')
    for k, v in out.items():
        print(k, round(v['stylised']['median'], 3), '->', {a: round(b, 3) for a, b in v['guangzhou'].items()})
