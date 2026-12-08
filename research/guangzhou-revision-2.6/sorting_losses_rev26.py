"""Revision 2.6 copy of sorting_losses_rev25.py: rev26 arm, settings passing all four fit targets.
Revision 2.5 copy of ../guangzhou-revision-2.4/sorting/sorting_losses.py: same measures, but each setting is run with the
rev25 arm (income recalibration + kindergarten switches) and only settings the rev25 arm accepts at the 0.90 screen are used.
Needs rev25_results.csv (run rev25_sweep.py and merge_rev25.py first). Writes sorting_losses_rev26.csv and sorting_losses_rev26_summary.json.

Original docstring follows.

Where able pupils are lost in the sorting machinery (Revision 2.3 fitted design, 735 settings).

Reads only model outputs; adds no mechanism. For each accepted setting of draws_fit4.csv, run the base model once
(same seed and inputs as fit_reality_v4.setting) and record, for able pupils (top 10% of starting ability, whole cohort):

  gate 1   share not on the academic track (below the public line, or shut out by the non-local cap and unable to pay)
  noise    among LOCAL able pupils off the academic track: share whose true skill at 15 (before exam-day luck) was at or
           above the public admission line. First-order definition: the line is held at its realised value.
  gate 2   among able pupils on the academic track: share reaching a selective place, by wealth group and boarding
  elite    share of able local pupils in an elite high school
  gk luck  among able local academic pupils without a place: share whose effective gaokao score without exam-day luck
           was at or above the realised cut-off (first-order; cut-off held fixed); also the reverse (placed only by luck)
  ghost    full-time institution pupils (keep a school place, study outside): share of cohort, wealth profile
  one2one  share of families whose modeled income could carry one-to-one full-time tutoring at RMB 100,000/month
           (RMB 1.2m/yr) under the model's own affordability rule (cost < 50% of income). Model income is an assumption.

Wealth groups: poorer = bottom 40%, richer = top 40% of LOCAL families (as in sweep.floor_rates).
Writes sorting_losses.csv and sorting_losses_summary.json next to this file.
"""
import csv, json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / 'guangzhou-revision-1.6-home-input'
sys.path.insert(0, str(MODEL)); sys.path.insert(0, str(HERE))
import gz_v5, sweep  # noqa: E402
from fit_reality_v4 import setting  # noqa: E402
from rev26_common import arms26  # noqa: E402

ONE2ONE_YR = 1_200_000


def share(mask, within):
    return float(mask[within].mean()) if within.any() else np.nan


