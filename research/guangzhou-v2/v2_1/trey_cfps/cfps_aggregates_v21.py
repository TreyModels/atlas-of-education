#!/usr/bin/env python3
"""CFPS 2020 / 2022 aggregates for Guangzhou model v2.1, version 2 (13 Dec 2026). FOR TREY TO RUN LOCALLY.

No agent runs this on real data. It prints and writes ONLY aggregates: weighted medians and quantiles (3 significant
figures), rates (3 decimals) and counts (rounded to 10). Cells with fewer than 30 observations are suppressed, and so
are cells that could be recovered by subtracting one published cell from another (complementary suppression).
Variable names and Stata labels (codebook metadata) are printed so a layout problem can be diagnosed from the output.

What changed from version 1 (Trey's first run, Bridge attachment 20261213072355-95d3e32b):
 1. Person and childproxy records are COALESCED by pid (person value first, else the childproxy value). Version 1, like
    Yang's own make_year_panel, kept only the first record per pid, so a child aged 10-15 with both a self-report and
    a parent-proxy record lost every item that sits only on the proxy record (tutoring wt1/wd503r, school wd501b,
    public school qs601). That left ~250 children with the tutoring item and an empty es. Yang's exact keep-first
    rule is still computed, as "yang_replica", so the two can be compared.
 2. es (public-school spending) is computed exactly as Yang does (all rows with qs601 and wd501b, grouped by
    household, all children public, school spending > 0, first row's value) and pooled 2020+2022.
 3. Two equivalence scales: "yang" reproduces Yang's code (famconf has no age column, so every member counts as an
    adult; his es = 0.1826 and income unit use this), "oecd" uses real ages (famconf birth year if present, else the
    person/childproxy age). Use "yang" for the unit anchor, "oecd" for Guangzhou income levels.
 4. Parent education tiers follow the files' value labels (1-4,9 below college; 5 junior college; 6-8 bachelor
    or above). Version 1 already did this; Yang's 2018+ remap does not fit these files.
 5. Intensity = tutoring spending / household net income (the equivalence scale cancels, as in Yang). Version 1
    divided by equivalised income.
 6. Yang's tutoring rule: negative codes missing; tutor spend filled from total - school; a child counts as missing
    when spend is not > 0 and the class item is missing. Also reported: the rate among children who answered wt1.
 7. Required-column checks, item-location diagnostics, rounding and complementary suppression, no data in errors.

Usage:  python3 cfps_aggregates_v21.py --data ~/Downloads/CFPS --out ~/Desktop/cfps_v21_aggregates_v3.json
Needs pandas and numpy. Reads .dta files under --data whose names start cfps2020 / cfps2022 + famconf, famecon,
person, childproxy.
"""
import argparse
import glob
import json
import os
import re
import sys
import traceback

import numpy as np
import pandas as pd

MIN_N = 30
NEG_CODES = [-10, -9, -8, -2, -1]          # CFPS missing codes; Yang drops -8 and -1 everywhere
YANG_01_MISSING = [8, 9, 96, 97, 98, 99, -8, -1]
# National CPI, NBS: 2021 +0.9 %, 2022 +2.0 %. Used ONLY to pool 2020 and 2022 es in 2020 yuan (labelled approximation).
CPI_2022_OVER_2020 = 1.009 * 1.020
CPI_TO_2020 = {2016: 1.016 * 1.021 * 1.029 * 1.025, 2020: 1.0, 2022: 1.0 / CPI_2022_OVER_2020}   # 2016: 2017-20 CPI
YEARS = (2016, 2020, 2022)
# 2016 names (Yang's MAPS[2016]) -> the 2020/2022 names this script uses
RAW_2016 = {'pt1': 'wt1', 'pt2': 'wt2', 'pd503r': 'wd503r', 'pd501b': 'wd501b', 'pd5total': 'wd5total',
            'ps601': 'qs601', 'fincome2': 'fincome1', 'fwage_2': 'fwage_1', 'pid_f': 'pid_a_f', 'pid_m': 'pid_a_m',
            'cfps_age': 'age', 'pc1': 'qc1'}
FILES = {2016: {'famconf': 'ecfps2016famconf', 'famecon': 'ecfps2016famecon', 'person': 'ecfps2016adult',
                'childproxy': 'ecfps2016child'}}
