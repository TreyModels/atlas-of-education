#!/usr/bin/env python3
"""Rebuild the Guangzhou Explorer's saved-run data (dials.json and the 'fitted' block of data.json)
from the 342-setting design (Revision 2.4 working-paper baseline).

Inputs (read only):
  RES    rev26_results_0_20480.csv   all 20,480 draws; kept = rev26_accepted4 == 1 and local_demand < 0.9 (342)
  NOTUT  notut_all.csv               paired arm with PRE_EFF = POST_EFF = 0 for every draw (gz_explorer_notut_arm.py)
Usage: build_gz_explorer_rev24.py RES NOTUT EXPLORER_DIR [numbers.json]
"""
import json, sys
import numpy as np, pandas as pd

res, notut, out = sys.argv[1], sys.argv[2], sys.argv[3]
d = pd.read_csv(res).merge(pd.read_csv(notut)[['draw', 'notut_poor40', 'notut_rich40']], on='draw')
assert len(d) == 20480
d['kept'] = ((d.rev26_accepted4 == 1) & (d.local_demand < 0.9)).astype(int)
assert d.kept.sum() == 342, d.kept.sum()

SCALE = 10000
DIALS = ['DECAY', 'DYN_COMP', 'HOME', 'HOME_FADE_RATIO', 'TEACH_SD', 'TEACH_ZONE', 'NOISE', 'TUT_EFF', 'TUT_TAL_SLOPE',
         'GROW', 'BOARD_HOME', 'BAN_RED', 'NONHUKOU', 'ART_SHARE']
d['in_TUT_EFF'] = (d.in_PRE_EFF / 0.15 + d.in_POST_EFF / 0.10) / 2
r = lambda s: [int(x) for x in np.round(s.to_numpy() * SCALE)]

dj = json.load(open(f'{out}/dials.json'))
cols = {k: r(d['in_' + k]) for k in DIALS}
cols['accepted'] = [int(x) for x in d.kept]
cols.update(poor40=r(d.rev26_poor40), rich40=r(d.rev26_rich40), S=r(d.rev26_S), Sstar=r(d.rev26_Sstar), T=r(d.rev26_T),
            notut_poor40=r(d.notut_poor40), notut_rich40=r(d.notut_rich40))
dj['cols'] = {k: cols[k] for k in dj['cols']}
dj['accepted'] = 342
dj['source'] = ('research/guangzhou-revision-2.6/rev26_results_0_20480.csv (kept = rev26_accepted4 and local_demand < 0.9); '
                'notut_* from the paired no-tutoring arm of the same settings and seeds')
dj['about'] = ("Saved runs for the page's dials (Revision 2.4 working-paper design: 20,480 settings, 342 kept). Values are integers: "
               "divide by scale. DYN_COMP is how much early skill compounds in later growth; GROW is the pace of talent growth after 15. "
               "TUT_EFF is the mean of PRE_EFF and POST_EFF taken as positions inside their ranges. Outcomes: poor40 and rich40 are the "
               "chance of a selective university place for talented poorer and richer pupils; S, Sstar and T are rich-to-poor ratios "
               "(same score; same score and ability; same ability); notut_* are the same chances with tutoring effects switched off.")
json.dump(dj, open(f'{out}/dials.json', 'w'), separators=(',', ':'))

# ---- 'fitted' block of data.json
def block(m):
    s = d[m]
    pc = lambda c: [round(float(s[c].median()) * 100, 6), round(float(np.percentile(s[c], 5)) * 100, 6), round(float(np.percentile(s[c], 95)) * 100, 6)]
    gap = (s.rev26_rich40 - s.rev26_poor40) - (s.notut_rich40 - s.notut_poor40)
    return dict(n=int(m.sum()), poor=pc('rev26_poor40'), rich=pc('rev26_rich40'), S=float(s.rev26_S.median()),
                S_p=[float(np.percentile(s.rev26_S, 5)), float(np.percentile(s.rev26_S, 95))],
                S_gt1=float((s.rev26_S > 1).mean()), Sstar=float(s.rev26_Sstar.median()),
                Sstar_p=[float(np.percentile(s.rev26_Sstar, 5)), float(np.percentile(s.rev26_Sstar, 95))],
                tut_pts=float(gap.median() * 100))

kept = d.kept == 1
k = d[kept]
groups = {
    'all': d.index == d.index,
    'kept': kept,
    'fastfade': kept & (d.in_DECAY >= 0.67),
    'slowfade': kept & (d.in_DECAY < 0.33),
    'homeslow': kept & (d.in_HOME_FADE_RATIO < 1 / 3),
    'tutstrong': kept & (d.in_TUT_TAL_SLOPE >= 2 / 3),
}
nums = {g: block(m) for g, m in groups.items()}
json.dump(nums, open(sys.argv[4] if len(sys.argv) > 4 else '/dev/stdout', 'w'), indent=1)
