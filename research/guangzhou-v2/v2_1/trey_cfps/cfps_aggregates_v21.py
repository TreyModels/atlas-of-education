#!/usr/bin/env python3
"""CFPS 2020 / 2022 aggregates for Guangzhou model v2.1. FOR TREY TO RUN LOCALLY. No agent runs this.

Prints ONLY aggregates (weighted medians, shares, counts). Every cell with fewer than 30 observations is suppressed.
No individual or household record is printed or written. Output: a Markdown summary on screen and a JSON file of the
same aggregates (default: ./cfps_v21_aggregates.json) that you can attach to the Atlas Bridge.

Definitions follow Yang (2026)'s own scripts (data_processing_submission.py, calibration_estimation_submission.R):
  merge      person + childproxy (dedupe pid), fid from famconf, famecon on fid; fid20 renamed to fid
  income     fincome1 (household net income), fwage_1 (household wage income); nominal yuan of the survey year
  eq size    OECD-modified 1 + 0.5 extra adults + 0.3 children under 16, from famconf ages as Yang computes it
  tutoring   any = tutoring spending wd503r > 0 OR class tutoring wt1 == 1 (codes 8,9,96-99,-8,-1 missing; 2 -> 0)
  sample     ages 12-18, household net income > 0
  gradient   5 equal-width bins of equivalised net income (1-99 % trimmed), top two minus bottom two, weights rswt
Samples: national; Guangdong (provcd 44); Guangdong urban. Guangzhou itself is not identified in public CFPS.

Usage:  python3 cfps_aggregates_v21.py --data ~/Downloads/CFPS [--out cfps_v21_aggregates.json]
Needs pandas and numpy. Reads .dta files found under --data whose names start cfps2020/cfps2022 + famconf, famecon,
person, childproxy. If a file is missing or encrypted the script says so and skips that year.
"""
import argparse
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

MIN_N = 30
MISSING_CODES = [-10, -9, -8, -2, -1, 8, 9, 96, 97, 98, 99]   # applied only to the yes/no tutoring item, as Yang does
VARS = {
    2020: dict(w_hh='fswt_natcs20n', w_ind='rswt_natcs20n', prov='provcd20', urban='urban20', fsize='familysize20',
               edu='cfps2020edu', sch='cfps2020sch'),
    2022: dict(w_hh='fswt_natcs22n', w_ind='rswt_natcs22n', prov='provcd22', urban='urban22', fsize='familysize22',
               edu='cfps2022edu', sch='cfps2022sch'),
}


def find(data, year, part):
    hits = [f for f in glob.glob(os.path.join(os.path.expanduser(data), '**', '*.dta'), recursive=True)
            if os.path.basename(f).lower().startswith(f'cfps{year}{part}')]
    return sorted(hits)[0] if hits else None


def load(path, want):
    try:
        with pd.read_stata(path, iterator=True, convert_categoricals=False) as rdr:
            cols = list(rdr.variable_labels().keys())
        use = [c for c in cols if c in want]
        df = pd.read_stata(path, columns=use, convert_categoricals=False)
    except Exception as e:  # encrypted or unreadable
        print(f'  could not read {os.path.basename(path)}: {type(e).__name__}: {str(e)[:120]}')
        return None
    if 'fid20' in df.columns and 'fid' not in df.columns:
        df = df.rename(columns={'fid20': 'fid'})
    for k in ('pid', 'fid', 'pid_a_f', 'pid_a_m'):
        if k in df.columns:
            df[k] = pd.to_numeric(df[k], errors='coerce')
    return df


def wmed(x, w):
    x, w = np.asarray(x, float), np.asarray(w, float)
    m = np.isfinite(x) & np.isfinite(w) & (w > 0)
    if m.sum() < MIN_N:
        return None
    x, w = x[m], w[m]
    o = np.argsort(x)
    cw = np.cumsum(w[o]) / w.sum()
    return float(x[o][cw >= 0.5][0])


def wmean(x, w):
    x, w = np.asarray(x, float), np.asarray(w, float)
    m = np.isfinite(x) & np.isfinite(w) & (w > 0)
    if m.sum() < MIN_N:
        return None
    return float(np.sum(x[m] * w[m]) / np.sum(w[m]))


