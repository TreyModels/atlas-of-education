"""v2 version of final_priors (no model runs): re-weight the kept v2 settings under triangular and edge priors on
every input's v2 range, using the frozen functions. Input values are rebuilt from V.setting (the v2 sweep stores
only part of them). Needs results/final_arms.csv from the v2 battery. Writes results/final_priors.json.
"""
import importlib.util
import json

from final_common import HERE, V, kept_ids, _V2  # noqa: F401  (v2 shim)
import sobol_v2 as SB

_spec = importlib.util.spec_from_file_location('final_priors_v1', _V2.parent / 'guangzhou-final' / 'final_priors.py')
FP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FP)
FP.RANGES = SB.ranges('v2')
FP.NAMES = list(FP.RANGES)

if __name__ == '__main__':
    import csv
    arms = {int(r['draw']): r for r in csv.DictReader((HERE / 'final_arms.csv').open())}
    rows = []
    for i in sorted(kept_ids()):
        if i not in arms:
            continue
        p, q, r, s, seed, kw0 = V.C.setting(i)
        _, _, _, _, _, kw = V.setting(i)
        vals = {**p, **q, **r, **s, **SB.draw_rev25(i), **SB.draw_rev26(i), 'PRE_SLOPE': kw['PRE_SLOPE'],
                'HOME_WSHARE': kw['HOME_WSHARE'], 'BOARD_SEL': kw['BOARD_SEL']}
        rows.append({'draw': str(i), **{'in_' + k: vals[k] for k in FP.NAMES}})
    out = {'n': len(rows), 'inputs': len(FP.NAMES), 'source': 'v2 kept settings (filter B)',
           'narrowing_definition': 'base_T - arm_T (positive = removing the source narrows the able gap)',
           'priors': {'uniform': FP.summarise(rows, arms, lambda x, a, b: 1.0),
                      'triangular': FP.summarise(rows, arms, FP.tri_ratio),
                      'edge_beta_0.5_0.5': FP.summarise(rows, arms, FP.edge_ratio)}}
    (HERE / 'final_priors.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))
