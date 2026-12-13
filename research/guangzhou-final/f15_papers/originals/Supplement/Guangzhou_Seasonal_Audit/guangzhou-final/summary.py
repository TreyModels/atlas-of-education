import pandas as pd,sys
d=pd.read_csv(sys.argv[1]+'.csv')
s=d.groupby('scenario',sort=False)
a=s[['gap','delta','gain','beta','shortfall']].median()
a['negative']=s.beta.apply(lambda x:(x<=0).sum())
a['below']=s.shortfall.apply(lambda x:(x>0).sum())
a['p05']=s.delta.quantile(.05);a['p95']=s.delta.quantile(.95)
if 'explained' in d:
 a['phi']=s.tut_shapley.mean();a['share']=100*a.phi/s.explained.mean()
print(a.round(5).to_string())
a.to_csv(sys.argv[1]+'_summary.csv')
