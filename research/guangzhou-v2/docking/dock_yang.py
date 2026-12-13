"""Docking, Yang side: run Yang (2026)'s policy simulation unmodified on his published parameters (GPU, CuPy).

The supplement script runs extra tax searches and a notification call after its main block, outside any
`if __name__` guard. This driver executes only the script text before `if __name__ == "__main__":` (all model
definitions and published parameters, unchanged) and then runs his three main scenarios with the exact arguments
of his own main block: baseline, ban_private, ban_blackmarket (phi=3.5, a_j=[1.0, 0.8, 0.6]).

Shared docking outputs (computed here from his household-level results, final converged generation):
  participation   share with tutoring p > 0
  part_gap40      participation, top 40% minus bottom 40% of parent human capital (his income = w * h_parent)
  elite_gap40     P(child reaches top education tier j = 2), top 40% minus bottom 40%
  elite_gap40_eqprep  same within the top tenth of child pre-exam human capital (closest to our equal-ability gap)
Usage: python dock_yang.py  -> docking/results/yang_*.csv, yang_dock.json
"""
import json
import os
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE / 'yang_src' / 'sup' / 'policy_simulation_submission.py'
OUT = HERE / 'results'
OUT.mkdir(exist_ok=True)

text = SRC.read_text()
cut = text.index('if __name__ == "__main__":')
ns = {'__file__': str(SRC), '__name__': 'yang_policy'}
exec(compile(text[:cut], str(SRC), 'exec'), ns)
run = ns['run_scenario']

SCEN = {
    'baseline': dict(scenario_name='baseline', seed=20251001, use_wage_shock=True),
    'ban_private': dict(scenario_name='ban_private', seed=20251001, use_wage_shock=True),
    'ban_blackmarket': dict(scenario_name='ban_blackmarket', seed=20251001, use_wage_shock=True,
                            phi=np.float32(3.5), a_j=[1.0, 0.8, 0.6]),
}


def shared(df):
    hp = df['hp_parent'].to_numpy(float)
    lo, hi = np.quantile(hp, [.4, .6])
    poor, rich = hp <= lo, hp >= hi
    part = (df['p'].to_numpy(float) > 0)
    elite = (df['j_child'].to_numpy() == 2)
    prep = df['h_prep_child'].to_numpy(float)
    top = prep >= np.quantile(prep, .9)
    return {'n': int(len(df)), 'participation': float(part.mean()),
            'part_gap40': float(part[rich].mean() - part[poor].mean()),
            'elite_share': float(elite.mean()),
            'elite_gap40_pp': float(100 * (elite[rich].mean() - elite[poor].mean())),
            'elite_gap40_eqprep_pp': float(100 * (elite[top & rich].mean() - elite[top & poor].mean()))
            if (top & rich).any() and (top & poor).any() else None,
            'mean_p': float(df['p'].mean())}


if __name__ == '__main__':
    res = {}
    for name, kw in SCEN.items():
        df = run(**kw, verbose=False)
        df.to_csv(OUT / f'yang_{name}.csv', index=False)
        res[name] = shared(df)
        print(name, res[name], flush=True)
    res['_numpy'] = np.__version__
    res['_cupy'] = ns['cp'].__version__
    (OUT / 'yang_dock.json').write_text(json.dumps(res, indent=1) + '\n')
