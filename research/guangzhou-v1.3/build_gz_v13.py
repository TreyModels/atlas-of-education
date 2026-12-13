"""Build gz_v13.py from gz_v61.py (v1 model; YANG off = v1 exactly) by asserted text substitutions.

New inputs (defaults reproduce gz_v61 exactly, no new random draws unless switched on):
  PRE_SKILL  selection of pre-exam tutoring on the child's within-junior-school rank of pre-tutoring skill
             (talent + junior teacher + HOME_SEL * home input); demand x (1 + PRE_SKILL * (2 * rank - 1)).
             CFPS 2020/2022: academic tutoring is higher among pupils ranked high in class (push-ahead).
  HOME_SEL   home weight used in that selection index (None = HOME). Arms that switch HOME off keep the base value
             so the same children tutor.
  CAL13      dict of targets; if given, run() solves PRE_SHARE (level), PRE_SLOPE, PRE_SKILL and BAN_TARGET so that
             expected pre-exam take-up hits them, and returns the solved values in out['cal13']:
               nob    no-ban take-up (whole cohort)             post   take-up with the ban
               ratio  top/bottom quartile of SURVEY income, with the ban
               skill  within-school rank top 55% / bottom 7.5% (CFPS answer shares), with the ban
               rel    reliability of survey income: corr(survey income, true log wealth)
Survey income (for comparison with CFPS/CIEFR, whose one-year income is noisy):
  z(logw) * rel + sqrt(1 - rel^2) * e, e from its own stream (SeedSequence(seed).spawn(14)[13]).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'guangzhou-v2' / 'v2_1' / 'gz_v61.py'
s = SRC.read_text()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:80], s.count(old))
    s = s.replace(old, new)


sub('\n\n\ndef run(**kw):',
    '''
P.update(PRE_SKILL=0.0, HOME_SEL=None, CAL13=None, SRK13=None)   # SRK13: fixed selection ranks (arms reuse the base run's)


def survey_income(logw, seed, rel):
    """Noisy one-year income index (z-scored log wealth with reliability rel); own random stream."""
    e = np.random.default_rng(np.random.SeedSequence(seed).spawn(14)[13]).normal(size=len(logw))
    z = (logw - logw.mean()) / logw.std()
    return rel * z + np.sqrt(1.0 - rel ** 2) * e


def within_rank(x, g, G):
    """Rank of x within group g (0..G-1), (k + 0.5) / group size."""
    o = np.lexsort((x, g))
    cnt = np.bincount(g, minlength=G)
    start = np.cumsum(cnt) - cnt
    gs = g[o]
    pos = np.arange(len(x)) - start[gs]
    r = np.empty(len(x))
    r[o] = (pos + 0.5) / cnt[gs]
    return r


def _ban_k(pb, shape, target):
    cut = lambda k: (pb * np.clip(k * shape, 0, 1)).mean() / pb.mean()
    lo, hi = 0.0, 1.0
    while cut(hi) < target:
        hi *= 2
        if hi > 1e9:
            return None
    for _ in range(60):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if cut(mid) < target else (lo, mid)
    return hi


def _bisect(f, lo, hi, target, it=50):
    """Increasing f; returns x with f(x) ~ target, clamped to [lo, hi]."""
    flo, fhi = f(lo), f(hi)
    if target <= flo:
        return lo
    if target >= fhi:
        return hi
    for _ in range(it):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < target else (lo, mid)
    return (lo + hi) / 2


def calibrate13(wr, srk, inc_q, shape, T):
    """Solve level c, slope, skill and ban multiplier so expected take-up hits targets T. Returns dict."""
    q1, q4 = inc_q == 0, inc_q == 3
    s1, s4 = srk < 0.075, srk >= 0.45                       # CFPS answer shares: bottom category 7.5%, 'top 25%' category 55%
    raw = lambda sl, sk: np.clip(1.0 + sl * (2 * wr - 1.0), 0, None) * np.clip(1.0 + sk * (2 * srk - 1.0), 0, None)
    sl, sk, c, k = 1.0, 0.0, T['nob'], 0.0
    removal = 1.0 - T['post'] / T['nob']
    for it in range(40):
        r = raw(sl, sk)
        c = _bisect(lambda x: np.clip(x * r, 0, 1).mean(), 0.0, 1.0 / max(r[r > 0].min(), 1e-6), T['nob'])
        pb = np.clip(c * r, 0, 1)
        k = _ban_k(pb, shape, removal)
        if k is None:
            return {'status': 'ban unreachable'}
        keep = 1.0 - np.clip(k * shape, 0, 1)

        def pp(sl_, sk_):
            return np.clip(c * raw(sl_, sk_), 0, 1) * keep
        rat = lambda sl_: pp(sl_, sk)[q4].mean() / max(pp(sl_, sk)[q1].mean(), 1e-12)
        sl_new = _bisect(rat, -0.95, 6.0, T['ratio'])
        srat = lambda sk_: pp(sl_new, sk_)[s4].mean() / max(pp(sl_new, sk_)[s1].mean(), 1e-12)
        sk_new = _bisect(srat, -0.95, 6.0, T['skill'])
        done = abs(sl_new - sl) < 1e-5 and abs(sk_new - sk) < 1e-5
        sl, sk = sl_new, sk_new
        if done:
            break
    r = raw(sl, sk)
    c = _bisect(lambda x: np.clip(x * r, 0, 1).mean(), 0.0, 1.0 / max(r[r > 0].min(), 1e-6), T['nob'])
    pb = np.clip(c * r, 0, 1)
    k = _ban_k(pb, shape, removal)
    pp = pb * (1.0 - np.clip(k * shape, 0, 1))
    got = {'nob': pb.mean(), 'post': pp.mean(), 'ratio': pp[q4].mean() / max(pp[q1].mean(), 1e-12),
           'skill': pp[s4].mean() / max(pp[s1].mean(), 1e-12)}
    err = {kk: got[kk] / T[kk] - 1.0 for kk in got}
    ok = all(abs(v) < 0.01 for v in err.values())
    return {'status': 'ok' if ok else 'missed', 'iters': it + 1, 'fixed': {'PRE_SHARE': float(c), 'PRE_SLOPE': float(sl),
            'PRE_SKILL': float(sk), 'BAN_TARGET': float(removal)}, 'got': {kk: float(v) for kk, v in got.items()},
            'err': {kk: float(v) for kk, v in err.items()}}


def run(**kw):''')

sub('''    pre_base = np.clip(p['PRE_SHARE'] * (1.0 + p['PRE_SLOPE'] * (2 * wr - 1.0)), 0, 1)
''', '''    _cal13 = None; _srk = None
    if p['SRK13'] is not None:
        _srk = np.asarray(p['SRK13'], float)
    elif p['PRE_SKILL'] != 0.0 or p['CAL13'] is not None:
        if p['HOME_WSHARE'] < 1.0:
            _s13 = float(p['HOME_WSHARE'])
            _e13 = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(11)[10]).normal(size=n)
            _hu13 = float(logw.mean()) + np.sqrt(_s13) * (logw - float(logw.mean())) + np.sqrt(1.0 - _s13) * float(logw.std()) * _e13
        else:
            _hu13 = logw
        _hs13 = p['HOME'] if p['HOME_SEL'] is None else p['HOME_SEL']
        _srk = within_rank(tal + jteach + _hs13 * _hu13, jr, J)
    if p['CAL13'] is not None:
        _T = p['CAL13']
        _si = survey_income(logw, p['seed'], _T['rel'])
        _iq = np.minimum((np.argsort(np.argsort(_si)) * 4) // n, 3)
        _shape = np.clip(1.0 + p['BAN_GRAD'] * (1.0 - 2.0 * wr), 0, None)
        _cal13 = calibrate13(wr, _srk, _iq, _shape, _T)
        if _cal13['status'] == 'ban unreachable':
            raise ValueError('CAL13: ban target unreachable')
        p = {**p, **_cal13['fixed'], 'CAL13': None}
    if _srk is None:
        pre_base = np.clip(p['PRE_SHARE'] * (1.0 + p['PRE_SLOPE'] * (2 * wr - 1.0)), 0, 1)
    else:
        pre_base = np.clip(p['PRE_SHARE'] * np.clip(1.0 + p['PRE_SLOPE'] * (2 * wr - 1.0), 0, None) * np.clip(1.0 + p['PRE_SKILL'] * (2 * _srk - 1.0), 0, None), 0, 1)
''')

sub("    return dict(yang=_yinfo, ", "    return dict(cal13=_cal13, srk13=_srk, yang=_yinfo, ")

(HERE / 'gz_v13.py').write_text('# GENERATED by build_gz_v13.py from guangzhou-v2/v2_1/gz_v61.py. Do not edit.\n' + s)
print('wrote gz_v13.py')
