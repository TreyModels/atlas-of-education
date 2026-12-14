from pathlib import Path
import csv,numpy as np
root=Path(__file__).resolve().parents[2]
p=root/'work/atlas-social/research/guangzhou-revision-2.6/rev26_results_0_20480.csv'
with p.open() as f: rows=list(csv.DictReader(f))
r=[x for x in rows if not x['error'] and float(x['local_demand'])<.9 and .15<=float(x['rev26_pre_share'])<=.30 and .20<=float(x['rev26_post_share'])<=.40 and 2.5<=float(x['rev26_pre_ratio'])<=6]
for lo,hi in [(.08,.17),(.07,.19),(.05,.20),(.0,1.)]:
 a=[x for x in r if lo<=float(x['rev26_R2zk'])<=hi]
 med=lambda k:np.median([float(x['rev26_'+k]) for x in a])
 print(lo,hi,'n',len(a),'T',round(med('T'),4),'S',round(med('S'),4),'gap_pp',round(float(np.median([100*(float(x['rev26_rich40'])-float(x['rev26_poor40'])) for x in a])),3))
