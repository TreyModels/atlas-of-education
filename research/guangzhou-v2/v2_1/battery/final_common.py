"""v2.1 shim for the battery. The battery scripts in this folder are verbatim copies of battery/ (COPIED.txt).
Importing `final_common` here gives them the v2.1 model: every model call goes through gz_v61 with families
choosing pre-gate tutoring (amendment 1), using each setting's calibrated p0 and track values from the main run.

Tech from env V21_TECH (Y or O). Regime per call, from the battery's own switches:
  PRE_EFF == 0  -> 'ban'   (pre-gate tutoring switched off: no family can buy)
  BAN_RED == 0  -> 'noban' (no enforcement)
  otherwise     -> 'bm'    (current policy, black market)
Tech Y: PRE_EFF multipliers (ceiling x2, break-even k) scale Yang's effect by PRE_EFF / setting's PRE_EFF.
Settings are identified by HOME_WSHARE (unique per draw, untouched by every battery switch). Calls that match no
kept setting (Sobol points) use the ensemble median p0 and track values for the tech, declared.
Gates that compare with the v2 sweep (gate_ok) do not apply to v2.1 and are reported only.
"""
import importlib.util
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

_HERE = Path(__file__).resolve().parent
_V21 = _HERE.parent
_spec21 = importlib.util.spec_from_file_location('final_common_v2', _V21.parent / 'battery' / 'final_common.py')
_fcv2 = importlib.util.module_from_spec(_spec21)
_spec21.loader.exec_module(_fcv2)
globals().update({k: v for k, v in vars(_fcv2).items() if not k.startswith("_")})
sys.path.insert(0, str(_V21))
import gz_v61  # noqa: E402
import yang_choice as _yc  # noqa: E402

TECH = os.environ.get('V21_TECH', 'Y')
MAIN = Path(os.environ.get('V21_MAIN', str(_V21 / 'results' / 'v21a1_runs_t0.2_u1.csv')))
HERE = _HERE / f'results_{TECH}'
HERE.mkdir(exist_ok=True)

_m = pd.read_csv(MAIN)
_m = _m[(_m.tech == TECH)].drop_duplicates('draw')
_TAB = {}
_pre = []
for r in _m.itertuples():
    _, kw0 = _fcv2.main_setting(int(r.draw))
    _TAB[round(float(kw0['HOME_WSHARE']), 12)] = (float(r.p0), [1.0 + _yc.delta_j[0], float(r.V_acad), float(r.V_elite)],
                                                  float(kw0['PRE_EFF']))
    _pre.append(float(kw0['PRE_EFF']))
_FALLBACK = (float(_m.p0.median()), [1.0 + _yc.delta_j[0], float(_m.V_acad.median()), float(_m.V_elite.median())],
             float(np.median(_pre)))
_LIMIT = int(os.environ.get('V21_LIMIT', '0'))


def run(n, seed, **kw):
    p0, vt, pre0 = _TAB.get(round(float(kw.get('HOME_WSHARE', -1)), 12), _FALLBACK)
    if kw.get('PRE_EFF', 1.0) == 0.0:
        regime = 'ban'
    elif kw.get('BAN_RED', 1.0) == 0.0:
        regime = 'noban'
    else:
        regime = 'bm'
    Y = {'tech': TECH, 'regime': regime, 'phi': 3.5, 'p0': p0, 'v_track': vt, 'u_mult': 1.0, 'max_iter': 40,
         'gpu': os.environ.get('V21_GPU', '1') == '1',
         'eff_scale': (kw['PRE_EFF'] / pre0) if (TECH == 'Y' and regime != 'ban') else 1.0}
    return gz_v61.run(n=n, seed=seed, **{**kw, 'YANG': Y})


gz_v5 = SimpleNamespace(run=run)
V.gz_v6 = gz_v5          # V.run(seed, **kw) -> gz_v6.run(n=N_PUPILS, ...) -> v2.1

_kept_rows_v2 = kept_rows


def kept_rows():
    rows = _kept_rows_v2()
    return rows[:_LIMIT] if _LIMIT else rows


def kept_ids():
    return [int(r['draw']) for r in kept_rows()]
