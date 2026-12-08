"""Rerun the Explorer's remaining charts on the final 342-setting model (Revision 2.6 inputs, saved seeds).

For each kept setting (rev26_accepted4 and local_demand < 0.9) this runs the main arm and the arms behind each Explorer
chart, and writes one JSON line per setting. Gate: the main arm reproduces the saved rev26 S, S*, T, poor40, rich40.
Usage: python3 rerun_342_all.py FINAL_DIR WORKERS OUT.jsonl [LIMIT]
"""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np

FINAL = sys.argv[1]
sys.path.insert(0, FINAL)
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting  # noqa: E402
sys.path.insert(0, FINAL + '/../guangzhou-revision-1.6-home-input')
import sweep  # noqa: E402

REF = {int(r['draw']): r for r in kept_rows()}
SECOND_GATE_OFF = dict(TERM_SHARE=0, HOL_SHARE=0, FT_SHARE=0, ART_SHARE=0, HK_SHARE=0)
LEVELS = (0.5, 1.0, 2.0, 3.0, 4.0)       # multiples of each setting's own PRE_EFF and POST_EFF
SKILL_W = (0.0, 0.125, 0.25, 0.375, 0.5)
BANDS_EDGES = np.array([.01, .05, .10, .25, .50])


def bands(score, academic):
    order = np.argsort(-np.where(academic, score, -np.inf), kind='stable')
    pct = np.empty(len(score)); pct[order] = (np.arange(len(score)) + .5) / len(score)
    return np.where(academic, np.searchsorted(BANDS_EDGES, pct), 6)


def floors(d):
    return {k: float(v) for k, v in sweep.floor_rates(d).items()}


def part(d):
    ac, loc, w = d['acad'], d['hukou'], d['logw']
    q40, q60 = np.quantile(w[loc], [.4, .6])
    b = d['boarder_hs']; anyp = d['term'] | d['hol']
    m = lambda x, g: float(x[g].mean()) if g.any() else float('nan')
    return dict(pre=float(d['pre'].mean()), post=m(anyp, ac),
                term_board=m(d['term'], ac & b), term_day=m(d['term'], ac & ~b), hol_board=m(d['hol'], ac & b),
                post_poor=m(anyp, ac & loc & (w <= q40)), post_rich=m(anyp, ac & loc & (w >= q60)),
                pre_poor=m(d['pre'], loc & (w <= q40)), pre_rich=m(d['pre'], loc & (w >= q60)),
                ft=int(d['ft'].sum()), ft_cand=int(d['ft_cand'].sum()))


def moved_down(d, kw):
    """Fixed-placement rank-band check (rank_components.py logic): remove rich-40% buyers' own tutoring and full-time gains."""
    p, w, loc, tal = d['p'], d['logw'], d['hukou'], d['tal']
    n = len(w); tr = (np.argsort(np.argsort(tal)) + .5) / n
    mult = (1 + p['EFF_SLOPE'] * (2 * d['wr'] - 1)) * (1 + p['TUT_TAL_SLOPE'] * (2 * tr - 1))
    if p['TUT_FLOOR'] is not None: mult = np.maximum(mult, p['TUT_FLOOR'])
    s_pre = d['sd_zk0'] if p['TUT_STD'] else 1.0; s_post = d['sd_gk0'] if p['TUT_STD'] else 1.0
    tut = ((1 - p['DECAY']) * p['PRE_EFF'] * d['pre'] * mult * s_pre + p['POST_EFF'] * (d['term'].astype(float) + d['hol']) * mult * s_post)
    full = d['ft'] * (p['FT_EFF'] * s_post - (d['hteach2'] + d['peer2']))
    buyer = (w >= np.quantile(w[loc], .6)) & d['acad']
    poor = loc & (w <= np.quantile(w[loc], .4)); able = poor & (tal >= np.quantile(tal, .9))
    with_ = bands(d['gk_eff'], d['acad'])
    out = {}
    for name, g in (('all', tut + full), ('tutoring', tut)):
        without = bands(d['gk_eff'] - g * buyer, d['acad'])
        out[name] = float((with_ > without)[able].mean())
    out['n_able'] = int(able.sum())
    return out


