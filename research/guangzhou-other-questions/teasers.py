import csv, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
R='/Users/treymenefee/code/atlas-wt-gz-paper/research/'
sys.path.insert(0,R+'guangzhou-revision-1.6-home-input'); sys.path.insert(0,R+'guangzhou-revision-2.6')
import gz_v5, sweep
from fit_reality_v4 import setting
from rev26_common import arms26
def one(i):
    p,q,r,s,seed,kw=setting(i); kw=arms26(kw,i)['rev26']; d=gz_v5.run(n=sweep.N,seed=seed,**kw)
    tal,loc,w,uni,acad=d['tal'],d['hukou'],d['logw'],d['uni'],d['acad']
    able=tal>=np.quantile(tal,.9); q40,q60=np.quantile(w[loc],[.4,.6])
    poor=loc&(w<=q40); rich=loc&(w>=q60)
    seats=uni&loc
    o={}
    o['seats_to_able']=(able&seats).sum()/seats.sum()
    o['seats_to_rich40_notable']=(seats&rich&~able).sum()/seats.sum()
    o['seats_to_poor40_notable']=(seats&poor&~able).sum()/seats.sum()
    g=np.where(acad,d['gk_eff'],-9); rk=lambda x: np.argsort(np.argsort(x)); o['rank_corr_ability_gaokao']=np.corrcoef(rk(tal[loc]),rk(g[loc]))[0,1]
    # junior-school lottery: share of able local pupils reaching a seat, across junior schools (schools with >=8 able locals)
    jr=d['jr']; rates=[]
    for j in np.unique(jr[able&loc]):
        m=able&loc&(jr==j)
        if m.sum()>=8: rates.append(uni[m].mean())
    o['jr_school_rate_p10']=np.quantile(rates,.1); o['jr_school_rate_p90']=np.quantile(rates,.9)
    # teacher lottery among able poorer-40% locals
    m=able&poor; t=d['jteach'][m]; lo,hi=np.quantile(t,[.25,.75])
    o['poor_able_good_teacher']=uni[m][t>=hi].mean(); o['poor_able_weak_teacher']=uni[m][t<=lo].mean()
    # boarding among able poorer-40% academic locals
    b=d['boarder_hs']; m2=able&poor&acad
    o['poor_able_boarder']=uni[m2&b].mean() if (m2&b).sum()>20 else np.nan
    o['poor_able_day']=uni[m2&~b].mean() if (m2&~b).sum()>20 else np.nan
    # tutoring spend: share of families buying senior-high term tutoring, poor vs rich (academic locals)
    o['term_poor']=d['term'][poor&acad].mean(); o['term_rich']=d['term'][rich&acad].mean()
    return o
if __name__=='__main__':
    acc=[int(r['draw']) for r in csv.DictReader(open(R+'guangzhou-revision-2.6/rev26_results_0_20480.csv')) if r['rev26_accepted4']=='1' and float(r['local_demand'])<0.90]
    with ProcessPoolExecutor(8) as ex: rows=list(ex.map(one,acc,chunksize=4))
    for k in rows[0]:
        v=np.array([r[k] for r in rows],float); v=v[np.isfinite(v)]
        print(f'{k:28s} median {np.median(v):.3f}  [{np.quantile(v,.05):.3f}, {np.quantile(v,.95):.3f}]  n={len(v)}')
