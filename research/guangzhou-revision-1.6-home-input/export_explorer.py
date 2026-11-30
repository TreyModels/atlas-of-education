"""Write the Revision 1.6 results into the Guangzhou explorer's data.json and provenance.json.

Reads draws_home.csv and boarding_contrast.json (this folder); writes the 'boarding-home'
topic and refreshes the served and source hashes. Run after sweep_home.py and boarding_contrast.py.
"""
import csv, hashlib, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
SITE = ROOT.parents[1] / 'public' / 'guangzhou-explorer'
rows = list(csv.DictReader((ROOT / 'draws_home.csv').open()))
col = lambda k: np.array([float(r[k]) for r in rows])
pct = lambda x: [round(float(v) * 100, 6) for v in np.quantile(x, [.5, .05, .95])]
pct_q = lambda q: [round(v * 100, 6) for v in q]
bc = json.loads((ROOT / 'boarding_contrast.json').read_text())

def s_text(med, share):
    return f'Median score-standardized rich-to-poor ratio {med:.2f}; below 1 in {share:.0%} of settings.'

cases = [
    dict(label='Principal model: no family input after the zhongkao',
         values=[pct(col('pub_poor40')), pct(col('pub_rich40'))],
         caption='Revision 1.4 results on the published 1,024 settings. ' +
                 s_text(np.median(col('pub_S')), (col('pub_S') < 1).mean())),
    dict(label='Continuing family input, 84.6% of pupils board',
         values=[pct(col('new_poor40')), pct(col('new_rich40'))],
         caption='Same 1,024 settings and cohorts. Day pupils regain 0–100% of the faded home advantage; boarders get 0–50% '
                 'of that. ' + s_text(np.median(col('new_S')), (col('new_S') < 1).mean())),
    dict(label='Full family input, boarders cut off from it',
         values=[pct_q(bc['boarding']['poor40_q']), pct_q(bc['boarding']['rich40_q'])],
         caption='Day pupils keep their whole home advantage; boarders (84.6%) keep none of the restored part. ' +
                 s_text(bc['boarding']['S_median'], bc['boarding']['S_below_1'])),
    dict(label='Full family input, every pupil lives at home',
         values=[pct_q(bc['all_day']['poor40_q']), pct_q(bc['all_day']['rich40_q'])],
         caption='No boarding: every pupil keeps the whole home advantage through senior high. ' +
                 s_text(bc['all_day']['S_median'], bc['all_day']['S_below_1'])),
]
topic = dict(
    label='Does family support keep mattering in senior high',
    description='The principal model lets family resources add to learning only before the zhongkao. These runs restore '
                'family input during senior high. With most pupils boarding, results barely move; if every pupil lived at '
                'home, the poorer group would fall further behind.',
    metric='Share securing a university proxy place (%)',
    series=['Poorer local households', 'Richer local households'],
    cases=cases, domain=[0, 100],
    interval='Median and 5th–95th percentiles across the 1,024 saved parameter settings',
    default=1, parameter='HOME_HS', line=None)

data_path = SITE / 'data.json'
data = json.loads(data_path.read_text())
data['boarding-home'] = topic
data_path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')))

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
prov_path = SITE / 'provenance.json'
prov = json.loads(prov_path.read_text())
prov['release'] = 'Guangzhou Education Explorer and working paper, Revision 1.6 draft, 30 November 2026'
prov['family_input'] = ('Revision 1.6 supplementary sweep: the published 1,024 settings and seeds plus continuing '
                        'senior-high family input and boarding (research/guangzhou-revision-1.6-home-input).')
for name in ('draws_home.csv', 'summary_home.json', 'boarding_contrast.json'):
    prov['source_hashes'][name] = sha(ROOT / name)
for name in list(prov['served_hashes']):
    prov['served_hashes'][name] = sha(SITE / name)
prov_path.write_text(json.dumps(prov, ensure_ascii=False, indent=2) + '\n')
for c in cases:
    print(c['label'], [round(v[0], 1) for v in c['values']], c['caption'][-70:])