def one(i):
    seed, kw = main_setting(i)
    run = lambda **mod: gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **mod})
    d = run(); m = metrics(d, 'b')
    ref = REF[i]
    row = {'draw': i, 'gate_ok': int(all(abs(m['b_' + k] - float(ref['rev26_' + k])) <= 1e-12 for k in ('S', 'Sstar', 'T', 'poor40', 'rich40'))),
           'S': m['b_S'], 'Sstar': m['b_Sstar'], 'T': m['b_T'], 'floors': floors(d), 'nh': sweep.nonhukou_paths(d), 'part': part(d)}
    row['rank'] = {'1.0': moved_down(d, kw)}
    # inputs
    arms = {'nohome': dict(HOME=0.0), 'nozone': dict(TEACH_ZONE=0.0), 'nopre': dict(PRE_EFF=0.0),
            'all3': dict(HOME=0.0, TEACH_ZONE=0.0, PRE_EFF=0.0), 'nopost': SECOND_GATE_OFF, 'noreband': dict(REBAND=False)}
    row['inputs'] = {k: floors(run(**v)) for k, v in arms.items()}
    # boarding and home input
    row['home'] = {'principal': floors(run(HOME_HS=0.0)), 'boarders_cut': floors(run(HOME_HS=1.0, BOARD_HOME=0.0)),
                   'all_home': floors(run(HOME_HS=1.0, BOARD_SHARE=0.0)), 'drawn': row['floors']}
    for k, v in (('principal', dict(HOME_HS=0.0)), ('boarders_cut', dict(HOME_HS=1.0, BOARD_HOME=0.0)), ('all_home', dict(HOME_HS=1.0, BOARD_SHARE=0.0))):
        e = run(**v); row['home'][k + '_S'] = float(sweep.rates(e, e['uni'], 'zk'))
    # participation arms
    row['part_arms'] = {'nored': part(run(BAN_RED=0.0)), 'allday': part(run(BOARD_SHARE=0.0))}
    # skills
    sk = {}
    for wgt in SKILL_W:
        e = d if wgt == 0.0 else run(N_WEIGHT=wgt)
        c, nc, w, loc = e['tal'], e['ncog'], e['logw'], e['hukou']
        lo, hi = np.quantile(w[loc], [.4, .6])
        c10 = c >= np.quantile(c, .9); both = c10 & (nc >= np.quantile(nc, .9))
        sk[str(wgt)] = {nm: [float(e['uni'][s & loc & (w <= lo)].mean()), float(e['uni'][s & loc & (w >= hi)].mean())] for nm, s in (('c10', c10), ('both10', both))}
    row['skills'] = sk
    # restriction: paired with and without the 2021-style cut at the same aggregate size, at scaled tutoring effects
    rs = {}
    for lev in LEVELS:
        eff = dict(PRE_EFF=kw['PRE_EFF'] * lev, POST_EFF=kw['POST_EFF'] * lev)
        free = floors(run(**eff, BAN_RED=0.0))['floor10_poor40']
        g0 = floors(run(**eff, BAN_RED=0.0, BAN_GRAD=0.0, BAN_TARGET=0.4))['floor10_poor40']
        g1 = floors(run(**eff, BAN_RED=0.0, BAN_GRAD=1.0, BAN_TARGET=0.4))['floor10_poor40']
        rs[str(lev)] = [100 * (g0 - free), 100 * (g1 - free)]
        if lev != 1.0:
            row['rank'][str(lev)] = moved_down(run(**eff), kw)
    row['restriction'] = rs
    return row


if __name__ == '__main__':
    workers, out = int(sys.argv[2]), sys.argv[3]
    ids = sorted(REF)
    if len(sys.argv) > 4: ids = ids[:int(sys.argv[4])]
    t = time.time()
    with ProcessPoolExecutor(workers) as pool, open(out, 'w') as f:
        for j, r in enumerate(pool.map(one, ids, chunksize=1)):
            f.write(json.dumps(r) + '\n'); f.flush()
            if j % 20 == 0: print(j, round(time.time() - t), flush=True)
    print('done', len(ids), round(time.time() - t))
