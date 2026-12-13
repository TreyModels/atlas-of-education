import json, sys
from math import comb
import numpy as np, pandas as pd
R=sys.argv[1]
ab=pd.read_csv(f"{R}/f14/f14_ab.csv"); c=pd.read_csv(f"{R}/f14/f14_c.csv"); r=pd.read_csv(f"{R}/f14r/f14r.csv")
cf=json.load(open(f"{R}/f15_papers/evidence/cfps/cfps_export_v14.json"))["2022"]["national"]
base=ab[ab.arm=="base"].set_index("draw").sort_index(); nob=ab[ab.arm=="nored"].set_index("draw").sort_index()
print("rows",len(ab),len(c),len(r)); print("families",r.family.value_counts().to_dict(), "sigma cols", [x for x in r.columns if 'noise' in x.lower() or 'spec' in x.lower()])
h=cf["R_class_rank_kr425_12_15"]; keys=["acad_top_1_2","acad_mid_3_4","acad_bottom_5"]
pos=[h["cov"]["names"].index(k) for k in keys]; cov=np.array(h["cov"]["matrix"],float)[np.ix_(pos,pos)]
tgt=np.array([h["stats"][k]["est"] for k in keys]); cols=["rank_class22_"+s for s in ["top","middle","bottom"]]
D=np.array([[1.,-1,0],[0,1,-1]]); err=(r[cols].to_numpy()-tgt)@D.T
r["loss2"]=(err*np.linalg.solve(D@cov@D.T,err.T).T).sum(1)
lc=[x for x in r.columns if 'loss' in x.lower()]; print("loss cols in csv",lc)
for x in lc:
    if x!="loss2": print(x,"max abs diff vs Astra loss", (r[x]-r.loss2).abs().max())
def cmp(f):
    b=f.groupby(["draw","PRE_EFF"]).loss2.min().unstack(); d=b.sub(b[0],axis=0)
    return pd.DataFrame({"med":b.median(),"noworse":d.le(0).sum(),"pct":d.le(0).mean()*100}).round(3)
print(cmp(r[r.family=="lin"])); print(cmp(r[r.family.isin(["lin","bot"])]))
w=r[r.family.isin(["lin","bot"])]; w=w.loc[w.groupby(["draw","PRE_EFF"]).loss2.idxmin()]
print(pd.crosstab(w.PRE_EFF,w.family))
tr=nob.track_local_probit_gap; print("track corr", np.corrcoef(tr,base.R2zk)[0,1], np.corrcoef(tr,base.gap10)[0,1])
print("gap10 median", base.gap10.median(), "gap", base.gap.median())
mech=["home","zone","tutoring","boarding","routes","kindergarten"]; e=0
for j,m in enumerate(mech):
    bit=1<<j; phi=sum((c[f"c{k}_gap"]-c[f"c{k+bit}_gap"])/(6*comb(5,bin(k).count("1"))) for k in range(64) if not k&bit)
    e=max(e,(phi-c["shapley_"+m]).abs().max())
print("shapley max err",e)
