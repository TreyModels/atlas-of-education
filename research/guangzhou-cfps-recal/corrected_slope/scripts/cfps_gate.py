"""Gate for the experimental recalibration: the patched-range machinery must reproduce the FROZEN main
settings exactly when the old ranges are restored, and must map the same random draws onto the new ranges.

Usage: python3 cfps_gate.py
Writes cfps_gate.txt. Exit 0 iff PASS.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
import cfps_common as C  # noqa: E402

sys.path.insert(0, str(C.RESEARCH / 'guangzhou-final'))
from final_common import main_setting, kept_ids  # noqa: E402

N = 40


def main():
    ids = kept_ids()[:N]
    lines = []
    C.set_ranges('old')
    mism = 0
    for i in ids:
        _, _, _, _, seed, kw = C.setting(i)
        seed0, kw0 = main_setting(i)
        if seed != seed0 or kw != kw0:
            mism += 1
    gate1 = 'PASS' if mism == 0 else 'FAIL'
    lines.append(f'gate 1 old ranges reproduce frozen main_setting: {N - mism}/{N} {gate1}')

    # gate 2: the experimental ranges must keep the same underlying uniform draw for the 3 changed inputs
    C.set_ranges('old')
    old_vals = {}
    for i in ids:
        p, q, r, s, seed, kw = C.setting(i)
        old_vals[i] = {'PRE_SHARE': p['PRE_SHARE'], 'BAN_RED': p['BAN_RED'], 'PRE_SLOPE': kw['PRE_SLOPE']}
    C.set_ranges('cfps')
    bad = 0
    for i in ids:
        p, q, r, s, seed, kw = C.setting(i)
        for k, v in (('PRE_SHARE', p['PRE_SHARE']), ('BAN_RED', p['BAN_RED']), ('PRE_SLOPE', kw['PRE_SLOPE'])):
            lo_o, hi_o = C.OLD[k]
            lo_n, hi_n = C.CFPS[k]
            u_old = (old_vals[i][k] - lo_o) / (hi_o - lo_o)
            u_new = (v - lo_n) / (hi_n - lo_n)
            if abs(u_old - u_new) > 1e-12:
                bad += 1
    gate2 = 'PASS' if bad == 0 else 'FAIL'
    lines.append(f'gate 2 same uniform draw mapped onto new ranges: {len(ids) * 3 - bad}/{len(ids) * 3} {gate2}')
    lines.append('ranges old: ' + json.dumps(C.OLD))
    lines.append('ranges new: ' + json.dumps(C.CFPS))
    lines.append('RESULT: ' + ('PASS' if mism == 0 and bad == 0 else 'FAIL'))
    txt = '\n'.join(lines) + '\n'
    (HERE / 'cfps_gate.txt').write_text(txt)
    print(txt)
    return 0 if mism == 0 and bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
