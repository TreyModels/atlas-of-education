"""Merge a paused first segment and two completed shards after exact coverage checks."""
import csv, json
from pathlib import Path
R=Path(__file__).resolve().parent
segments=['exploratory','shard1','shard2']
rows=[]; excluded=[]
for name in segments:
    with (R/(name+'_results.csv')).open() as f: rows.extend(row for row in csv.DictReader(f) if name != 'exploratory' or int(row['draw']) < 7596)
    with (R/(name+'_excluded.csv')).open() as f: excluded.extend(row for row in csv.reader(f) if name != 'exploratory' or int(row[0]) < 7596)
ids=[int(row['draw']) for row in rows] + [int(row[0]) for row in excluded]
assert sorted(ids)==list(range(20480)), 'missing or duplicate draw indices'
rows.sort(key=lambda row:int(row['draw'])); excluded.sort(key=lambda row:int(row[0]))
with (R/'exploratory_results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with (R/'exploratory_excluded.csv').open('w',newline='') as f: csv.writer(f).writerows(excluded)
manifest={'start_inclusive':0,'end_exclusive':20480,'simulated':len(rows),'excluded':len(excluded),
          'population':40000,'seed_root':1122026,'source_commit':'32849bdc1ca3252e4024660f51708abe0da53d24',
          'segments':['0:7596 (initial run deliberately interrupted after checkpoint)', '7596:14038', '14038:20480'],
          'purpose':'exploratory paired sensitivity; not CFPS/CEPS calibration or a full 2.4 paper'}
(R/'exploratory_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('validated coverage:', len(rows),'simulated,',len(excluded),'excluded')
