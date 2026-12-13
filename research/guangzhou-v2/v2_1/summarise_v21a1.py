"""Summarise v2.1 amendment 1 runs. Usage: python summarise_v21a1.py results/v21a1_runs_t0.2_u1.csv"""
import itertools
import math
import sys

import numpy as np
import pandas as pd

d = pd.read_csv(sys.argv[1])
q = lambda s: f"{s.median():.2f} [{s.quantile(.1):.2f}, {s.quantile(.9):.2f}]"
print(f"rows {len(d)}, settings {d.draw.nunique()}, techs {sorted(d.tech.unique())}")
for tech, g in d.groupby('tech'):
    m = g.drop_duplicates('draw')
    print(f"\n=== tech {tech} (n settings {m.draw.nunique()}) ===")
    print('calibration status:', m.calib_status.value_counts().to_dict(), '| monotone share', round(m.monotone.mean(), 3))
    print('p0 median [p10, p90]:', q(m.p0), '| corr(p0, PRE_EFF)', round(m[['p0', 'PRE_EFF']].corr().iloc[0, 1], 3))
    print('bm participation at p0 (full n):', q(m.part_at_p0_full_n))
    print('converged share (all runs):', round(g.converged.mean(), 3), '| hit iter cap:', round((g.iters >= 40).mean(), 3),
          '| out of support max', g.out_of_support.max(), '| infeasible at 0 max', g.infeasible_at_0.max())
    w = g.pivot(index='draw', columns='run', values='gap')
    print('gap (rich40 - poor40, pp) by regime:')
    for r in ['noban', 'base', 'fullban']:
        print(f"   {r:8s} {q(w[r])}")
    print('   bm - fullban (tutoring under black market):', q(w['base'] - w['fullban']))
    print('   noban - bm (effect of the ban as enforced):', q(w['noban'] - w['base']))
    # Shapley over home, zone, tut on the bm gap
    mech = ['home', 'zone', 'tut']
    name = lambda c: 'off:' + '+'.join(c) if c else 'base'
    val = lambda on: w[name(tuple(x for x in mech if x not in on))] - w['off:home+zone+tut']
    for k in mech:
        others = [x for x in mech if x != k]
        phi = sum(math.factorial(len(S)) * math.factorial(2 - len(S)) / 6 * (val(set(S) | {k}) - val(set(S)))
                  for r in range(3) for S in itertools.combinations(others, r))
        print(f"   Shapley {k:5s} {q(phi)}  share of total {q(phi / val(set(mech)))}")
    pv = g.pivot(index='draw', columns='run', values='pre_part')
    pg = g.pivot(index='draw', columns='run', values='pre_gap40')
    print('noban participation:', q(pv['noban']), '(CFPS Guangdong 12-15 2020, any class: 0.698)')
    print('bm participation gap40:', q(pg['base']), '| noban gap40', q(pg['noban']), '(CFPS national 12-15 gap40 2020: 0.243)')
    b = g[g.run == 'base']
    print('mean spending among takers (bm):', q(b.mean_p_takers), '| carry among takers', q(b.mean_carry_takers))
    print('Paper C: OLS beta', q(b.pc_beta), '| true effect', q(b.pc_true), '| bias', q(b.pc_beta - b.pc_true))
    print('         corr(p, talent)', q(b.pc_corr_p_tal), '| corr(p, wealth)', q(b.pc_corr_p_wealth))
    print('track values: V_acad', q(m.V_acad), 'V_elite', q(m.V_elite), '| P(uni|regular acad)', q(m.P_uni_acad_regular),
          'P(uni|elite)', q(m.P_uni_elite))
