"""v2 shim for the frozen robustness battery (guangzhou-final). The battery scripts in this folder are byte-for-byte
copies of the frozen ones (see COPIED.txt); importing `final_common` here gives them the v2 design instead of v1:

  main_setting(i) -> the v2 setting (CFPS ranges, corrected PRE_SLOPE, HOME_WSHARE, BOARD_SEL), same cohort seed
  gz_v5           -> gz_v6 (v2 model; identical to gz_v5 when the two v2 switches are at v1 values)
  kept_rows()     -> the v2 primary ensemble (filter B) from outputs/v2_sweep_0_20480.csv, with each row's v2 sweep
                     metrics exposed under the 'rev26_*' names the frozen gates read, so every gate now checks that the
                     battery reproduces the v2 sweep exactly
  HERE            -> battery/results (outputs); R (inputs such as the real campus plans) is unchanged

Everything else (arms, extension_values, SECOND_GATE_OFF, extra_seed, ...) is the frozen code.
"""
import csv
import importlib.util
import sys
from pathlib import Path

_BAT = Path(__file__).resolve().parent
_V2 = _BAT.parent
_FROZEN = _V2.parent / 'guangzhou-final' / 'final_common.py'

sys.path.insert(0, str(_V2 / 'scripts'))
import v2_common as V  # noqa: E402

_spec = importlib.util.spec_from_file_location('final_common_v1', _FROZEN)
_fc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_fc)
globals().update({k: v for k, v in vars(_fc).items() if not k.startswith('__')})

HERE = _BAT / 'results'
HERE.mkdir(exist_ok=True)
gz_v5 = V.gz_v6
SWEEP = V.OUT / 'v2_sweep_0_20480.csv'
ENSEMBLE = 'B'


def kept_rows():
    rows = []
    for r in csv.DictReader(SWEEP.open()):
        if r.get('error') or r.get('acc_' + ENSEMBLE) != '1':
            continue
        r = dict(r)
        for k in ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk', 'support'):
            if 'base_' + k in r:
                r['rev26_' + k] = r['base_' + k]
        r['rev26_accepted4'] = '1'
        rows.append(r)
    return rows


def kept_ids():
    return [int(r['draw']) for r in kept_rows()]


def main_setting(i):
    *_, seed, kw = V.setting(i)
    return seed, kw
