import json,sys,numpy as np,pandas as pd
import math
class chi2:
    @staticmethod
    def ppf(q,df): return -2*math.log(1-q)
    @staticmethod
    def sf(x,df): return np.exp(-np.asarray(x)/2)
R=sys.argv[1]; r=pd.read_csv(f"{R}/f14r/f14r.csv")
cf=json.load(open(f"{R}/f15_papers/evidence/cfps/cfps_export_v14.json"))["2022"]["national"]
h=cf["R_class_rank_kr425_12_15"]; k=["acad_top_1_2","acad_mid_3_4","acad_bottom_5"]
p=[h["cov"]["names"].index(x) for x in k]; cov=np.array(h["cov"]["matrix"],float)[np.ix_(p,p)]
t=np.array([h["stats"][x]["est"] for x in k]); D=np.array([[1.,-1,0],[0,1,-1]])
e=(r[["rank_class22_"+s for s in["top","middle","bottom"]]].to_numpy()-t)@D.T
r["loss"]=(e*np.linalg.solve(D@cov@D.T,e.T).T).sum(1)
print("chi2(2) cutoffs 90/95/99:",[round(chi2.ppf(q,2),2) for q in(.9,.95,.99)])
for lab,fam in[("linear only",["lin"]),("all 12 rules",["lin","bot"])]:
    b=r[r.family.isin(fam)].groupby(["draw","PRE_EFF"]).loss.min().unstack()
    d=b.sub(b[0],axis=0)
    out=pd.DataFrame({"median loss":b.median(),"p (abs fit)":chi2.sf(b.median(),2),
      "% settings fit ok at 95%":(b<chi2.ppf(.95,2)).mean()*100,
      "median gap vs zero":d.median(),"LR zero:eff":np.exp(d.median()/2),
      "% settings eff rejected vs zero (gap>3.84)":(d>3.84).mean()*100})
    print(lab);print(out.round(3).to_string())
