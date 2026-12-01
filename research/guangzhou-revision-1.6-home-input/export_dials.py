"""Write public/guangzhou-explorer/dials.json for the "Set the dials yourself" simulator.

Reads draws_fit3.csv (20,480 saved runs, Revision 2.2 design with tutoring effects in exam-score SD units; accepted = 1 marks the 880 that match the observed targets) and ranges.json
(the published input ranges). Keeps only the twelve dial inputs, the accepted flag and the outcomes the page shows.
Every number is stored as an integer count of 0.0001 (so "round to 4 decimals" with no decimal point in the file);
the page divides by `scale`. The two tutoring-effect inputs are folded into one dial, TUT_EFF: the average of
PRE_EFF and POST_EFF, each taken as its position inside its own range (0 = lowest, 1 = highest).

The page does no simulation. It weights these saved runs by closeness to the dials the reader has set.
Run after fit_reality_v3.py; then run export_explorer.py to refresh the served hashes (dials.json is listed there).
"""
import csv, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
SITE = ROOT.parents[1] / 'public' / 'guangzhou-explorer'
SCALE = 10000

rows = list(csv.DictReader((ROOT / 'draws_fit3.csv').open()))
col = lambda k: np.array([float(r[k]) for r in rows])
assert len(rows) == 20480
published = json.loads((ROOT / 'ranges.json').read_text())

# input -> (min, max); the last four are the Revision 1.6 and 2.1 additions
RANGES = {k: published[k] for k in ('DECAY', 'HOME', 'TEACH_SD', 'TEACH_ZONE', 'NOISE')}
RANGES.update({'HOME_FADE_RATIO': [0.0, 1.0], 'TUT_TAL_SLOPE': [0.0, 1.0], 'BOARD_HOME': [0.0, 0.5]})
for k in ('BAN_RED', 'NONHUKOU', 'ART_SHARE'):
    RANGES[k] = published[k]
RANGES['TUT_EFF'] = [0.0, 1.0]
DIALS = ['DECAY', 'HOME', 'HOME_FADE_RATIO', 'TEACH_SD', 'TEACH_ZONE', 'NOISE',
         'TUT_EFF', 'TUT_TAL_SLOPE', 'BOARD_HOME', 'BAN_RED', 'NONHUKOU', 'ART_SHARE']

pre_lo, pre_hi = published['PRE_EFF']
post_lo, post_hi = published['POST_EFF']
inputs = {k: col(k) for k in DIALS if k != 'TUT_EFF'}
inputs['TUT_EFF'] = 0.5 * ((col('PRE_EFF') - pre_lo) / (pre_hi - pre_lo) + (col('POST_EFF') - post_lo) / (post_hi - post_lo))

for k in DIALS:
    lo, hi = RANGES[k]
    tol = 1e-9
    assert inputs[k].min() >= lo - tol and inputs[k].max() <= hi + tol, (k, inputs[k].min(), inputs[k].max(), lo, hi)

OUT = {'poor40': 'fit_poor40', 'rich40': 'fit_rich40', 'S': 'fit_S', 'Sstar': 'fit_Sstar', 'T': 'fit_T',
       'notut_poor40': 'notut_poor40', 'notut_rich40': 'notut_rich40'}
cols = {k: np.round(v * SCALE).astype(int).tolist() for k, v in inputs.items()}
cols['accepted'] = col('accepted').astype(int).tolist()
for k, src in OUT.items():
    cols[k] = np.round(col(src) * SCALE).astype(int).tolist()

acc = col('accepted') == 1
assert len(rows) == 20480 and int(acc.sum()) == 880
doc = {
    'about': 'Saved runs for the page\'s dials. Values are integers: divide by scale. TUT_EFF is the mean of PRE_EFF and POST_EFF '
             'taken as positions inside their ranges. Outcomes: poor40 and rich40 are the chance of a selective university '
             'place for talented poorer and richer pupils; S, Sstar and T are rich-to-poor ratios (same score; same score and '
             'talent; same talent); notut_* are the same chances with tutoring effects switched off.',
    'source': 'research/guangzhou-revision-1.6-home-input/draws_fit3.csv',
    'scale': SCALE, 'runs': len(rows), 'accepted': int(acc.sum()),
    'dials': DIALS, 'ranges': {k: RANGES[k] for k in DIALS},
    'tut_eff_from': {'PRE_EFF': published['PRE_EFF'], 'POST_EFF': published['POST_EFF']},
    'cols': cols,
}
path = SITE / 'dials.json'
path.write_text(json.dumps(doc, separators=(',', ':')))
print(path, f'{path.stat().st_size / 1e6:.2f} MB', len(rows), 'runs', int(acc.sum()), 'accepted')