def umean(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return float(x.mean()) if x.size >= MIN_N else None


def to01(s):
    s = pd.to_numeric(s, errors='coerce')
    s = s.where(~s.isin(MISSING_CODES)).replace({2: 0})
    return s.where(s.isin([0, 1]))


def eq_size(fc, year):
    g = fc.copy()
    if 'age' in g.columns:
        age = pd.to_numeric(g['age'], errors='coerce')
    elif 'birthy' in g.columns:
        age = year - pd.to_numeric(g['birthy'], errors='coerce')
    else:
        age = pd.Series(np.nan, index=g.index)
    g['_child'] = (age.lt(16) & age.notna()).astype(int)
    g['_adult'] = 1 - g['_child']
    hh = g.groupby('fid', as_index=False)[['_adult', '_child']].sum()
    first = (hh['_adult'] > 0).astype(int)
    hh['eq_size'] = first + 0.5 * (hh['_adult'] - first).clip(lower=0) + 0.3 * hh['_child']
    branch = 'age' if 'age' in g.columns else ('birthy' if 'birthy' in g.columns else 'NONE (all members adult, as in Yang)')
    return hh[['fid', 'eq_size']], branch


def gradient(inc, tut, w):
    d = pd.DataFrame({'inc': inc, 'tut': tut, 'w': w}).dropna()
    if len(d) < 5 * MIN_N:
        return None, None
    lo, hi = d['inc'].quantile([.01, .99])
    d = d[(d['inc'] >= lo) & (d['inc'] <= hi)]
    d['g'] = pd.cut(d['inc'], np.linspace(lo, hi, 6), include_lowest=True, labels=False)
    rates, ns = [], []
    for k in range(5):
        s = d[d['g'] == k]
        ns.append(int(len(s)))
        rates.append(float(np.average(s['tut'], weights=s['w'])) if len(s) >= MIN_N else None)
    if None in (rates[0], rates[1], rates[3], rates[4]):
        return None, ns
    return (rates[3] + rates[4]) / 2 - (rates[0] + rates[1]) / 2, ns


def parent_tier(code):
    c = pd.to_numeric(code, errors='coerce')
    return np.where(c.between(1, 4), 0, np.where(c == 5, 1, np.where(c.between(6, 8), 2, np.nan)))


def one_year(data, year):
    V = VARS[year]
    paths = {p: find(data, year, p) for p in ('famconf', 'famecon', 'person', 'childproxy')}
    print(f'\n== CFPS {year}')
    for p, f in paths.items():
        print(f'  {p}: {os.path.basename(f) if f else "NOT FOUND"}')
    if not all(paths.values()):
        return {'error': 'files missing', 'files': {k: (os.path.basename(v) if v else None) for k, v in paths.items()}}
    pers_want = {'pid', 'fid', 'fid20', 'age', V['prov'], V['urban'], V['w_ind'], V['edu'], V['sch'], 'pid_a_f', 'pid_a_m',
                 'wt1', 'wt2', 'qs601', 'wd503r', 'wd501b', 'wd5total'}
    fe = load(paths['famecon'], {'fid', 'fid20', 'fincome1', 'fwage_1', V['w_hh'], V['prov'], V['urban'], V['fsize'],
                                  'wd5total', 'wd503r', 'wd501b'})
    fc = load(paths['famconf'], {'pid', 'fid', 'fid20', 'age', 'birthy', 'pid_a_f', 'pid_a_m'})
    pe = load(paths['person'], pers_want)
    ch = load(paths['childproxy'], pers_want)
    if any(x is None for x in (fe, fc, pe, ch)):
        return {'error': 'a file could not be read (encrypted?)'}
    person = pd.concat([pe, ch], ignore_index=True).drop_duplicates('pid', keep='first')
    keys = ['pid', 'fid'] + [k for k in ('pid_a_f', 'pid_a_m') if k in fc.columns and k not in person.columns]
    person = person.drop(columns=['fid'], errors='ignore').merge(
        fc[keys].drop_duplicates('pid'), on='pid', how='left')
    eq, branch = eq_size(fc, year)
    fe = fe.drop_duplicates('fid').merge(eq, on='fid', how='left')
    df = person.merge(fe, on='fid', how='left', suffixes=('', '_hh'))
    # spending items may sit in the person/child file or the household file: use the person value, else the household one
    for c in ('wd503r', 'wd501b', 'wd5total', V['prov'], V['urban']):
        if c + '_hh' in df.columns:
            df[c] = df[c].combine_first(df[c + '_hh']) if c in df.columns else df[c + '_hh']
    out = {'files': {k: os.path.basename(v) for k, v in paths.items()}, 'eq_size_branch': branch,
           'note': 'nominal yuan of the survey year; medians weighted; cells with n < 30 suppressed (null)'}
    edu_by_pid = person.set_index('pid')[V['edu']] if V['edu'] in person.columns else None

    def samples(frame, prov, urb):
        P = pd.to_numeric(frame[prov], errors='coerce'); U = pd.to_numeric(frame[urb], errors='coerce')
        return {'national': pd.Series(True, index=frame.index), 'guangdong': P == 44, 'guangdong_urban': (P == 44) & (U == 1)}

    # A. households
    fe['inc'] = pd.to_numeric(fe.get('fincome1'), errors='coerce')
    fe['wage'] = pd.to_numeric(fe.get('fwage_1'), errors='coerce')
    fe['fsz'] = pd.to_numeric(fe.get(V['fsize']), errors='coerce')
    teen_fids = set(df.loc[pd.to_numeric(df['age'], errors='coerce').between(12, 18), 'fid'].dropna())
    A = {}
    for name, m in samples(fe, V['prov'], V['urban']).items():
        for grp, mm in (('all_households', m), ('households_with_child_12_18', m & fe['fid'].isin(teen_fids))):
            s = fe[mm]; w = pd.to_numeric(s[V['w_hh']], errors='coerce')
            A[f'{name}/{grp}'] = {
                'n': int(len(s)),
                'median_net_income_household': wmed(s['inc'], w),
                'median_wage_income_household': wmed(s['wage'], w),
                'median_net_income_per_capita': wmed(s['inc'] / s['fsz'], w),
                'median_net_income_equivalised': wmed(s['inc'] / s['eq_size'], w),
                'median_wage_income_equivalised': wmed(s['wage'] / s['eq_size'], w),
                'median_household_size': wmed(s['fsz'], w),
            }
    out['A_household_income'] = A
    # B. children 12-18
    age = pd.to_numeric(df['age'], errors='coerce')
    kid = df[age.between(12, 18) & (pd.to_numeric(df['inc'] if 'inc' in df else df.get('fincome1'), errors='coerce') > 0)].copy()
    kid['inc'] = pd.to_numeric(kid.get('fincome1'), errors='coerce')
    kid['inc_eq'] = kid['inc'] / kid['eq_size']
    spend = pd.to_numeric(kid.get('wd503r'), errors='coerce')
    cls = to01(kid['wt1']) if 'wt1' in kid else pd.Series(np.nan, index=kid.index)
    kid['tut'] = ((spend > 0) | (cls == 1)).astype(float)
    kid.loc[spend.isna() & cls.isna(), 'tut'] = np.nan
    kid['share'] = np.where(kid['tut'] == 1, spend / kid['inc_eq'], np.nan)
    w = pd.to_numeric(kid[V['w_ind']], errors='coerce')
    kid['w'] = np.where(np.isfinite(w) & (w > 0), w, 1.0)
    kid['age'] = pd.to_numeric(kid['age'], errors='coerce')
    if edu_by_pid is not None:
        ef = kid['pid_a_f'].map(edu_by_pid) if 'pid_a_f' in kid else np.nan
        em = kid['pid_a_m'].map(edu_by_pid) if 'pid_a_m' in kid else np.nan
        kid['ptier'] = np.fmax(parent_tier(ef), parent_tier(em))
    B = {}
    for name, m in samples(kid, V['prov'], V['urban']).items():
        for grp, mm in (('age_12_18', m), ('age_12_15', m & kid['age'].between(12, 15)), ('age_16_18', m & kid['age'].between(16, 18))):
            s = kid[mm]
            g, gn = gradient(s['inc_eq'], s['tut'], s['w']) if grp == 'age_12_18' else (None, None)
            sh = s['share'][np.isfinite(s['share'])]
            sh = sh[(sh >= sh.quantile(.01)) & (sh <= sh.quantile(.99))] if len(sh) >= MIN_N else sh.iloc[:0]
            rec = {'n': int(s['tut'].notna().sum()),
                   'participation_unweighted': umean(s['tut']),
                   'participation_weighted': wmean(s['tut'], s['w']),
                   'intensity_share_of_eq_income_takers_trimmed_mean': umean(sh),
                   'median_equivalised_net_income': wmed(s['inc_eq'], s['w'])}
            if grp == 'age_12_18':
                rec['income_gradient_top2_minus_bottom2'] = g
                rec['gradient_bin_counts'] = [x if x >= MIN_N else None for x in (gn or [])]
                d = s[['inc_eq', 'tut', 'w']].dropna()
                if len(d) >= 5 * MIN_N:   # our model's definition: top 40 % minus bottom 40 % of income rank
                    lo, hi = d['inc_eq'].quantile([.4, .6])
                    rec['gap40_top_minus_bottom'] = (float(np.average(d['tut'][d['inc_eq'] >= hi], weights=d['w'][d['inc_eq'] >= hi]))
                                                     - float(np.average(d['tut'][d['inc_eq'] <= lo], weights=d['w'][d['inc_eq'] <= lo])))
                if 'ptier' in s:
                    t = s['ptier']; ok = np.isfinite(t)
                    rec['n_parent_education'] = int(ok.sum())
                    for k, lab in ((0, 'below_junior_college'), (1, 'junior_college'), (2, 'bachelor_or_above')):
                        rec[f'parent_tier_share_{lab}'] = wmean((t[ok] == k).astype(float), s['w'][ok])
            B[f'{name}/{grp}'] = rec
    out['B_children_tutoring'] = B
    # C. public-school spending per equivalised adult (Yang's es definition, single year, nominal)
    pub = pd.to_numeric(df.get('qs601'), errors='coerce')
    school = pd.to_numeric(df.get('wd501b'), errors='coerce')
    hh = pd.DataFrame({'fid': df['fid'], 'pub': pub, 'school': school / df['eq_size'],
                       'w': pd.to_numeric(df.get(V['w_hh']), errors='coerce'), 'prov': pd.to_numeric(df.get(V['prov']), errors='coerce'),
                       'urb': pd.to_numeric(df.get(V['urban']), errors='coerce')}).dropna(subset=['pub'])
    hh = hh.groupby('fid').agg(pmin=('pub', 'min'), pmax=('pub', 'max'), school=('school', 'first'), w=('w', 'first'),
                               prov=('prov', 'first'), urb=('urb', 'first'))
    hp = hh[(hh.pmin == 1) & (hh.pmax == 1) & (hh.school > 0)]
    out['C_public_school_spending_equivalised'] = {
        'national': {'n': int(len(hp)), 'median': wmed(hp.school, hp.w)},
        'guangdong': {'n': int((hp.prov == 44).sum()), 'median': wmed(hp.school[hp.prov == 44], hp.w[hp.prov == 44])},
        'guangdong_urban': {'n': int(((hp.prov == 44) & (hp.urb == 1)).sum()),
                            'median': wmed(hp.school[(hp.prov == 44) & (hp.urb == 1)], hp.w[(hp.prov == 44) & (hp.urb == 1)])},
        'note': "Yang's es: households whose children are all in public school (qs601 == 1), school spending > 0"}
    return out


def show(res):
    for year, r in res.items():
        print(f'\n### CFPS {year}')
        if 'error' in r:
            print('  ', r); continue
        print('  eq-size branch:', r['eq_size_branch'])
        for sec in ('A_household_income', 'B_children_tutoring', 'C_public_school_spending_equivalised'):
            print(f'  [{sec}]')
            for k, v in r[sec].items():
                if isinstance(v, dict):
                    print('   ', k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--out', default='cfps_v21_aggregates.json')
    a = ap.parse_args()
    res = {}
    for y in (2020, 2022):
        try:
            res[y] = one_year(a.data, y)
        except Exception as e:
            res[y] = {'error': f'{type(e).__name__}: {str(e)[:200]}'}
    show(res)
    with open(a.out, 'w') as f:
        json.dump(res, f, indent=1, default=str)
    print(f'\nWrote aggregates only to {os.path.abspath(a.out)}. Check it, then attach it to the Atlas Bridge.')
