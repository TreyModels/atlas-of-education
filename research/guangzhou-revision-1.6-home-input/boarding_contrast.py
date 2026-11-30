"""Boarding contrast: full continuing home input (HOME_HS=1) with boarders cut off from it
(BOARD_HOME=0) versus everyone getting it as day pupils (BOARD_SHARE=0). Published 32 inputs and seeds."""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import gz_v5, sweep

def one(i):
    design, cohort = np.random.SeedSequence([sweep.SEED, i]).spawn(2)
    rng = np.random.default_rng(design)
    p = {k: rng.uniform(*b) for k, b in sweep.RANGES.items()}; p['HS_TEACH_SD'] = p['TEACH_SD']
    seed = int(cohort.generate_state(1)[0]); res = {}
    for tag, kw in (('rev14', dict(HOME_HS=0.0)), ('boarding', dict(HOME_HS=1.0, BOARD_HOME=0.0)),
                    ('all_day', dict(HOME_HS=1.0, BOARD_SHARE=0.0))):
        d = gz_v5.run(n=sweep.N, seed=seed, **p, **kw); f = sweep.floor_rates(d)
        res[tag] = (sweep.rates(d, d['uni'], 'zk'), f['floor10_poor40'], f['floor10_rich40'])
    return res

if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool: R = list(pool.map(one, range(1024), chunksize=8))
    out = {}
    for tag in ('rev14', 'boarding', 'all_day'):
        a = np.array([r[tag] for r in R])
        q = lambda x: np.quantile(x, [.5, .05, .95]).tolist()
        out[tag] = dict(S_median=float(np.median(a[:, 0])), S_below_1=float((a[:, 0] < 1).mean()),
                        poor40=float(np.median(a[:, 1])), rich40=float(np.median(a[:, 2])),
                        S_q=q(a[:, 0]), poor40_q=q(a[:, 1]), rich40_q=q(a[:, 2]))
    gap = lambda t: np.array([r[t][2] - r[t][1] for r in R])
    out['gap_change_all_day_minus_boarding_pp'] = dict(zip(['p05', 'median', 'p95'],
        (100 * np.quantile(gap('all_day') - gap('boarding'), [.05, .5, .95])).round(2).tolist()))
    Path('boarding_contrast.json').write_text(json.dumps(out, indent=1) + '\n'); print(json.dumps(out, indent=1))
