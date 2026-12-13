"""Unified final run, part 1b: the two Appendix B numbers that need extra runs, on the 342 kept settings.

(1) samefade: DECAY_HOME = DECAY (home advantage fades as fast as school advantages) vs the main model.
(2) concentration of selective places by wealth rank among local pupils, against a merit benchmark (inequality_indices.indices).
Usage: python3 final_appendix_b.py WORKERS. Writes final_appendix_b.csv and final_appendix_b.json.
"""
import csv, json, statistics as st, sys
from concurrent.futures import ProcessPoolExecutor
from final_common import HERE, R, gz_v5, metrics, N_PUPILS, kept_ids, main_setting

sys.path.insert(0, str(R / 'guangzhou-revision-1.6-home-input'))
from inequality_indices import indices  # noqa: E402


def one(i):
    seed, kw = main_setting(i)
    d = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    b = metrics(d, 'base'); ix = indices(d)
    s = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, 'DECAY_HOME': kw['DECAY']}), 'same')
    return {'draw': i, **{k: b[k] for k in ('base_S', 'base_poor40', 'base_rich40')}, **{k: s[k] for k in ('same_S', 'same_poor40', 'same_rich40')},
            **{k: ix[k] for k in ('uni_C_loc', 'uni_Cmerit_loc', 'uni_excess_loc')}}


def q(v):
    v = sorted(v); return {'median': st.median(v), 'p05': v[int(.05 * (len(v) - 1))], 'p95': v[int(.95 * (len(v) - 1))]}


if __name__ == '__main__':
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = list(pool.map(one, sorted(kept_ids()), chunksize=4))
    with (HERE / 'final_appendix_b.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    g = lambda r, t: 100 * (r[f'{t}_rich40'] - r[f'{t}_poor40'])
    out = {'n': len(rows),
           'slower_home_fade_S_rise': q([r['base_S'] - r['same_S'] for r in rows]),
           'slower_home_fade_gap_widening_pts': q([g(r, 'base') - g(r, 'same') for r in rows]),
           'slower_home_fade_share_S_higher': sum(r['base_S'] > r['same_S'] for r in rows) / len(rows),
           'slower_home_fade_share_S_equal': sum(r['base_S'] == r['same_S'] for r in rows) / len(rows),
           'conc_uni_local': q([r['uni_C_loc'] for r in rows]), 'conc_merit_local': q([r['uni_Cmerit_loc'] for r in rows]),
           'conc_excess_local': q([r['uni_excess_loc'] for r in rows]),
           'share_excess_positive': sum(r['uni_excess_loc'] > 0 for r in rows) / len(rows)}
    (HERE / 'final_appendix_b.json').write_text(json.dumps(out, indent=1) + '\n'); print(json.dumps(out, indent=1))
