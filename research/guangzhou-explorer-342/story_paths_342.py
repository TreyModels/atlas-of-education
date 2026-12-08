"""Example-pupil paths for the Explorer's storyboard, on the final model.
Picks the retained setting whose poor-40 and rich-40 selective-place rates are closest to the 342-setting medians, reruns it
at its saved seed (gate: S, S*, T, poor40, rich40 equal the saved rev26 values), and writes story_paths.json.
Usage: story_paths_342.py FINAL_DIR OUT.json NUMBERS.json"""
import json, sys
import numpy as np
FINAL = sys.argv[1]; sys.path.insert(0, FINAL)
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting  # noqa: E402
N = json.load(open(sys.argv[3]))
rows = kept_rows()
pm = np.median([float(r['rev26_poor40']) for r in rows]); rm = np.median([float(r['rev26_rich40']) for r in rows])
best = min(rows, key=lambda r: (float(r['rev26_poor40']) - pm) ** 2 + (float(r['rev26_rich40']) - rm) ** 2)
i = int(best['draw']); seed, kw = main_setting(i)
d = gz_v5.run(n=N_PUPILS, seed=seed, **kw); m = metrics(d, 'b')
gate = all(abs(m['b_' + k] - float(best['rev26_' + k])) <= 1e-12 for k in ('S', 'Sstar', 'T', 'poor40', 'rich40'))
assert gate, 'gate'
n = len(d['tal']); ac = d['acad']; sc = d['gk_eff']
order = np.lexsort((-sc, ~ac))                      # academic pupils first, then by effective score
rank = np.empty(n); rank[order] = np.arange(n)
final_pct = 100 * (1 - (rank + .5) / n)
tal_pct = 100 * (np.argsort(np.argsort(d['tal'])) + .5) / n
w, loc = d['logw'], d['hukou']
q10, q90 = np.quantile(w[loc], [.1, .9])
G = {'poor10_top10': loc & (w <= q10) & (tal_pct >= 90), 'rich10_top10': loc & (w >= q90) & (tal_pct >= 90),
     'rich10_p60': loc & (w >= q90) & (tal_pct >= 55) & (tal_pct < 65)}
out = {'source': f'research/guangzhou-explorer-342/story_paths_342.py: final model (gz_v5.py), retained setting draw {i} at its saved seed, {n:,} synthetic pupils; medians from the 342 retained settings (explorer_342_numbers.json)',
       'setting_draw': i, 'total_principal_student_runs': 342 * n,
       'principal_medians': {'poor40_top10_uni_pct': round(N['floor10_poor40'][0], 1), 'rich40_top10_uni_pct': round(N['floor10_rich40'][0], 1),
                             'poor10_top10_uni_pct': round(N['floor10_poor10'][0], 1), 'rich10_top10_uni_pct': round(N['floor10_rich10'][0], 1),
                             'reband_lift_pp': round(-N['inputs']['noreband'][2], 1)},
       'example_cohort_profiles': {k: {'n': int(g.sum()), 'academic_pct': round(float(ac[g].mean() * 100), 1), 'selective_uni_pct': round(float(d['uni'][g].mean() * 100), 1)} for k, g in G.items()},
       'points': {k: [[round(float(tal_pct[j]), 4), round(float(final_pct[j]), 4)] for j in np.flatnonzero(g)] for k, g in G.items()},
       'point_definition': 'Each pair is a saved synthetic pupil’s cohort-wide starting-ability percentile and final effective-score placement percentile, with academic pupils ranked first. Lines visually connect two endpoints. No intermediate stages are displayed. Middle-ability comparison covers the 55th through just below the 65th starting-ability percentile. Ranks use the saved effective scores and break ties by row order.'}
json.dump(out, open(sys.argv[2], 'w'), separators=(',', ':'))
print(i, out['example_cohort_profiles'], out['principal_medians'])
