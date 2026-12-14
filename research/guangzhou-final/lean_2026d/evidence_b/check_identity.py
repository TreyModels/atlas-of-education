"""Numeric check of the archived decomposition: avg - est = short = residual + weight (f9_replay.csv k=0),
and the sign convention in the Seasonal Audit full.csv (its residual column has the opposite sign)."""
import pandas as pd
R="/Users/treymenefee/code/atlas-of-education/research/guangzhou-final"
r=pd.read_csv(f"{R}/f9_f10_reconstructed/f9_replay.csv")
print("replay rows by k:", r.k.value_counts().sort_index().to_dict())
print("max |avg-est-short|, |short-residual-weight| over all rows:",
      (r.avg-r.est-r.short).abs().max(), (r.short-r.residual-r.weight).abs().max())
r0=r[r.k==0].set_index("i")
f=pd.read_csv(f"{R}/f15_papers/originals/Supplement/Guangzhou_Seasonal_Audit/guangzhou-final/full.csv")
print("full.csv rows, scenarios:", len(f), f.scenario.nunique(), " max|gain-beta-shortfall|:",(f.gain-f.beta-f.shortfall).abs().max())
b=f[f.scenario=="base"].set_index("draw"); j=r0.join(b,rsuffix="_f")
print("base: max|shortfall+residual_f-weight|:",(j.shortfall+j.residual_f-j.weight).abs().max(),
      " max|beta-est|:",(j.beta-j.est).abs().max()," max|gain-avg|:",(j.gain-j.avg).abs().max())
print("k=0: est<0 in",(r0.est<0).sum(),"of 342; avg>0 in",(r0.avg>0).sum(),"; residual>0 in",(r0.residual>0).sum(),"; weight<0 in",(r0.weight<0).sum())
