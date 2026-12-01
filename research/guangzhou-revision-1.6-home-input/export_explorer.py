"""Write the Revision 1.6 and 2.3-draft results into the Guangzhou explorer's data.json and provenance.json.

Reads draws_home.csv and boarding_contrast.json (this folder) for the 'boarding-home' topic, and
draws_fit4.csv for the 'fitted' topic (fit to observed targets, Revision 2.3 design: tutoring effects in exam-score SD units, boarding and route-bonus
corrections, GROW and DYN_COMP swept; see fit_reality_v4.py); refreshes the served and source hashes (including summary_fit4.json and draws_fit4.csv). Run after
sweep_home.py, boarding_contrast.py, fit_reality_v4.py, contrasts_v4.py, summarize_fit4.py, the Revision 2.3 analyses and export_dials.py, and after editing
assumptions.json. The Chinese case labels and captions of the 'fitted' topic live in i18n.js.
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

# ---- 'fitted' topic: draws_fit4.csv (20,480 settings, 735 accepted against three observed targets; Revision 2.3 design:
# differential decay, no non-local ability shift, tutoring-ability complementarity, tutoring effects in exam-score SD units,
# boarding and route-bonus corrections, GROW swept 0.25-0.75 and DYN_COMP (compounding of early skill) swept 0-1; see fit_reality_v4.py)
frows = list(csv.DictReader((ROOT / 'draws_fit4.csv').open()))
fc = lambda k: np.array([float(r[k]) for r in frows])
acc = fc('accepted') == 1
assert len(frows) == 20480 and int(acc.sum()) == 735
gap_eff = 100 * ((fc('fit_rich40') - fc('fit_poor40')) - (fc('notut_rich40') - fc('notut_poor40')))
dc = fc('DYN_COMP'); lo3, hi3 = np.quantile(dc[acc], [1 / 3, 2 / 3])
subsets = [
    ('All 20,480 settings', np.ones(len(frows), bool), 'Every setting drawn, accepted or not.'),
    ('Fitted: the 735 settings that match the targets', acc,
     'Settings matching pre-gate tutoring 15–30% of the cohort, post-gate 20–40% of academic pupils, and family wealth '
     'explaining 8–17% of zhongkao variance.'),
    ('Fitted, early advantages fade (little compounding)', acc & (dc <= lo3),
     'Fitted settings in the lowest third of how much early skill compounds in later learning: a head start mostly wears off.'),
    ('Fitted, early advantages compound', acc & (dc >= hi3),
     'Fitted settings in the highest third of how much early skill compounds in later learning: a head start builds on itself.'),
    ('Fitted, home advantage fades slowly', acc & (fc('HOME_FADE_RATIO') < 1 / 3),
     'Fitted settings in which the home advantage fades at less than a third of the rate of the teacher and early-tutoring parts.'),
    ('Fitted, tutoring helps stronger pupils much more', acc & (fc('TUT_TAL_SLOPE') > 2 / 3),
     'Fitted settings in which tutoring helps higher-ability pupils much more than lower-ability pupils.'),
]
fcases = []
for label, m, note in subsets:
    fcases.append(dict(
        label=label, values=[pct(fc('fit_poor40')[m]), pct(fc('fit_rich40')[m])],
        caption=f'{int(m.sum()):,} settings. {note} Median score-standardized rich-to-poor ratio {np.median(fc("fit_S")[m]):.2f}, above 1 in {(fc("fit_S")[m] > 1).mean():.0%} of settings; '
                f'tutoring changes the rich–poor gap by {np.median(gap_eff[m]):+.1f} percentage points (median).'))
data['fitted'] = dict(
    label='Fitted to observed tutoring take-up and score gradients',
    description='Settings drawn afresh and kept only if they reproduce observed tutoring take-up and the observed wealth '
                'gradient in zhongkao scores. Among the fitted settings the poorer-richer gap in reaching a university '
                'proxy place stays large, tutoring accounts for only a small part of it, and whether richer pupils are '
                'ahead at the same entrance score depends on whether early advantages fade or compound.',
    metric='Share securing a university proxy place (%)',
    series=['Poorer local households', 'Richer local households'],
    cases=fcases, domain=[0, 100],
    interval='Median and 5th–95th percentiles across the settings in each case',
    default=1, parameter='PRE_EFF', line=None)
data_path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')))

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
prov_path = SITE / 'provenance.json'
prov = json.loads(prov_path.read_text())
prov['release'] = 'Guangzhou Education Explorer and working paper, Revision 2.3 draft, 1 December 2026'
prov['family_input'] = ('Revision 1.6 supplementary sweep: the published 1,024 settings and seeds plus continuing '
                        'senior-high family input and boarding (research/guangzhou-revision-1.6-home-input).')
for name in ('draws_home.csv', 'summary_home.json', 'boarding_contrast.json', 'summary_fit.json', 'draws_fit.csv',
             'summary_fit2.json', 'draws_fit2.csv', 'summary_fit3.json', 'summary_fit3_paper.json', 'draws_fit3.csv', 'contrasts_v3.csv',
             'contrasts_v3_seeds.csv', 'inequality_indices_v3.csv', 'fitted_contrasts_v3.csv', 'second_gate_v3.csv',
             'summary_fit4.json', 'draws_fit4.csv', 'contrasts_v4.csv', 'contrasts_v4_seeds.csv', 'inequality_indices_v4.csv',
             'fitted_contrasts_v4.csv', 'second_gate_v4.csv', 'bugfix_effects_v4.csv', 'analytic_summary.json', 'analytic_settings.csv',
             'analytic_grid.csv', 'phase_map.csv', 'naive_vs_true.csv', 'naive_vs_true_summary.json', 'paper_numbers.json', 'ANALYTIC.md', 'PARAMETERS.md'):
    prov['source_hashes'][name] = sha(ROOT / name)
prov['served_hashes'].setdefault('dials.json', '')  # written by export_dials.py
for name in list(prov['served_hashes']):
    prov['served_hashes'][name] = sha(SITE / name)
prov_path.write_text(json.dumps(prov, ensure_ascii=False, indent=2) + '\n')
for c in cases:
    print(c['label'], [round(v[0], 1) for v in c['values']], c['caption'][-70:])
for c in fcases:
    print(c['label'], [round(v[0], 1) for v in c['values']], c['caption'])
