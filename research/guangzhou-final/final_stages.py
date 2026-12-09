"""Unified final run, part 6: how the richer-poorer skill gap among able local pupils is built, stage by stage.

Able = top tenth of starting ability (whole cohort); local pupils only; poorer/richer = bottom/top 40% of local wealth.
Gap at 15 = mean skill15 (richer able) - mean skill15 (poorer able), in zhongkao-SD units (sd_zk0).
Gap at 18 = same for gk_eff (gaokao score before exam-day luck: skill at 18 + tutoring + routes), in gaokao-SD units (sd_gk0).
Each source's contribution = gap(main) - gap(source switched off), same pupils (paired). One-at-a-time removals interact,
so contributions need not sum to the total. Usage: python3 final_stages.py WORKERS. Writes final_stages.csv/.json.
"""
import csv, json, statistics as st, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from final_common import HERE, gz_v5, N_PUPILS, kept_ids, main_setting

ARMS = {
    'base': {},
    # by 15
    'nokg': {'KG_EFF': 0.0, 'KG_ACC_GAP': 0.0},
    'nohome': {'HOME': 0.0},
    'nozone': {'TEACH_ZONE': 0.0},
    'nopre': {'PRE_EFF': 0.0},
    'nored': {'BAN_RED': 0.0},                                   # before the 2021 restriction
    'nored_nopre': {'BAN_RED': 0.0, 'PRE_EFF': 0.0},
    # 15 to 18
    'noschool': {'SCHOOL_VA': 0.0, 'TOP_TEACH': 0.0, 'PEER': 0.0},
    'nohomehs': {'HOME_HS': 0.0, 'BOARD_HOME': 0.0},
    'nopost': {'POST_EFF': 0.0},
    'noft': {'FT_EFF': 0.0},
    'noroutes': {'ART_BONUS': 0.0, 'HK_BONUS': 0.0},
}


def gaps(d):
    loc = d['hukou']; w = d['logw']; tal = d['tal']
    able = tal >= np.quantile(tal, .9)
    q40, q60 = np.quantile(w[loc], [.4, .6])
    poor, rich = able & loc & (w <= q40), able & loc & (w >= q60)
    g15 = (d['skill15'][rich].mean() - d['skill15'][poor].mean()) / d['sd_zk0']
    g18 = (d['gk_eff'][rich].mean() - d['gk_eff'][poor].mean()) / d['sd_gk0']
    return float(g15), float(g18)


def one(i):
    seed, kw = main_setting(i)
    row = {'draw': i}
    for tag, mod in ARMS.items():
        row[f'{tag}_g15'], row[f'{tag}_g18'] = gaps(gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **mod}))
    return row


def q(v):
    v = sorted(v); return {'median': st.median(v), 'p05': v[int(.05 * (len(v) - 1))], 'p95': v[int(.95 * (len(v) - 1))]}


if __name__ == '__main__':
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = list(pool.map(one, sorted(kept_ids()), chunksize=4))
    with (HERE / 'final_stages.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    c = lambda arm, age: q([r[f'base_{age}'] - r[f'{arm}_{age}'] for r in rows])
    out = {'n': len(rows), 'units': 'SD of zhongkao (g15) or gaokao before luck (g18)',
           'gap15': q([r['base_g15'] for r in rows]), 'gap18': q([r['base_g18'] for r in rows]),
           'gap15_before_restriction': q([r['nored_g15'] for r in rows]),
           'by15': {a: c(a, 'g15') for a in ('nokg', 'nohome', 'nozone', 'nopre')},
           'pre_tutoring_before_restriction_g15': q([r['nored_g15'] - r['nored_nopre_g15'] for r in rows]),
           'by18': {a: c(a, 'g18') for a in ('nohome', 'nozone', 'nokg', 'nopre', 'noschool', 'nohomehs', 'nopost', 'noft', 'noroutes')}}
    (HERE / 'final_stages.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps({k: (round(v['median'], 3) if isinstance(v, dict) and 'median' in v else
                          {a: round(b['median'], 3) for a, b in v.items()} if isinstance(v, dict) else v) for k, v in out.items()}, indent=1))