ITEMS = ['wt1', 'wt2', 'wd503r', 'wd501b', 'wd5total', 'qs601']
BIRTH_CANDIDATES = ['tb1y_a_p', 'tb1y_a', 'birthy', 'ibirthy', 'ibirthy_update', 'cfps_birthy']
META_PATTERN = re.compile(r'^(wt\d+|wd5\w*|qs6\w*|pt\d+|pd5\w*|ps6\w*|pc1|cfps_age|pid_[fm]|fincome2|fwage_2|'
                          r'fswt_natcs16|rswt_natcs16|age|tb1y\w*|\w*birthy\w*|fid\d*|pid_a_[fm]|cfps20\d\d(edu|sch)|'
                          r'qc1|co_a_p|provcd\d*|urban\d*|[fr]swt_natcs\d+n|fincome1|fwage_1|familysize\d*)$')


# ---------- disclosure-safe formatting ----------
def rn(n):
    """Counts: rounded to 10; '<30' below the threshold."""
    n = int(n)
    return '<30' if n < MIN_N else int(round(n / 10.0) * 10)


def r3(x):
    return None if x is None or not np.isfinite(x) else round(float(x), 3)


def sig3(x):
    if x is None or not np.isfinite(x):
        return None
    return float(f'{float(x):.3g}')


# ---------- weighted statistics ----------
def _clean(x, w):
    x = np.asarray(x, float)
    w = np.ones_like(x) if w is None else np.asarray(w, float)
    m = np.isfinite(x) & np.isfinite(w) & (w > 0)
    return x[m], w[m]


def wquant(x, w, q):
    """Weighted quantile, same rule as Yang's weighted_median (first value with cumulative weight >= q)."""
    x, w = _clean(x, w)
    if x.size < MIN_N:
        return None
    o = np.argsort(x, kind='mergesort')
    cw = np.cumsum(w[o]) / w.sum()
    return float(x[o][cw >= q][0])


def wmean(x, w):
    x, w = _clean(x, w)
    return float(np.sum(x * w) / np.sum(w)) if x.size >= MIN_N else None


