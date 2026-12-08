"""Paired exploratory scenarios; defaults to three draws, not a research estimate."""
import argparse
import csv
import json
import sys
from pathlib import Path
import numpy as np
import social_model

parser = argparse.ArgumentParser()
parser.add_argument('--repo', type=Path, default=Path(__file__).resolve().parents[2] / 'work/atlas-social')
parser.add_argument('--count', type=int, default=3)
parser.add_argument('--n', type=int, default=40000)
parser.add_argument('--ensemble', choices=['A', 'B'], default='A')
parser.add_argument('--output', type=Path, default=Path(__file__).with_name('smoke_results.json'))
args = parser.parse_args()
if args.count < 1 or args.n < 1000:
    parser.error('count must be positive and n at least 1000')
sys.path.insert(0, str(args.repo / 'research/guangzhou-cfps-recal/scripts'))
import cfps_common as c

c.set_ranges('cfps')
path = args.repo / f'research/guangzhou-cfps-recal/outputs/cfps_kept_{args.ensemble}.csv'
with path.open() as f:
    ids = [int(row['draw']) for row in csv.DictReader(f)][:args.count]
arms = {'base': {}, 'access': {'SOC_ACCESS': .5}, 'quality': {'SOC_QUALITY': .5},
        'time': {'SOC_BOARD_TIME': .25},
        'combined': {'SOC_ACCESS': .5, 'SOC_QUALITY': .5, 'SOC_BOARD_TIME': .25}}
records = []
for i in ids:
    *_, seed, kw = c.setting(i)
    original = c.gz_v5.run(n=args.n, seed=seed, **kw)
    base = social_model.run(n=args.n, seed=seed, **kw)
    for key, value in original.items():
        if isinstance(value, np.ndarray) and not np.array_equal(value, base[key], equal_nan=True):
            raise AssertionError(f'zero-effect identity failed: draw {i}, {key}')
    for name, opts in arms.items():
        d = base if name == 'base' else social_model.run(n=args.n, seed=seed, **kw, **opts)
        m = c.metrics(d, 'm')
        local = d['hukou']; middle = local & (d['wr'] >= .45) & (d['wr'] < .55)
        sn = d['social_center']; low = middle & (sn < 0); high = middle & (sn >= 0)
        records.append({'draw': i, 'arm': name, 'T': float(m['m_T']),
                        'poor40': float(m['m_poor40']), 'rich40': float(m['m_rich40']),
                        'pre_uptake': float(d['pre'].mean()),
                        'midwealth_low_network_pre': float(d['pre'][low].mean()) if low.any() else None,
                        'midwealth_high_network_pre': float(d['pre'][high].mean()) if high.any() else None})
args.output.write_text(json.dumps({'description': 'Exploratory assumptions; no empirical estimates; not a full ensemble.',
                                  'ensemble': args.ensemble, 'n': args.n, 'identity': 'PASS',
                                  'scenarios': arms, 'records': records}, indent=2) + '\n')
print(f'Identity PASS for {len(ids)} draws; wrote {args.output}')