def one(i):
    p, q, r, s, seed, kw = setting(i)
    kw = arms26(kw, i)['rev26']
    d = gz_v5.run(n=sweep.N, seed=seed, **kw)
    tal, loc, w = d['tal'], d['hukou'], d['logw']
    acad, public, uni = d['acad'], d['public'], d['uni']
    able = tal >= np.quantile(tal, .9)
    q40, q60 = np.quantile(w[loc], [.4, .6])
    poor, rich = w <= q40, w >= q60
    line = d['zk'][public].min()
    off = able & ~acad
    lost_noise = off & loc & (d['skill15'] >= line)
    out = dict(draw=i, seed=seed, NOISE=kw.get('NOISE'))
    groups = dict(all=able, local=able & loc, nonlocal_=able & ~loc,
                  local_poor=able & loc & poor, local_rich=able & loc & rich)
    for g, m in groups.items():
        out[f'offacad_{g}'] = share(~acad, m)
        out[f'uni_{g}'] = share(uni, m)
        out[f'uni_given_acad_{g}'] = share(uni, m & acad)
    for g in ('local', 'local_poor', 'local_rich'):
        m = groups[g]
        out[f'noise_lost_share_of_off_{g}'] = share(lost_noise, m & ~acad)
        out[f'noise_lost_share_of_able_{g}'] = share(lost_noise, m)
    la = able & loc & acad
    out['uni_given_acad_local_boarder'] = share(uni, la & d['boarder_hs'])
    out['uni_given_acad_local_day'] = share(uni, la & ~d['boarder_hs'])
    out['uni_given_acad_local_poor_boarder'] = share(uni, la & poor & d['boarder_hs'])
    out['uni_given_acad_local_rich_boarder'] = share(uni, la & rich & d['boarder_hs'])
    # elite high school (zhibiao or open) among able local pupils
    el = d['elite']
    for g in ('local', 'local_poor', 'local_rich'):
        out[f'elite_{g}'] = share(el, groups[g])
    # gaokao exam-day luck: academic able local pupils without a place whose effective score WITHOUT exam-day luck
    # (skill at 18 plus any route bonus) is at or above the selective cut-off actually realised. First-order definition.
    thr = d['gk_eff'][uni].min()
    nf = d['skill18'] + (d['gk_eff'] - d['gk'])
    lost_gk = able & loc & acad & ~uni & (nf >= thr)
    won_gk = able & loc & uni & (nf < thr)
    for g in ('local', 'local_poor', 'local_rich'):
        m = groups[g]
        out[f'gk_noise_lost_share_of_able_{g}'] = share(lost_gk, m)
        out[f'gk_noise_lost_share_of_missed_{g}'] = share(lost_gk, m & acad & ~uni)
        out[f'gk_noise_won_share_of_able_{g}'] = share(won_gk, m)
    # cohort-wide: of all selective places, share going to pupils outside the top 10% of starting ability
    out['places_to_non_top10_ability'] = share(~able, uni)
    # Of able local pupils who do NOT reach a selective place, where were they lost?
    miss = able & loc & ~uni
    out['miss_at_gate1_share'] = share(~acad, miss)
    # ghost seats: full-time institution pupils
    ft = d['ft']
    out['ft_share_cohort'] = float(ft.mean())
    out['ft_share_of_academic'] = share(ft, acad)
    out['ft_mean_wealth_rank'] = float(d['wr'][ft].mean()) if ft.any() else np.nan
    out['ft_share_top10_wealth'] = share(d['wr'] >= .9, ft)
    out['one2one_affordable_share'] = float((ONE2ONE_YR < 0.5 * d['income']).mean())
    return out


def summarize(rows):
    keys = [k for k in rows[0] if k not in ('draw', 'seed', 'NOISE')]
    summ = {}
    for k in keys:
        v = np.array([r[k] for r in rows], float); v = v[np.isfinite(v)]
        summ[k] = dict(median=float(np.median(v)), p05=float(np.quantile(v, .05)),
                       p95=float(np.quantile(v, .95)), n=int(v.size))
    noise = np.array([r['NOISE'] for r in rows], float)
    cuts = np.quantile(noise, [1 / 3, 2 / 3])
    by_noise = {}
    for t, m in enumerate([noise < cuts[0], (noise >= cuts[0]) & (noise < cuts[1]), noise >= cuts[1]]):
        sel = [r for r, k in zip(rows, m) if k]
        by_noise[f'third{t}'] = dict(
            noise_range=[float(noise[m].min()), float(noise[m].max())], n=len(sel),
            offacad_local=float(np.median([r['offacad_local'] for r in sel])),
            noise_lost_share_of_able_local=float(np.median([r['noise_lost_share_of_able_local'] for r in sel])),
            uni_local=float(np.median([r['uni_local'] for r in sel])))
    return dict(n_settings=len(rows), format='median, p05, p95 across accepted settings', stats=summ,
                by_NOISE_thirds=by_noise)


if __name__ == '__main__':
    acc = [int(r['draw']) for r in csv.DictReader((HERE / 'rev26_results_0_20480.csv').open())
           if r['rev26_accepted4'] == '1' and float(r['local_demand']) < 0.90]
    with ProcessPoolExecutor(8) as pool:
        rows = list(pool.map(one, acc, chunksize=8))
    with (HERE / 'sorting_losses_rev26.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
    (HERE / 'sorting_losses_rev26_summary.json').write_text(json.dumps(summarize(rows), indent=1))
    print('done', len(rows))