def umean(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return float(x.mean()) if x.size >= MIN_N else None


def nvalid(x):
    return int(np.isfinite(np.asarray(x, float)).sum())


def quantiles(x, w):
    return {f'p{int(q * 100)}': sig3(wquant(x, w, q)) for q in (.25, .40, .50, .60, .75)}


# ---------- loading ----------
def find(data, year, part):
    prefix = FILES.get(year, {}).get(part, f'cfps{year}{part}')
    hits = [f for f in glob.glob(os.path.join(os.path.expanduser(data), '**', '*.dta'), recursive=True)
            if os.path.basename(f).lower().startswith(prefix)]
    return sorted(hits)[-1] if hits else None          # latest release if several


def load(path, want, year, meta):
    """Read wanted columns; record metadata (names, variable labels, value labels) of relevant columns."""
    name = os.path.basename(path)
    with pd.read_stata(path, iterator=True, convert_categoricals=False) as rdr:
        vlab = rdr.variable_labels()
        cols = list(vlab.keys())
        try:
            labsets = rdr.value_labels()
            var2lab = dict(zip(rdr._varlist, rdr._lbllist))
        except Exception:
            labsets, var2lab = {}, {}
    rel = [c for c in cols if META_PATTERN.match(c)]
    meta[name] = {c: {'label': vlab.get(c, ''),
                      'value_labels': ({str(k): v for k, v in labsets.get(var2lab.get(c, ''), {}).items()}
                                       if c in ('wt1', 'wt2', 'qs601', 'pt1', 'pt2', 'ps601', 'pc1', f'cfps{year}edu',
                                                f'urban{str(year)[2:]}', 'qc1')
                                       else None)}
                  for c in rel}
    raw = RAW_2016 if year == 2016 else {}
    want = set(want) | {r for r, c in raw.items() if c in want}
    use = [c for c in cols if c in want]
    df = pd.read_stata(path, columns=use, convert_categoricals=False)
    df = df.apply(pd.to_numeric, errors='coerce')
    if 'cfps_age' in df.columns and year == 2016:                       # Yang uses cfps_age in 2016
        df = df.drop(columns=['age'], errors='ignore')
    df = df.rename(columns={r: c for r, c in raw.items() if r in df.columns and c not in df.columns})
    yy = str(year)[2:]
    key = next((k for k in (f'fid{yy}', 'fid20', 'fid') if k in df.columns), None)
    fids = [c for c in df.columns if re.fullmatch(r'fid\d*', c)]
    if key is not None:
        df = df.drop(columns=[c for c in fids if c != key]).rename(columns={key: 'fid'})
    meta[name]['_fid_key_used'] = key
    for c in df.columns:
        if c in ('fincome1', 'fwage_1'):
            df[c] = df[c].where(~df[c].isin([-8, -1]))                       # as Yang: only -8, -1
        elif c not in ('pid', 'fid'):
            df[c] = df[c].where(~df[c].isin(NEG_CODES))
    return df


def yang01(s, five_is_no):
    s = pd.to_numeric(s, errors='coerce')
    s = s.where(~s.isin(YANG_01_MISSING)).replace({2: 0})
    if five_is_no:
        s = s.replace({5: 0})
    return s.where(s.isin([0, 1]))


def edu_tier(c):
    """Tiers on the code scheme in the 2016/2020/2022 value labels (1 illiterate, 2 primary, 3 junior high,
    4 senior high, 5 dazhuan, 6 bachelor, 7 master, 8 doctor, 9 no need to attend; 0 = no data):
    0 below college, 1 junior college (dazhuan), 2 bachelor or above. Yang's 2018+ remap does NOT fit these files."""
    c = pd.to_numeric(c, errors='coerce')
    return pd.Series(np.select([c.isin([1, 2, 3, 4, 9]), c == 5, c.isin([6, 7, 8])], [0.0, 1.0, 2.0], np.nan),
                     index=c.index)


def eq_scales(fc, person, year):
    """Return per-fid eq sizes: 'eq_yang' (Yang's code as run) and 'eq_oecd' (real ages)."""
    g = fc[['pid', 'fid'] + [c for c in ['age', 'birthy'] + BIRTH_CANDIDATES if c in fc.columns]].copy()
    g = g.loc[:, ~g.columns.duplicated()]
    # Yang: famconf 'age', else 'birthy', else unknown (= adult)
    if 'age' in g.columns:
        age_y, br_y = g['age'], 'famconf age'
    elif 'birthy' in g.columns:
        age_y, br_y = year - g['birthy'], 'famconf birthy'
    else:
        age_y, br_y = pd.Series(np.nan, index=g.index), 'NONE: every member counted as adult (Yang as run)'
    # Real ages: famconf age, else famconf birth year, else person/childproxy age by pid
    age_o, src = pd.Series(np.nan, index=g.index), []
    if 'age' in g.columns:
        age_o = g['age'].where(g['age'].between(0, 120)); src.append('famconf age')
    for c in BIRTH_CANDIDATES + ['birthy']:
        if c in g.columns:
            a = (year - g[c]).where(g[c].between(1890, year))
            if a.notna().any():
                age_o = age_o.fillna(a); src.append(f'famconf {c}')
    if 'age' in person.columns:
        pa = person.drop_duplicates('pid').set_index('pid')['age']
        age_o = age_o.fillna(g['pid'].map(pa).where(lambda s: s.between(0, 120))); src.append('person/childproxy age')

    def scale(age):
        child = (age.lt(16) & age.notna()).astype(int)
        hh = pd.DataFrame({'fid': g['fid'], 'c': child, 'a': 1 - child}).groupby('fid')[['a', 'c']].sum()
        first = (hh['a'] > 0).astype(int)
        return first + 0.5 * (hh['a'] - first).clip(lower=0) + 0.3 * hh['c']

    eq = pd.DataFrame({'eq_yang': scale(age_y), 'eq_oecd': scale(age_o)}).reset_index()
    info = {'eq_yang_branch': br_y, 'eq_oecd_sources': src,
            'eq_oecd_share_members_with_age': r3(float(age_o.notna().mean())) if len(age_o) else None}
    return eq, info


# ---------- per-year processing ----------
def one_year(data, year, pooled):
    yy = str(year)[2:]
    n = '' if year == 2016 else 'n'                                   # 2016 weights have no trailing n
    V = dict(w_hh=f'fswt_natcs{yy}{n}', w_ind=f'rswt_natcs{yy}{n}', prov=f'provcd{yy}', urban=f'urban{yy}',
             fsize=f'familysize{yy}', edu=f'cfps{year}edu')
    paths = {p: find(data, year, p) for p in ('famconf', 'famecon', 'person', 'childproxy')}
    print(f'\n== CFPS {year}')
    for p, f in paths.items():
        print(f'  {p}: {os.path.basename(f) if f else "NOT FOUND"}')
    if not all(paths.values()):
        return {'error': 'files missing', 'files': {k: (os.path.basename(v) if v else None) for k, v in paths.items()}}
    fidk = {'fid', 'fid20', 'fid22', f'fid{yy}'}
    ind_want = fidk | {'pid', 'age', 'pid_a_f', 'pid_a_m', V['prov'], V['urban'], V['w_ind'], V['edu'], 'qc1'} | set(ITEMS)
    meta = {}
    fe = load(paths['famecon'], fidk | {'fincome1', 'fwage_1', V['w_hh'], V['prov'], V['urban'], V['fsize']} | set(ITEMS),
              year, meta)
    fc = load(paths['famconf'], fidk | {'pid', 'age', 'pid_a_f', 'pid_a_m', 'co_a_p'} | set(BIRTH_CANDIDATES), year, meta)
    pe = load(paths['person'], ind_want, year, meta)
    ch = load(paths['childproxy'], ind_want, year, meta)
    out = {'files': {k: os.path.basename(v) for k, v in paths.items()}, 'codebook_metadata': meta}

    missing = []
    for nm, df, need in (('famecon', fe, ['fid', 'fincome1', 'fwage_1', V['w_hh']]), ('famconf', fc, ['pid', 'fid']),
                         ('person', pe, ['pid', 'age']), ('childproxy', ch, ['pid', 'age'])):
        missing += [f'{v} in {nm}' for v in need if v not in df.columns]
    for it in ITEMS + [V['w_ind'], V['edu'], 'pid_a_f', 'pid_a_m', V['prov']]:
        if not any(it in d.columns for d in (pe, ch, fe, fc)):
            missing.append(f'{it} in any file')
    out['missing_columns'] = missing
    for m in missing:
        print('  MISSING:', m)
    if any(m.split(' in ')[0] in ('pid', 'fid', 'fincome1', 'age') for m in missing):
        return dict(out, error='required key or income column missing')

    # --- person records: Yang's keep-first versus coalesced ---
    pe = pe.assign(_in_person=1)
    ch = ch.assign(_in_child=1)
    stack = pd.concat([pe, ch], ignore_index=True).dropna(subset=['pid'])
    variants = {'yang_replica': stack.drop_duplicates('pid', keep='first'),
                'coalesced': stack.groupby('pid', sort=False, as_index=False).first()}
    pid_fid = fc[['pid', 'fid'] + [c for c in ('pid_a_f', 'pid_a_m') if c in fc.columns]].dropna(
        subset=['pid', 'fid']).drop_duplicates('pid').rename(columns={'pid_a_f': 'pid_a_f_fc', 'pid_a_m': 'pid_a_m_fc'})
    eq, eq_info = eq_scales(fc, variants['coalesced'], year)
    out['equivalence_scale'] = eq_info
    fe = fe.dropna(subset=['fid']).drop_duplicates('fid').merge(eq, on='fid', how='left')

    def build(person):
        d = person.drop(columns=['fid'], errors='ignore').merge(pid_fid, on='pid', how='left')
        for c in ('pid_a_f', 'pid_a_m'):                       # parent ids: person/childproxy value, else famconf
            if c + '_fc' in d.columns:
                d[c] = d[c].combine_first(d[c + '_fc']) if c in d.columns else d[c + '_fc']
        d = d.merge(fe, on='fid', how='left', suffixes=('', '_hh'))
        for c in ITEMS + [V['prov'], V['urban']]:
            if c + '_hh' in d.columns:
                d[c] = d[c].combine_first(d[c + '_hh']) if c in d.columns else d[c + '_hh']
        for c in ITEMS + [V['prov'], V['urban'], V['w_ind'], V['w_hh'], 'fincome1', 'fwage_1', 'age', V['edu']]:
            if c not in d.columns:
                d[c] = np.nan
        keep = d['pid'].notna() & d['fid'].notna() & d[V['prov']].notna() & (d[V['w_hh']] > 0)   # Yang's clean_panel
        return d[keep].copy(), int((~keep).sum())

    D, dropped = {}, {}
    for k, v in variants.items():
        D[k], dropped[k] = build(v)
    co = D['coalesced']
    src = stack.groupby('pid')[['_in_person', '_in_child']].max()
    out['merge'] = {'pids_in_both_person_and_childproxy': rn(((src['_in_person'] == 1) & (src['_in_child'] == 1)).sum()),
                    'rows_dropped_by_yang_cleaning_filter': {k: rn(v) for k, v in dropped.items()},
                    'famconf_to_famecon_fid_match_rate': r3(float(fc['fid'].isin(fe['fid']).mean()))}

    def samples(frame):
        P, U = frame[V['prov']], frame[V['urban']]
        return {'national': pd.Series(True, index=frame.index), 'guangdong': P == 44, 'guangdong_urban': (P == 44) & (U == 1)}

    # --- A. household income (household rows, household weight) ---
    fe['inc'], fe['wage'] = fe.get('fincome1'), fe.get('fwage_1')
    teen = set(co.loc[co['age'].between(12, 18), 'fid'].dropna())
    A = {}
    for name, m in samples(fe).items():
        for grp, mm in (('all_households', m), ('households_with_child_12_18', m & fe['fid'].isin(teen))):
            s = fe[mm]
            w = s[V['w_hh']]
            A[f'{name}/{grp}'] = {
                'n': rn(len(s)),
                'median_net_income_household': sig3(wquant(s['inc'], w, .5)),
                'median_wage_income_household': sig3(wquant(s['wage'], w, .5)),
                'median_net_income_per_capita': sig3(wquant(s['inc'] / s[V['fsize']], w, .5)) if V['fsize'] in s else None,
                'median_net_income_eq_yang': sig3(wquant(s['inc'] / s['eq_yang'], w, .5)),
                'median_net_income_eq_oecd': sig3(wquant(s['inc'] / s['eq_oecd'], w, .5)),
                'median_wage_income_eq_yang': sig3(wquant(s['wage'] / s['eq_yang'], w, .5)),
                'median_wage_income_eq_oecd': sig3(wquant(s['wage'] / s['eq_oecd'], w, .5)),
                'mean_eq_yang': r3(wmean(s['eq_yang'], w)), 'mean_eq_oecd': r3(wmean(s['eq_oecd'], w)),
            }
    out['A_household_income'] = A
    # Yang's scale_main definition (he used 2010): person rows, household weight, eq-yang household wage income
    out['A2_person_row_median_wage_eq_yang'] = {
        name: sig3(wquant(co.loc[m, 'fwage_1'] / co.loc[m, 'eq_yang'], co.loc[m, V['w_hh']], .5))
        for name, m in samples(co).items()}
    out['A2_note'] = ("Yang's scale_main statistic, but for the survey year (nominal); his unit is the 2010 value in "
                      "2010 yuan, which Trey's waves cannot give directly")

    # --- B. children 12-18 ---
    wt1_codes = pd.concat([pe.get('wt1', pd.Series(dtype=float)), ch.get('wt1', pd.Series(dtype=float))])
    codes = set(wt1_codes.dropna().unique().tolist())
    five_is_no = (5 in codes) and (0 not in codes) and (2 not in codes)
    out['wt1_five_means_no'] = bool(five_is_no)

    def kid_frame(d):
        k = d[d['age'].between(12, 18) & (d['fincome1'] > 0) & d['eq_yang'].notna()].copy()
        tutor, school, total = k['wd503r'], k['wd501b'], k['wd5total']
        school2 = school.where(~(school.isna() & tutor.notna() & total.notna()), (total - tutor).clip(lower=0))
        tutor2 = tutor.where(~(tutor.isna() & school2.notna() & total.notna()), (total - school2).clip(lower=0))
        cls = yang01(k['wt1'], five_is_no)
        pos = tutor2.notna() & (tutor2 > 0)
        any_ = pd.Series(np.where(pos, 1.0, np.where(cls.isna(), np.nan, (cls == 1).astype(float))), index=k.index)
        k['tut'] = any_                                                  # Yang's R rule
        k['tut_wt1'] = any_.where(cls.notna())                           # only children who answered wt1
        k['share'] = np.where(any_ == 1, tutor2 / k['fincome1'], np.nan)
        k['inc_eq'] = k['fincome1'] / k['eq_yang']
        k['w'] = k[V['w_ind']].where(k[V['w_ind']] > 0)
        k['w1'] = k['w'].fillna(1.0)                                    # Yang's gradient fallback
        k['has_wt1'], k['has_spend'] = k['wt1'].notna(), k['wd503r'].notna()
        return k

    K = {v: kid_frame(D[v]) for v in D}
    kc = K['coalesced']
    edu = D['coalesced'].drop_duplicates('pid').set_index('pid')[V['edu']]
    tf = edu_tier(kc['pid_a_f'].map(edu)) if 'pid_a_f' in kc else pd.Series(np.nan, index=kc.index)
    tm = edu_tier(kc['pid_a_m'].map(edu)) if 'pid_a_m' in kc else pd.Series(np.nan, index=kc.index)
    kc['tier_father_else_mother'] = tf.fillna(tm)                         # Yang: coalesce(pid_f, pid_m)
    kc['tier_max'] = np.fmax(tf, tm)

    # item location diagnostics (counts only, rounded)
    diag = {}
    for band, lo, hi in (('12_15', 12, 15), ('16_18', 16, 18)):
        for nm, d in (('person', pe), ('childproxy', ch)):
            a = d[d['age'].between(lo, hi)] if 'age' in d else d.iloc[:0]
            diag[f'{nm}/age_{band}'] = {'rows': rn(len(a)), **{f'nonmissing_{it}': rn(a[it].notna().sum()) if it in a
                                                               else 'column absent' for it in ITEMS}}
        for v in K:
            b = K[v][K[v]['age'].between(lo, hi)]
            diag[f'{v}_merged/age_{band}'] = {'rows_income_pos': rn(len(b)), 'with_tutoring_status': rn(b['tut'].notna().sum()),
                                              'with_wt1': rn(b['has_wt1'].sum()), 'with_wd503r': rn(b['has_spend'].sum()),
                                              'with_valid_rswt': rn(b['w'].notna().sum())}
    out['B0_item_location_diagnostics'] = diag
    tab = kc['wt1'].value_counts()
    out['B0_wt1_code_counts_12_18'] = {str(int(c)): rn(n) for c, n in tab.items() if n >= MIN_N}

    def gradient(s):
        d = s[['inc_eq', 'tut', 'w1']].dropna(subset=['inc_eq'])
        if len(d) < 5 * MIN_N:
            return None, None
        lo, hi = d['inc_eq'].quantile([.01, .99])
        d = d[(d['inc_eq'] >= lo) & (d['inc_eq'] <= hi)].dropna(subset=['tut'])
        g = pd.cut(d['inc_eq'], np.linspace(lo, hi, 6), include_lowest=True, labels=False)
        r = [np.average(d['tut'][g == j], weights=d['w1'][g == j]) if (g == j).sum() else np.nan for j in range(5)]
        nb, nt = int(g.isin([0, 1]).sum()), int(g.isin([3, 4]).sum())
        if nb < MIN_N or nt < MIN_N:
            return None, {'n_bottom_two': rn(nb), 'n_top_two': rn(nt)}
        bot, top = np.nanmean(r[:2]), np.nanmean(r[3:])
        return {'bottom_two': r3(bot), 'top_two': r3(top), 'gradient': r3(top - bot)}, {'n_bottom_two': rn(nb), 'n_top_two': rn(nt)}

    def gap40(s):
        d = s[['inc_eq', 'tut', 'w']].dropna()
        if len(d) < 5 * MIN_N:
            return None
        lo, hi = wquant(d['inc_eq'], d['w'], .4), wquant(d['inc_eq'], d['w'], .6)
        b, t = d[d['inc_eq'] <= lo], d[d['inc_eq'] >= hi]
        if len(b) < MIN_N or len(t) < MIN_N:
            return None
        return r3(np.average(t['tut'], weights=t['w']) - np.average(b['tut'], weights=b['w']))

    def cell(s, national):
        sh = s['share'].to_numpy(float)
        sh = sh[np.isfinite(sh)]
        if sh.size >= MIN_N:
            lo, hi = np.quantile(sh, [.01, .99])
            sh = sh[(sh >= lo) & (sh <= hi)]
        rec = {'_n': nvalid(s['tut']), '_n_wt1': nvalid(s['tut_wt1']), '_n_par': nvalid(s.get('tier_father_else_mother', pd.Series(dtype=float))),
               'n_rows_income_pos': rn(len(s)), 'n_with_tutoring_status': rn(nvalid(s['tut'])),
               'participation_weighted': r3(wmean(s['tut'], s['w'])),
               'participation_weighted_wt1_answered': r3(wmean(s['tut_wt1'], s['w'])),
               'intensity_spend_over_hh_income_takers_trimmed_mean': r3(umean(sh)),
               'median_net_income_eq_yang': sig3(wquant(s['inc_eq'], s['w'], .5))}
        if national:
            rec['participation_unweighted_yang_target_style'] = r3(umean(s['tut']))
            rec['participation_unweighted_wt1_answered'] = r3(umean(s['tut_wt1']))
        g, gn = gradient(s)
        rec['yang_income_gradient'], rec['yang_gradient_counts'] = g, gn
        rec['gap40_top_minus_bottom'] = gap40(s)
        if 'tier_father_else_mother' in s:
            for col, tag in (('tier_father_else_mother', 'father_else_mother'), ('tier_max', 'higher_parent')):
                t = s[col]
                ok = t.notna()
                rec[f'parent_{tag}_n'] = rn(ok.sum())
                for j, lab in ((0, 'below_college'), (1, 'junior_college'), (2, 'bachelor_plus')):
                    rec[f'parent_{tag}_{lab}'] = r3(wmean((t[ok] == j).astype(float), s['w'][ok]))
        return rec

    B = {}
    for name, m in samples(kc).items():
        for grp, lo, hi in (('age_12_18', 12, 18), ('age_12_15', 12, 15), ('age_16_18', 16, 18)):
            B[f'{name}/{grp}'] = cell(kc[m & kc['age'].between(lo, hi)], name == 'national')
    # complementary suppression on nested cells (geography and age)
    TUT = [k for k in next(iter(B.values())) if k.startswith(('participation', 'intensity', 'yang_', 'gap40', 'median_'))]
    PAR = [k for k in next(iter(B.values())) if k.startswith('parent_') and not k.endswith('_n')]

    def kill(key, fields, why):
        for f in fields:
            B[key][f] = None
        B[key].setdefault('suppressed', []).append(why)

    for basis, fields in (('_n', TUT), ('_n_par', PAR)):
        for name in ('national', 'guangdong', 'guangdong_urban'):
            a, b, c = (B[f'{name}/age_{x}'][basis] for x in ('12_18', '12_15', '16_18'))
            if 0 < a - b < MIN_N or 0 < a - c < MIN_N:
                kill(f'{name}/age_12_18', fields, f'complement of age split < 30 ({basis})')
        for grp in ('12_18', '12_15', '16_18'):
            g, u = B[f'guangdong/age_{grp}'][basis], B[f'guangdong_urban/age_{grp}'][basis]
            if 0 < g - u < MIN_N:
                kill(f'guangdong/age_{grp}', fields, f'complement of urban split < 30 ({basis})')
    for k in B:
        for f in ('_n', '_n_wt1', '_n_par'):
            B[k].pop(f)
    out['B_children_tutoring'] = B
    r = K['yang_replica']
    out['B_yang_replica_national'] = {
        f'age_{g}': {'n_with_tutoring_status': rn(nvalid(s['tut'])), 'n_rows_income_pos': rn(len(s)),
                     'participation_unweighted': r3(umean(s['tut'])), 'participation_weighted': r3(wmean(s['tut'], s['w']))}
        for g, s in (('12_18', r), ('12_15', r[r['age'].between(12, 15)]))}
    out['B_yang_replica_note'] = ("Yang's own merge (keep-first) on this wave. Compare with his published 0.678 (2020) "
                                  "and 0.375 (2022) to check that we reproduce his pipeline.")

    # --- C. es: public-school spending per equivalised adult, Yang's definition ---
    C = {}
    for v, d in D.items():
        x = d[d['wd501b'].notna() & d['qs601'].notna() & d[V['w_hh']].notna()]
        hh = x.groupby('fid').agg(school=('wd501b', 'first'), pmin=('qs601', 'min'), pmax=('qs601', 'max'),
                                  w=(V['w_hh'], 'first'), prov=(V['prov'], 'first'), urb=(V['urban'], 'first'),
                                  eq_yang=('eq_yang', 'first'), eq_oecd=('eq_oecd', 'first'))
        hp = hh[(hh.pmin == 1) & (hh.pmax == 1) & (hh.school > 0)]
        sm = {'national': pd.Series(True, index=hp.index), 'guangdong': hp.prov == 44,
              'guangdong_urban': (hp.prov == 44) & (hp.urb == 1)}
        for name, m in sm.items():
            if v == 'yang_replica' and name != 'national':
                continue
            C[f'{v}/{name}'] = {'n_households': rn(m.sum()),
                                'eq_yang': quantiles(hp.school[m] / hp.eq_yang[m], hp.w[m]),
                                'eq_oecd': quantiles(hp.school[m] / hp.eq_oecd[m], hp.w[m])}
        if v == 'coalesced':
            pooled[year] = hp.assign(sy=hp.school / hp.eq_yang, so=hp.school / hp.eq_oecd)[['sy', 'so', 'w', 'prov', 'urb']]
        C[f'{v}/households_with_any_qs601'] = rn(len(hh))
    out['C_public_school_spending'] = C
    out['C_note'] = ("Yang's es: households whose children with qs601 are all public (code 1), school spending wd501b "
                     "> 0, first row's value, divided by eq size; nominal yuan of the survey year.")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--out', default='cfps_v21_aggregates_v2.json')
    a = ap.parse_args()
    res, pooled = {'script': 'cfps_aggregates_v21.py version 3 (2026-12-13, adds 2016)'}, {}
    for y in YEARS:
        try:
            res[y] = one_year(a.data, y, pooled)
        except Exception as e:                                         # no data values in the message
            tb = traceback.extract_tb(e.__traceback__)[-1]
            res[y] = {'error': f'{type(e).__name__} at line {tb.lineno}'}
    for label, ys in (('2020_2022', (2020, 2022)), ('2016_2020_2022', (2016, 2020, 2022))):
        if not all(y in pooled for y in ys):
            continue
        p = pd.concat([pooled[y].assign(sy=pooled[y].sy * CPI_TO_2020[y], so=pooled[y].so * CPI_TO_2020[y]) for y in ys])
        res[f'C_pooled_{label}_in_2020_yuan'] = {
            name: {'n_households': rn(m.sum()), 'eq_yang': quantiles(p.sy[m], p.w[m]), 'eq_oecd': quantiles(p.so[m], p.w[m])}
            for name, m in (('national', pd.Series(True, index=p.index)), ('guangdong', p.prov == 44),
                            ('guangdong_urban', (p.prov == 44) & (p.urb == 1)))}
    res['C_pooled_note'] = ('Converted to 2020 yuan with national CPI (NBS): 2016 x 1.016 x 1.021 x 1.029 x 1.025, '
                            "2022 / (1.009 x 1.020). Weights are each wave's own cross-section weights, as Yang pools.")
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=1, ensure_ascii=False, default=str)
    for y in YEARS:
        r = res.get(y, {})
        print(f'\n### CFPS {y}:', r.get('error', 'ok'))
        if 'B_children_tutoring' in r:
            for k in ('national/age_12_18', 'national/age_12_15', 'guangdong/age_12_15', 'guangdong_urban/age_12_15'):
                c = r['B_children_tutoring'][k]
                print(f"  {k}: n {c['n_with_tutoring_status']}, participation {c['participation_weighted']}")
            print('  yang replica:', r['B_yang_replica_national']['age_12_18'])
            print('  es national (eq_yang):', r['C_public_school_spending'].get('coalesced/national', {}).get('eq_yang'))
            for m in r.get('missing_columns', []):
                print('  MISSING:', m)
    print(f'\nWrote aggregates only to {os.path.abspath(a.out)}. Check it, then attach it to the Atlas Bridge.')


if __name__ == '__main__':
    main()
