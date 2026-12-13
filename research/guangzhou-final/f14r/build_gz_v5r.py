"""Build gz_v5r.py: gz_v5 plus optional selection of pre-exam tutoring on prior performance (F14r).

One asserted insertion before the pre-exam draw. With PRE_PERF = PRE_BOTTOM = 0 (the defaults, read with p.get)
the inserted block is skipped and the model is gz_v5 byte for byte in behaviour.
"""
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / 'guangzhou-revision-1.6-home-input' / 'gz_v5.py'
OUT = Path(__file__).resolve().parent / 'gz_v5r.py'
s = SRC.read_text()
anchor = "    pre = rng_jr.random(n) < pre_p\n"
assert s.count(anchor) == 1
block = '''    # F14r: pre-exam demand may depend on prior performance (within-class percentile of the no-tutoring score).
    # PRE_PERF in [-1, 1]: multiplier 1 + PRE_PERF * (2 * prior pct - 1); negative = remedial (weaker pupils buy more).
    # PRE_BOTTOM in [0, 1]: multiplier (1 - PRE_BOTTOM) for pupils below BOTTOM_CUT of their class (bottom suppression).
    # Overall expected take-up is held at its frozen value by rescaling; draws from model streams are unchanged.
    if p.get('PRE_PERF', 0.0) != 0.0 or p.get('PRE_BOTTOM', 0.0) != 0.0:
        if p.get('PRIOR_INDEP', False):     # independent prior noise: families do not foresee exam-day noise
            eps0 = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(9)[8]).normal(size=n)
        else:                               # optimistic bound: prior noise = the zhongkao noise eps_zk drawn below
            eps0 = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(8)[2]).normal(size=n)
        kg0 = 0.0
        if p['KG_EFF'] != 0.0 or p['KG_ACC_GAP'] != 0.0:
            kg0 = p['KG_EFF'] * (wr >= 1.0 - p['KG_SHARE']) - p['KG_ACC_GAP'] * (wr < p['KG_ACC_SHARE'])
        prior = tal + jteach + p['HOME'] * logw + kg0 + p['NOISE'] * eps0
        unit = jr * p['JR_CLASSES'] + jcls
        o = np.lexsort((prior, unit)); u = unit[o]
        st_ = np.r_[0, np.flatnonzero(np.diff(u)) + 1]; sz = np.diff(np.r_[st_, n])
        ppct = np.empty(n); ppct[o] = (np.arange(n) - np.repeat(st_, sz) + 0.5) / np.repeat(sz, sz)
        adj = np.clip(1.0 + p.get('PRE_PERF', 0.0) * (2.0 * ppct - 1.0), 0.0, None)
        adj = adj * np.where(ppct < p.get('BOTTOM_CUT', 0.0969), 1.0 - p.get('PRE_BOTTOM', 0.0), 1.0)
        target = pre_p.mean(); k = 1.0
        for _ in range(50):
            k *= target / max(np.clip(pre_p * adj * k, 0, 1).mean(), 1e-12)
        pre_p = np.clip(pre_p * adj * k, 0, 1)
        p['F14R_K'] = float(k); p['F14R_CLIPPED'] = float((pre_p >= 1).mean())
'''
s = s.replace(anchor, block + anchor)
OUT.write_text(s)
print('wrote', OUT)
