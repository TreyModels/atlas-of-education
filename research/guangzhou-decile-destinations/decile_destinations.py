"""Where do able pupils from the poorest and richest tenth end up? (frozen Revision 2.6 model, 342 settings)

Reads model outputs only; adds no mechanism and changes no input. For each retained setting it runs the frozen base
arm once (same seed and inputs as sorting_losses_rev26.py) and records, for able LOCAL pupils (top 10% of starting
ability across the whole cohort) in the poorest and richest tenth of local family wealth, the share who:

  voc      are not on the academic track after the zhongkao (vocational or shut out)
  elite    enter an elite demonstration senior high
  top10    reach a selective university place (top tenth of the cohort on the gaokao; the paper's headline)
  t10_20   are academic and rank in the next tenth of the cohort on the gaokao (10th-20th percentile from the top)
  t20_40   rank 20th-40th percentile from the top
  below40  are academic but rank below the top 40%

Gaokao ranks use the effective score (skill at 18, exam-day luck and route bonuses) across the whole cohort, with
pupils off the academic track counted as not sitting it. The bands are model percentiles, only loosely comparable
to real university tiers (selective / ordinary undergraduate / short-cycle).
Also records cum<t>_<group>: the share ranking in the top t of the cohort, t = 2.5% to 60% (figure_rungs.py).
Writes decile_destinations.csv and decile_destinations_summary.json next to this file.
"""
import csv, json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
R26 = HERE.parent / 'guangzhou-revision-2.6'
MODEL = HERE.parent / 'guangzhou-revision-1.6-home-input'
sys.path.insert(0, str(MODEL)); sys.path.insert(0, str(R26))
import gz_v5, sweep  # noqa: E402
from fit_reality_v4 import setting  # noqa: E402
from rev26_common import arms26  # noqa: E402


GRID = np.round(np.arange(0.025, 0.6001, 0.025), 3)


def share(mask, within):
    return float(mask[within].mean()) if within.any() else np.nan


def one(i):
    p, q, r, s, seed, kw = setting(i)
    kw = arms26(kw, i)['rev26']
    d = gz_v5.run(n=sweep.N, seed=seed, **kw)
    tal, loc, w = d['tal'], d['hukou'], d['logw']
    acad, uni = d['acad'], d['uni']
    able = tal >= np.quantile(tal, .9)
    q10, q90 = np.quantile(w[loc], [.1, .9])
    q40, q60 = np.quantile(w[loc], [.4, .6])
    score = np.where(acad, d['gk_eff'], -np.inf)
    n = score.size
    order = np.argsort(-score, kind='stable'); rank = np.empty(n); rank[order] = (np.arange(n) + .5) / n  # 0 = best
    out = dict(draw=i)
    for g, m in dict(poor10=able & loc & (w <= q10), rich10=able & loc & (w >= q90),
                     poor40=able & loc & (w <= q40), rich40=able & loc & (w >= q60)).items():
        out[f'n_{g}'] = int(m.sum())
        out[f'voc_{g}'] = share(~acad, m)
        out[f'elite_{g}'] = share(d['elite'], m)
        out[f'top10_{g}'] = share(uni, m)
        out[f't10_20_{g}'] = share(acad & ~uni & (rank < .2), m)
        out[f't20_40_{g}'] = share(acad & ~uni & (rank >= .2) & (rank < .4), m)
        out[f'below40_{g}'] = share(acad & ~uni & (rank >= .4), m)
        for t in GRID:  # cumulative: share ranking in the top t of the cohort on the gaokao (for the rung figure)
            out[f'cum{t:.3f}_{g}'] = share(acad & (rank < t), m)
    return out


if __name__ == '__main__':
    acc = [int(r['draw']) for r in csv.DictReader((R26 / 'rev26_results_0_20480.csv').open())
           if r['rev26_accepted4'] == '1' and float(r['local_demand']) < 0.90]
    with ProcessPoolExecutor(8) as pool:
        rows = list(pool.map(one, acc, chunksize=4))
    with (HERE / 'decile_destinations.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
    summ = {}
    for k in rows[0]:
        if k == 'draw': continue
        v = np.array([r[k] for r in rows], float); v = v[np.isfinite(v)]
        summ[k] = dict(median=float(np.median(v)), p05=float(np.quantile(v, .05)), p95=float(np.quantile(v, .95)))
    (HERE / 'decile_destinations_summary.json').write_text(json.dumps(dict(n_settings=len(rows), stats=summ), indent=1))
    print('settings', len(rows))
