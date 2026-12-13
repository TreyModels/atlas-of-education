"""F14: external CFPS checks (A), efficacy sweep (B) and Shapley by efficacy (C) on the frozen 342 settings.

Spec: SPEC_F14.md (frozen before running). Model and settings are untouched: final_common.main_setting(i).

Usage:
  python3 f14.py WORKERS ab            -> f14_ab.csv     (per setting: base, nored, 8 PRE_EFF arms)
  python3 f14.py WORKERS c [sample]    -> f14_c.csv      (per setting x PRE_EFF: 64-coalition Shapley)
  python3 f14.py 1 time                -> timing of one setting (A+B) and one Shapley cell
Rows are appended as they finish; an existing CSV is resumed (finished keys are skipped).
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import csv
import math
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent.parent / 'guangzhou-revision-1.6-home-input'))
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting  # noqa: E402
from naive_vs_true import estimate  # noqa: E402

PRE_GRID = (0.0, 0.05, 0.10, 0.15, 0.30, 0.60, 1.00, 1.50)
# CFPS conditional reporting frequencies (code 6 excluded): (top, bottom); middle = remainder
FREQ = {'class22': (0.5333, 0.0969), 'grade22': (0.3817, 0.1147),
        'class20': (0.5280, 0.0954), 'grade20': (0.4387, 0.0795)}
GATE_KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40')
MECHS = {
    'home': {'HOME': 0.0},
    'zone': {'TEACH_ZONE': 0.0},
    'tutoring': {'PRE_EFF': 0.0, 'POST_EFF': 0.0},
    'boarding': {'BOARD_SHARE': 0.0},
    'routes': {'ART_BONUS': 0.0, 'HK_BONUS': 0.0},
    'kindergarten': {'KG_EFF': 0.0, 'KG_ACC_GAP': 0.0},
}
NAMES = list(MECHS)
FACT = [math.factorial(k) for k in range(7)]
PHI_INV = NormalDist().inv_cdf


def git_hash():
    try:
        return subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=HERE, capture_output=True, text=True).stdout.strip()
    except Exception:
        return ''


GIT = git_hash()
REF = {int(r['draw']): r for r in kept_rows()}


# ---------------- statistics ----------------
def jcls_from_seed(d):
    """Reconstruct the junior class of every pupil from the cohort seed (gz_v5 draws tq_j, then jcls, from rng_jr)."""
    p = d['p']
    rng_jr = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(8)[1])
    tq_raw = rng_jr.normal(size=(p['N_JUNIOR'], p['JR_CLASSES']))     # standard-normal part of teacher quality
    jcls = rng_jr.integers(0, p['JR_CLASSES'], len(d['zk']))
    return jcls, tq_raw


def within_pct(score, unit):
    """Percentile of score within its unit, (rank + 0.5) / size, ties broken by order of appearance."""
    o = np.lexsort((score, unit))
    u = unit[o]
    start = np.r_[0, np.flatnonzero(np.diff(u)) + 1]
    size = np.diff(np.r_[start, len(u)])
    pos = np.arange(len(u)) - np.repeat(start, size)
    pct = np.empty(len(u))
    pct[o] = (pos + 0.5) / np.repeat(size, size)
    return pct


def probit_gap(a, b):
    c = lambda x: min(max(x, 1e-6), 1 - 1e-6)
    return PHI_INV(c(a)) - PHI_INV(c(b))


def diag(d):
    """Experiment A statistics for one run."""
    out = {}
    pre, loc, acad = d['pre'], d['hukou'], d['acad']
    n = len(pre)
    out['pre_all'] = float(pre.mean())
    out['pre_local'] = float(pre[loc].mean())
    wq = np.minimum((np.argsort(np.argsort(d['logw'])) * 4) // n, 3)
    q1, q4 = pre[wq == 0].mean(), pre[wq == 3].mean()
    out.update(pre_q1=float(q1), pre_q4=float(q4), pre_ratio_q4_q1=float(q4 / q1) if q1 > 0 else float('inf'))
    # realised rank on zk within class and within junior school
    jcls, _ = jcls_from_seed(d)
    out['_jcls'] = jcls
    units = {'class': d['jr'] * d['p']['JR_CLASSES'] + jcls, 'grade': d['jr']}
    for wave in ('22', '20'):
        for kind in ('class', 'grade'):
            top, bot = FREQ[kind + wave]
            pct = within_pct(d['zk'], units[kind])
            g = {'top': pct >= 1 - top, 'bottom': pct < bot}
            g['middle'] = ~g['top'] & ~g['bottom']
            for k, m in g.items():
                out[f'rank_{kind}{wave}_{k}'] = float(pre[m].mean())
    # senior high: term-time and any tutoring among academic pupils, by wealth within academic
    term, anyp = d['term'][acad], (d['term'] | d['hol'])[acad]
    wa = d['logw'][acad]
    lo, hi = np.quantile(wa, [.4, .6])
    out.update(term_acad=float(term.mean()), any_post_acad=float(anyp.mean()),
               term_gap40_acad=float(term[wa >= hi].mean() - term[wa <= lo].mean()),
               any_gap40_acad=float(anyp[wa >= hi].mean() - anyp[wa <= lo].mean()))
    # track: academic share, top vs bottom 40% wealth, locals and all
    for nm, m in (('local', loc), ('all', np.ones(n, bool)), ('all_noexit', ~d['exitp'])):
        w = d['logw'][m]; a = acad[m]
        lo, hi = np.quantile(w, [.4, .6])
        t, b = a[w >= hi].mean(), a[w <= lo].mean()
        out[f'track_{nm}_top40'] = float(t); out[f'track_{nm}_bottom40'] = float(b)
        out[f'track_{nm}_probit_gap'] = float(probit_gap(t, b))
        out[f'track_{nm}_share'] = float(a.mean())
    return out


def outcomes(d, kw, tag):
    m = metrics(d, tag)
    o = {k[len(tag) + 1:]: v for k, v in m.items()}
    o['gap'] = 100.0 * (o['rich40'] - o['poor40'])
    o['gap10'] = 100.0 * (o['rich10'] - o['poor10'])
    o['gap_top5'] = 100.0 * (o['rich40_top5'] - o['poor40_top5'])
    e = estimate(d, kw)
    o.update({f'reg_{k}': v for k, v in e.items()})
    dg = diag(d)
    dg.pop('_jcls')
    o.update(dg)
    return o


# ---------------- tasks ----------------
def task_ab(i):
    seed, kw = main_setting(i)
    ref = REF[i]
    rows = []
    d = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    mb = metrics(d, 'base')
    gate1 = int(all(abs(mb['base_' + k] - float(ref['rev26_' + k])) <= 1e-12 for k in GATE_KEYS))
    jcls, tq = jcls_from_seed(d)
    p = d['p']
    # gate 2: jteach of locals equals tq_j[jr, jcls], with tq_j rebuilt as in gz_v5
    rng_pop = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(8)[0])
    zone_j = rng_pop.normal(size=p['N_JUNIOR'])
    tqj = p['TEACH_ZONE'] * zone_j[:, None] + p['TEACH_SD'] * tq
    loc = d['hukou']
    gate2 = int(np.array_equal(d['jteach'][loc], tqj[d['jr'][loc], jcls[loc]]))
    base = {'draw': i, 'arm': 'base', 'PRE_EFF': kw['PRE_EFF'], 'POST_EFF': kw['POST_EFF'],
            'gate_ref': gate1, 'gate_jcls': gate2, 'git': GIT, 'numpy': np.__version__}
    base.update(outcomes(d, kw, 'x'))
    rows.append(base)
    kn = {**kw, 'BAN_RED': 0.0}
    dn = gz_v5.run(n=N_PUPILS, seed=seed, **kn)
    rows.append({'draw': i, 'arm': 'nored', 'PRE_EFF': kw['PRE_EFF'], 'POST_EFF': kw['POST_EFF'],
                 **outcomes(dn, kn, 'x')})
    for e in PRE_GRID:
        ke = {**kw, 'PRE_EFF': e}
        de = gz_v5.run(n=N_PUPILS, seed=seed, **ke)
        r = {'draw': i, 'arm': f'pre{e:g}', 'PRE_EFF': e, 'POST_EFF': kw['POST_EFF'], **outcomes(de, ke, 'x')}
        r['gate_same_takers'] = int(np.array_equal(de['pre'], d['pre']))
        r['chg_acad'] = float(np.mean(de['acad'] != d['acad']))
        r['chg_post'] = float(np.mean((de['term'] != d['term']) | (de['hol'] != d['hol']) | (de['ft'] != d['ft'])
                                      | (de['art'] != d['art'])))
        r['sd_gk0'] = float(de['sd_gk0'])
        r['sd_zk0'] = float(de['sd_zk0'])
        rows.append(r)
    return rows


def task_c(arg):
    i, e = arg
    seed, kw = main_setting(i)
    kw = {**kw, 'PRE_EFF': e}
    v = {}
    for mask in range(64):
        mod = {}
        for b, name in enumerate(NAMES):
            if mask & (1 << b):
                mod.update(MECHS[name])
        dd = gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **mod})
        m = metrics(dd, 'c')
        v[mask] = 100.0 * (m['c_rich40'] - m['c_poor40'])
    row = {'draw': i, 'PRE_EFF': e, 'git': GIT, 'numpy': np.__version__}
    tot = 0.0
    for b, name in enumerate(NAMES):
        phi = 0.0
        for mask in range(64):
            if mask & (1 << b):
                continue
            size = bin(mask).count('1')
            phi += FACT[size] * FACT[5 - size] / FACT[6] * (v[mask] - v[mask | (1 << b)])
        row[f'shapley_{name}'] = phi
        row[f'ota_{name}'] = v[0] - v[1 << b]
        tot += phi
    row['sum_phi'] = tot
    row['total'] = v[0] - v[63]
    row['gate_sum'] = int(abs(tot - row['total']) <= 1e-9)
    for mask in range(64):
        row[f'c{mask}_gap'] = v[mask]
    return [row]


# ---------------- driver ----------------
def run(fn, args, path, keyf, expected):
    from collections import Counter
    done = set()
    if path.exists() and path.stat().st_size:
        raw = path.read_bytes()
        raw = raw[:raw.rfind(b'\n') + 1]                  # drop a partial last line
        lines = raw.decode().splitlines(keepends=True)
        rows = list(csv.DictReader(lines))
        cnt = Counter(keyf(r) for r in rows)
        done = {k for k, c in cnt.items() if c == expected}
        keep = [lines[0]] + [ln for ln, r in zip(lines[1:], rows) if keyf(r) in done]
        path.write_text(''.join(keep))                   # rows of incomplete keys are dropped and rerun
    todo = [a for a in args if keyf(a) not in done]
    print(f'{path.name}: {len(done)} done, {len(todo)} to run', flush=True)
    fields = None
    if path.exists() and path.stat().st_size:
        with path.open() as f:
            fields = next(csv.reader(f))
    t0 = time.time()
    with ProcessPoolExecutor(WORKERS) as pool, path.open('a', newline='') as fh:
        futs = [pool.submit(fn, a) for a in todo]
        for k, fu in enumerate(as_completed(futs), 1):
            try:
                rows = fu.result()
            except Exception as ex:
                print('  task failed:', repr(ex), flush=True)
                continue
            if fields is None:
                fields = list(rows[0])
                for r in rows[1:]:
                    fields += [c for c in r if c not in fields]
                csv.DictWriter(fh, fieldnames=fields).writeheader()
            extra = {c for r in rows for c in r} - set(fields)
            assert not extra, f'columns not in header (stale CSV?): {sorted(extra)[:5]}'
            w = csv.DictWriter(fh, fieldnames=fields, restval='', extrasaction='raise')
            w.writerows(rows)
            fh.flush()
            if k % 20 == 0 or k == len(todo):
                el = time.time() - t0
                print(f'  {k}/{len(todo)}  {el:.0f}s  eta {el / k * (len(todo) - k):.0f}s', flush=True)


if __name__ == '__main__':
    WORKERS = int(sys.argv[1])
    mode = sys.argv[2]
    ids = sorted(REF)
    if mode == 'time':
        t = time.time(); rows = task_ab(ids[0]); ta = time.time() - t
        print('A+B one setting:', round(ta, 1), 's;', len(rows), 'rows; gates', rows[0]['gate_ref'], rows[0]['gate_jcls'],
              'same takers', [r.get('gate_same_takers') for r in rows[2:]])
        t = time.time(); rc = task_c((ids[0], 0.15)); tc = time.time() - t
        print('C one cell:', round(tc, 1), 's; gate_sum', rc[0]['gate_sum'])
        print('projected core-hours: AB', round(ta * len(ids) / 3600, 2), ' C(342x8)', round(tc * len(ids) * 8 / 3600, 2))
    elif mode == 'rerun':
        saved = {}
        with (HERE / 'f14_ab.csv').open() as f:
            for r in csv.DictReader(f):
                saved[(r['draw'], r['arm'])] = r
        bad = 0
        for i in [int(x) for x in sys.argv[3:]]:
            for r in task_ab(i):
                s_ = saved[(str(i), r['arm'])]
                for k, v in r.items():
                    if k in s_ and s_[k] != str(v):
                        bad += 1; print('DIFF', i, r['arm'], k, s_[k], v)
        print('gate 5 rerun:', 'PASS' if bad == 0 else f'FAIL ({bad} fields differ)')
    elif mode == 'ab':
        run(task_ab, ids, HERE / 'f14_ab.csv', lambda a: str(a['draw']) if isinstance(a, dict) else str(a), 10)
    elif mode == 'c':
        use = ids
        if len(sys.argv) > 3 and sys.argv[3] == 'sample':
            use = sorted(np.random.default_rng(14).permutation(ids)[:100].tolist())
        cells = [(i, e) for e in PRE_GRID for i in use]
        run(task_c, cells, HERE / 'f14_c.csv',
            lambda a: f"{a['draw']}|{float(a['PRE_EFF']):g}" if isinstance(a, dict) else f'{a[0]}|{a[1]:g}', 1)
