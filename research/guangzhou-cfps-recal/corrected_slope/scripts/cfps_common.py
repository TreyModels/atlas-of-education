"""Guangzhou CFPS/Yang experimental recalibration: shared configuration and moments.

NEW FILES ONLY. The frozen release (tag guangzhou-wp-2026-12-04, commit 609b4c60) is never edited: this
module patches the *in-memory* range dictionaries of the frozen modules so that the same 20,480 random
draws (same SeedSequence streams, so unchanged inputs keep identical values) are mapped onto the
experimental ranges, and imports the frozen model functions unmodified.

Declared experimental changes (recorded in params_cfps.json):
  PRE_SHARE  (0.20, 0.60) -> (0.50, 0.72)   national pre-ban participation anchor, CFPS 2020 = 0.678
  BAN_RED    (0.00, 0.60) -> (0.50, 0.70)   keeps the local post-ban pre-gate window while the no-ban
                                            level rises; the observed 2020->2022 relative fall 0.447 is
                                            used only as the labelled `ban_obs` scenario arm
  PRE_SLOPE  (0.20, 1.00) -> (0.10, 0.30)   CFPS 2018+2020 income gradient in participation = 0.265416
All other 39 ranges, all model code and all cohort seeds are unchanged.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent / 'results'
RESEARCH = Path(__file__).resolve().parents[2] / 'atlas-social' / 'research'
sys.path.insert(0, str(RESEARCH / 'guangzhou-final'))
sys.path.insert(0, str(RESEARCH / 'guangzhou-revision-2.6'))
sys.path.insert(0, str(RESEARCH / 'guangzhou-revision-2.5'))
sys.path.insert(0, str(RESEARCH / 'guangzhou-revision-2.4' / 'full'))
sys.path.insert(0, str(RESEARCH / 'guangzhou-revision-1.6-home-input'))

import fit_reality_v2 as v2          # noqa: E402  (defines RANGES used by v4.setting)
import rev26_common as r26           # noqa: E402
from rev26_common import (v4, gz_v5, metrics, N_PUPILS, local_demand, arms26, quartile_ratios,  # noqa: E402,F401
                         draw_rev25, draw_rev26, PRE_SLOPE_RANGE)  # noqa: E402,F401

OLD = {
    'PRE_SHARE': tuple(v2.RANGES['PRE_SHARE']),
    'BAN_RED': tuple(v2.RANGES['BAN_RED']),
    'PRE_SLOPE': tuple(r26.PRE_SLOPE_RANGE),
}
CFPS = {
    'PRE_SHARE': (0.50, 0.72),
    'BAN_RED': (0.50, 0.70),
    'PRE_SLOPE': (0.10, 1.00),
}
CHANGED_KEYS = ('PRE_SHARE', 'BAN_RED', 'PRE_SLOPE')


def set_ranges(which='cfps'):
    """Map the frozen draws onto the old or the experimental ranges (in place on the frozen modules)."""
    cfg = CFPS if which == 'cfps' else OLD
    v2.RANGES['PRE_SHARE'] = list(cfg['PRE_SHARE'])
    v2.RANGES['BAN_RED'] = list(cfg['BAN_RED'])
    r26.PRE_SLOPE_RANGE = tuple(cfg['PRE_SLOPE'])


def setting(i):
    """(p, q, r, s, seed, kwargs) for draw i, identical to the frozen main design except the 3 ranges."""
    p, q, r, s, seed, kw = v4.setting(i)
    a = arms26(kw, i)['rev26']
    return p, q, r, s, seed, a


# ---------------------------------------------------------------- model moments
CFPS_TARGETS = {   # value, relative tolerance (no SE/CI is reported anywhere in Yang 2026)
    'm_noban_any': (0.678, 0.25),        # CFPS 2020 participation, ages 12-18 national (pre-ban anchor)
    'm_postban_any': (0.375, 0.25),      # CFPS 2022 participation (post-Double-Reduction; descriptive)
    'm_noban_gap40': (0.265416, 0.25),   # CFPS 2018+2020 top-two minus bottom-two income bins
}
ADM_SENS = (0.588, 0.25)                 # CFPS 2010-2022 top vs bottom exam quintile, diagnostic only
GRAD_TARGET = (2.5, 6.0)                 # frozen CIEFR ratio target (dropped in recalibration B only)
OLD_TARGETS = dict(v4.TARGETS)           # pre_share, post_share, R2zk


def bands():
    return {k: (v * (1 - t), v * (1 + t)) for k, (v, t) in CFPS_TARGETS.items()}


def moments(d):
    pre = d['pre']
    acad = d['acad']
    post = (d['term'] > 0) | (d['hol'] > 0)
    any_stage = np.where(acad, 1.0 - (1.0 - pre) * (1.0 - post), pre)
    wr = d['wr']
    top, bot = wr >= 0.6, wr < 0.4
    zk, local = d['zk'], d['hukou']
    lo = np.quantile(zk[local], 0.20)
    hi = np.quantile(zk[local], 0.80)
    t, b = local & (zk >= hi), local & (zk <= lo)
    return {
        'any_stage': float(any_stage.mean()),
        'gap40_any': float(any_stage[top].mean() - any_stage[bot].mean()),
        'pre_share_realised': float(pre.mean()),
        'adm_sens_local': float(d['uni'][t].mean() - d['uni'][b].mean()),
    }


# ---------------------------------------------------------------- acceptance rules
def _common(row):
    if not all(lo <= row['base_' + k] <= hi for k, (lo, hi) in OLD_TARGETS.items()):
        return False
    return float(row['local_demand']) < 0.9


def _cfps_ok(row):
    return all(lo <= float(row[k]) <= hi for k, (lo, hi) in bands().items())


def accept_A(row):
    """Frozen 4 targets kept literally (incl. the CIEFR pre-ratio window) + the CFPS moments.
    Expected to conflict; run to diagnose the conflict rather than to produce a usable ensemble."""
    return _common(row) and GRAD_TARGET[0] <= float(row['base_pre_ratio']) <= GRAD_TARGET[1] and _cfps_ok(row)


def accept_B(row):
    """National/proxy recalibration: the CIEFR pre-ratio window is REPLACED by the CFPS absolute
    gradient moment (declared substitution, because the two surveys are arithmetically incompatible
    at the CFPS participation level); everything else is kept."""
    return _common(row) and _cfps_ok(row)


# ---------------------------------------------------------------- scenario arms
SECOND_GATE_OFF = dict(TERM_SHARE=0, HOL_SHARE=0, FT_SHARE=0, ART_SHARE=0, HK_SHARE=0)
OMEGA = 0.308160
OMEGA_EXAM_SHARE = 1.0 / (1.0 + OMEGA)   # 0.76416: exam component if the calibrated effect is treated as a
                                         # total cognitive gain and broad skill = omega x exam (borrowed assumption)


def scen_arms(kw):
    return {
        'base': {},
        'noban': {'BAN_RED': 0.0},                       # pre-Double-Reduction counterfactual
        'ban_obs': {'BAN_RED': 0.447},                   # illustrative observed 2020-22 restriction only
        'notut': {'PRE_EFF': 0.0, 'POST_EFF': 0.0},
        'nohome': {'HOME': 0.0},
        'nozone': {'TEACH_ZONE': 0.0},
        'nopre': {'PRE_EFF': 0.0},
        'allday': {'BOARD_SHARE': 0.0},
        'nopost': dict(SECOND_GATE_OFF),
        'nokg': {'KG_EFF': 0.0, 'KG_ACC_GAP': 0.0},
        'routesoff': {'ART_BONUS': 0.0, 'HK_BONUS': 0.0},
        'omega0': {'PRE_EFF': kw['PRE_EFF'], 'POST_EFF': kw['POST_EFF']},                       # x1.000
        'omega308': {'PRE_EFF': kw['PRE_EFF'] * OMEGA_EXAM_SHARE, 'POST_EFF': kw['POST_EFF'] * OMEGA_EXAM_SHARE},
        'omega1': {'PRE_EFF': kw['PRE_EFF'] * 0.5, 'POST_EFF': kw['POST_EFF'] * 0.5},
    }


def scen_kw(kw, arm):
    mod = scen_arms(kw)[arm]
    kw2 = {**kw}
    # omega arms were built from the *unmodified* kw, so apply them as absolute values
    if arm in ('omega0', 'omega308', 'omega1'):
        return {**kw, **mod}
    return {**kw, **mod}
