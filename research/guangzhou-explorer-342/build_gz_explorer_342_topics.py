#!/usr/bin/env python3
"""Rebuild the Explorer's remaining charts and data files on the final 342-setting model.

Inputs (all saved, committed beside this script):
  explorer_342_numbers.json  summary of the per-setting reruns (summarize_342.py over rerun_342_all.jsonl, rerun_342_analytic.csv)
  RES  rev26_results_0_20480.csv   (kept = rev26_accepted4 == 1 and local_demand < 0.9; 342 settings)
  story_paths_342.json       example-pupil paths from story_paths_342.py
Writes into EXPLORER_DIR: data.json (topics except 'fitted'), parameter-sweep.json, story_paths.json, and
zh_topics_342.json (beside this script; the Chinese topic blocks, applied to i18n.js by apply_i18n_342.py).
Usage: build_gz_explorer_342_topics.py NUMBERS.json RES.csv STORY.json EXPLORER_DIR
"""
import json, os, sys
import numpy as np, pandas as pd

num, res, story, out = sys.argv[1:5]
N = json.load(open(num))
d = pd.read_csv(res); d['kept'] = (d.rev26_accepted4 == 1) & (d.local_demand < 0.9)
k = d[d.kept]; assert len(k) == 342
data = json.load(open(f'{out}/data.json'))
r6 = lambda x: round(float(x), 6)
v3 = lambda a: [r6(a[0]), r6(a[1]), r6(a[2])]
f1 = lambda x: f'{x:.1f}'
sgn = lambda x: f'{x:+.1f}'.replace('-', '−')
ZH = {}
INT_SET = 'Median and 5th–95th percentiles across the 342 fitted settings'
INT_SET_ZH = '342 组拟合设定的中位数与第5–95百分位区间'
SER = ['Poorer local households', 'Richer local households']; SER_ZH = ['收入后40%本地家庭', '收入前40%本地家庭']

def topic(id_, en, zh, cases, zh_cases):
    keep = data.get(id_, {})
    t = dict(label=en['label'], description=en['description'], metric=en['metric'], series=en['series'], cases=cases,
             domain=en['domain'], interval=en['interval'], default=en.get('default', 0), parameter=en.get('parameter', keep.get('parameter', '')),
             line=en.get('line', keep.get('line')))
    data[id_] = t
    ZH[id_] = dict(label=zh['label'], description=zh['description'], metric=zh['metric'], series=zh['series'], interval=zh['interval'],
                   cases=[dict(label=a, caption=b) for a, b in zh_cases])

# ---- access
cs, zc = [], []
ZLAB = {5: '前 5%', 10: '前 10%', 20: '前 20%'}
for top in (5, 10, 20):
    for lo, hi, w_en, w_zh in ((40, 40, 'bottom and top 40% of wealth', '财富最低与最高 40%'), (10, 10, 'bottom and top 10% of wealth', '财富最低与最高 10%')):
        cs.append(dict(label=f'Top {top}% ability · {w_en}', values=[v3(N[f'floor{top}_poor{lo}']), v3(N[f'floor{top}_rich{hi}'])],
                       caption='Local-hukou pupils. Starting ability defines the cohort-wide cutoff. The outcome is a selective university proxy.'))
        zc.append((f'{ZLAB[top]}能力 · {w_zh}', '本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。'))
topic('access',
      dict(label='Who reaches a selective university', description='Among the most able local pupils, those from poorer families reach a selective university place far less often than those from richer families. Medians across the 342 fitted settings.',
           metric='Share securing a university proxy place (%)', series=SER, domain=[0, 100], interval=INT_SET, default=2),
      dict(label='谁能进入重点大学通道？', description='在本地户籍中能力最强的学生里，来自较贫困家庭的学生进入重点大学通道的比例，远低于来自较富裕家庭的学生。数字为 342 组拟合设定的中位数。',
           metric='进入模拟重点大学通道的比例（%）', series=SER_ZH, interval=INT_SET_ZH), cs, zc)

# ---- extremes: able pupils from the poorest and richest tenth of families, with each early input switched off in turn (saved rerun_342_all.jsonl, 'inputs' arms)
q = lambda a: [float(np.median(a)), float(np.percentile(a, 5)), float(np.percentile(a, 95))]
HERE = os.path.dirname(os.path.abspath(__file__))
RR = [json.loads(l) for l in open(os.path.join(HERE, 'rerun_342_all.jsonl'))]
assert len(RR) == 342 and all(r['gate_ok'] for r in RR)
def arm10(get):
    p = 100 * np.array([get(r, 'floor10_poor10') for r in RR]); q_ = 100 * np.array([get(r, 'floor10_rich10') for r in RR])
    return p, q_
base_p, base_r = arm10(lambda r, f: r['floors'][f])
EX = [('Reference: every input on', 'None', '基准：所有输入都保留', None, ''),
      ('Remove wealth-linked home inputs', 'home', '去掉与财富相关的家庭投入', 'nohome', ''),
      ('Remove neighborhood teacher gradient', 'zone', '去掉社区师资梯度', 'nozone', ''),
      ('Remove pre-gate tutoring effects', 'pre', '去掉中考前补习的效果', 'nopre', ''),
      ('Remove post-gate paid channels', 'post', '去掉中考后的付费渠道', 'nopost', ''),
      ('Remove all three early inputs', 'all3', '去掉三项早期投入', 'all3', '')]
exc, exz = [], []
for en_l, _, zh_l, arm, _x in EX:
    if arm is None:
        pp, rr_ = base_p, base_r
        cap = 'Able local pupils (top tenth of starting ability) from the poorest and richest tenths of families, with every input on. Medians across the 342 fitted settings.'
        zcap = '起始能力位于前十分之一的本地学生中，来自最贫困与最富裕十分之一家庭者，所有输入都保留。342 组拟合设定的中位数。'
    else:
        pp, rr_ = arm10(lambda r, f, a=arm: r['inputs'][a][f])
        dp = float(np.median(pp - base_p)); dr = float(np.median(rr_ - base_r))
        cap = f'Median paired change: poorest tenth {sgn(dp)} percentage points, richest tenth {sgn(dr)}.'
        zcap = f'配对变化的中位数：最贫困十分之一 {sgn(dp)} 个百分点，最富裕十分之一 {sgn(dr)} 个百分点。'
    exc.append(dict(label=en_l, values=[v3(q(pp)), v3(q(rr_))], caption=cap)); exz.append((zh_l, zcap))
SER10 = ['Poorest tenth of local families', 'Richest tenth of local families']; SER10_ZH = ['最贫困十分之一的本地家庭', '最富裕十分之一的本地家庭']
topic('extremes',
      dict(label='The poorest tenth against the richest tenth', description='Among able local pupils (the top tenth for starting ability), those from the poorest tenth of families reach a selective university place far less often than those from the richest tenth. Each early input is then switched off in turn on the same 342 fitted settings and cohorts.',
           metric='Share securing a university proxy place (%)', series=SER10, domain=[0, 100], interval=INT_SET, default=0),
      dict(label='最贫困十分之一与最富裕十分之一', description='在起始能力位于前十分之一的本地学生中，来自最贫困十分之一家庭者进入重点大学通道的比例，远低于来自最富裕十分之一家庭者。随后在同样的 342 组拟合设定和队列上，依次去掉每项早期投入。',
           metric='进入模拟重点大学通道的比例（%）', series=SER10_ZH, interval=INT_SET_ZH), exc, exz)

# ---- fairness (S, S*, T: rich-to-poor ratios at the same score, score and ability, ability)
q = lambda a: [float(np.median(a)), float(np.percentile(a, 5)), float(np.percentile(a, 95))]
S, SS, T = (q(k['rev26_' + x]) for x in ('S', 'Sstar', 'T'))
topic('fairness',
      dict(label='Does the entrance score tell the whole story?',
           description=f'Family advantage looks much smaller when pupils are grouped by the entrance score they have already earned than when they are grouped by starting ability. Across the 342 fitted settings the richer-to-poorer ratio has a median of {S[0]:.2f} at the same score, {SS[0]:.2f} at the same score and starting ability, and {T[0]:.2f} at the same starting ability.',
           metric='Richer-to-poorer university proxy rate ratio', series=['Rate ratio'], domain=[0.5, 2.5], interval=INT_SET),
      dict(label='中考分数能反映全部公平性吗？',
           description=f'按学生已经考出的中考分数分组比较时，家庭优势显得很小；一旦改按起始能力比较，差距立刻拉大。在 342 组拟合设定中，富贫机会比的中位数在分数相同时为 {S[0]:.2f}，分数和起始能力都相同时为 {SS[0]:.2f}，起始能力相同时为 {T[0]:.2f}。',
           metric='富贫重点大学通道比率（1.0 为完全均等）', series=['富贫比率'], interval=INT_SET_ZH),
      [dict(label='Similar entrance scores', values=[v3(S)], caption='Local pupils in the top score fifth. Standardized across score bands.'),
       dict(label='Similar scores and starting ability', values=[v3(SS)], caption='Top score fifth. Joint standardization over supported score-and-ability cells.'),
       dict(label='Similar starting ability', values=[v3(T)], caption='Local pupils in the top starting-ability fifth. Standardized across ability bands.')],
      [('分数相近', '本地学生，取中考分数最高的五分之一。在各分数段内做标准化。'), ('分数和起始能力都相近', '分数最高的五分之一。在有对应数据的“分数与能力”组合里联合标准化。'),
       ('起始能力相近', '本地学生，取起始能力最高的五分之一。在各能力段内做标准化。')])
data['fairness']['cases'] = [dict(label=c['label'], values=[[r6(x) for x in c['values'][0]]], caption=c['caption']) for c in data['fairness']['cases']]

# ---- fade: bands of the fade share DECAY among the 342
edges = [0, .15, .30, .45, .60, .75, .90001]
cs, zc, bandn = [], [], []
for a, b in zip(edges[:-1], edges[1:]):
    s = k[(k.in_DECAY >= a) & (k.in_DECAY < b)]
    lab = f'{round(a*100)}–{min(90, round(b*100))}% fades'
    cs.append(dict(label=lab, values=[v3(q(s.rev26_poor40 * 100)), v3(q(s.rev26_rich40 * 100))],
                   caption=f'{len(s)} of the 342 fitted settings fall in this range. Other sampled inputs also vary within and across bands.'))
    zc.append((f'{round(a*100)}–{min(90, round(b*100))}% 消退', f'342 组拟合设定中有 {len(s)} 组落在该区间。其他抽样输入也在各区间内外变化。')); bandn.append(len(s))
assert sum(bandn) == 342
topic('fade',
      dict(label='How long do early advantages last', description='The poorer high-ability group does markedly better in groups of settings where more of the early advantage fades by senior high.',
           metric='Share securing a university proxy place (%)', series=SER, domain=[0, 100], interval='Median and 5th–95th percentiles across the fitted settings in each range', default=3),
      dict(label='早期学习优势能持续多久？', description='在早期优势消退更多的参数组中，贫困高能力学生的升学机会显著上升。', metric='进入模拟重点大学通道的比例（%）', series=SER_ZH,
           interval='各消退区间内拟合设定的中位数与第5–95百分位区间'), cs, zc)

# ---- inputs
I = N['inputs']
arms = [('ref', 'Reference', 'Reference', '基准情形', '342 个拟合设定的基准结果。'),
        ('nohome', 'Remove wealth-linked home inputs', None, '去掉与财富挂钩的家庭投入', None), ('nozone', 'Remove neighborhood teacher gradient', None, '去掉社区之间的教师差距', None),
        ('nopre', 'Remove pre-gate tutoring effects', None, '去掉中考前补习的效果', None), ('all3', 'Remove all three early inputs', None, '同时去掉三项早期投入', None),
        ('nopost', 'Remove post-gate paid channels', None, '去掉中考后的付费渠道', None), ('noreband', 'Turn off later class reassignment', None, '关闭高二重新分班', None)]
cs, zc = [], []
for key, en, _, zh, zcap in arms:
    if key == 'ref':
        cs.append(dict(label=en, values=[v3(I['ref'][0]), v3(I['ref'][1])], caption='Reference: the 342 fitted settings with every input on.')); zc.append((zh, '基准：342 个拟合设定，所有投入保持开启。'))
    else:
        dp = I[key][2]
        cs.append(dict(label=en, values=[v3(I[key][0]), v3(I[key][1])], caption=f'Median paired change for poorer pupils: {sgn(dp)} percentage points.'))
        zc.append((zh, f'贫困学生的配对变化中位数：{sgn(dp)} 个百分点。'))
dp = {a: I[a][2] for a in ('nohome', 'nozone', 'nopre', 'nopost', 'all3', 'noreband')}
topic('inputs',
      dict(label='Which inputs matter for poorer pupils',
           description=f'Each input is switched off in turn on the same 342 fitted settings and cohorts. Removing wealth-linked home inputs lifts poorer pupils by {f1(dp["nohome"])} points, the neighborhood teacher gradient by {f1(dp["nozone"])}, post-gate paid tutoring by {f1(dp["nopost"])} and pre-gate tutoring by {f1(dp["nopre"])}.',
           metric='Share securing a university proxy place (%)', series=SER, domain=[0, 100], interval=INT_SET, default=0),
      dict(label='哪些投入对贫困学生影响最大？',
           description=f'在同样的 342 组拟合设定和队列上逐项关闭各项投入：去掉与财富挂钩的家庭投入使贫困学生的通道率上升 {f1(dp["nohome"])} 个百分点，去掉社区师资差距上升 {f1(dp["nozone"])} 个，去掉中考后付费渠道上升 {f1(dp["nopost"])} 个，去掉中考前补习上升 {f1(dp["nopre"])} 个。',
           metric='进入模拟重点大学通道的比例（%）', series=SER_ZH, interval=INT_SET_ZH), cs, zc)

# ---- restriction
R = N['restriction']; LV = ['0.5', '1.0', '2.0', '3.0', '4.0']
LABN = {'0.5': '0.5×', '1.0': '1× (as fitted)', '2.0': '2×', '3.0': '3×', '4.0': '4×'}
cs, zc = [], []
for lv in LV:
    (g0, g1) = R[lv]
    cap = (f'Paired change for poorer local pupils in the top ability tenth, in percentage points. Both arms use the same 40% aggregate cut in expected early take-up. '
           f'5th–95th percentile across settings: {sgn(g0[1])} to {sgn(g0[2])} (equally borne), {sgn(g1[1])} to {sgn(g1[2])} (mostly evaded).')
    zcap = (f'贫困高能力本地生（能力前 10%）的配对变化，单位为百分点。两组对早期补习预期参与率的总削减幅度相同，均为 40%。各设定间第5–95百分位：{sgn(g0[1])} 至 {sgn(g0[2])}（均等承担），{sgn(g1[1])} 至 {sgn(g1[2])}（富裕家庭基本规避）。')
    cs.append(dict(label=f'Tutoring score gains {LABN[lv]} the fitted size', values=[[r6(g0[0]), None, None], [r6(g1[0]), None, None]], caption=cap))
    zc.append(('补习提分幅度等于拟合值' if lv == '1.0' else f'补习提分幅度为拟合值的 {lv.rstrip("0").rstrip(".") if "." in lv else lv} 倍', zcap))
topic('restriction',
      dict(label='What if tutoring is restricted', description='The effect depends on the size of tutoring gains and whether wealthier families retain access. Each setting’s own pre-gate and post-gate gains are scaled together.',
           metric='Mean change in university proxy rate (percentage points)', series=['Cut equally borne', 'Mostly evaded by richer families'], domain=[-1.5, 1.5],
           interval='Mean across the 342 fitted settings', default=1, parameter='BAN_GRAD', line=0),
      dict(label='如果限制校外补习会怎样？', description='限制政策的效果取决于补习的提分幅度，以及富裕家庭是否能够规避限制。每组设定自己的中考前与中考后补习提分幅度一并按倍数缩放。',
           metric='贫困高能力生重点大学通道率平均变化（百分点）', series=['各群体均等削减', '富裕家庭基本规避'], interval='342 组拟合设定的均值'), cs, zc)

# ---- ranks
K = N['ranks']; RL = ['0.5', '1.0', '2.0', '3.0', '4.0']
LABR = {'0.5': '0.5× fitted effect', '1.0': '1× fitted effect · central', '2.0': '2× fitted effect', '3.0': '3× fitted effect · stress', '4.0': '4× fitted effect · stress'}
LABRZ = {'0.5': '0.5 倍拟合效果', '1.0': '1 倍拟合效果 · 中心情形', '2.0': '2 倍拟合效果', '3.0': '3 倍拟合效果 · 压力测试', '4.0': '4 倍拟合效果 · 压力测试'}
cs, zc = [], []
nab = int(K['1.0']['n_able'])
for lv in RL:
    cs.append(dict(label=LABR[lv], values=[v3(K[lv]['all'])], caption=f'Poorer local-hukou pupils in the top talent tenth, about {nab:,} per cohort. Rank changes are calculated with school and track placements fixed. Tutoring and full-time gains scaled to the stated multiple of each setting’s own fitted size.'))
    zc.append((LABRZ[lv], f'本地户籍、能力前 10% 的贫困学生，每个队列约 {nab:,} 人。排位变化在学校与轨道分配固定的前提下计算。补习与全日制提分幅度按各设定自身拟合值的指定倍数缩放。'))
topic('ranks',
      dict(label='Who moves down a rank band', description=f'With placements held fixed, subtract richer families’ modeled tutoring and full-time gains. At the fitted effect about {K["1.0"]["all"][0]:.0f} in 100 poorer high-ability pupils move down at least one band; the share grows quickly as tutoring is assumed to help more ({K["4.0"]["all"][0]:.0f} in 100 at four times the fitted effect).',
           metric='Poorer high-ability pupils moved down (%)', series=['Share moving down at least one band'], domain=[0, 35], interval=INT_SET, default=1, parameter='PRE_EFF'),
      dict(label='谁会被挤落排位档次？', description=f'在学校与班级分配固定的前提下，扣除富裕家庭的模拟补习与全日制加分，观察贫困高能力生排位下滑的比例。在拟合效果下，每 100 名贫困高能力生约有 {K["1.0"]["all"][0]:.0f} 人至少下滑一个排位档次；随着假定的补习效果增大，比例迅速上升（四倍拟合效果时约 {K["4.0"]["all"][0]:.0f} 人）。',
           metric='至少下滑一个排位档次的贫困高能力生比例（%）', series=['至少下滑一档的比例'], interval=INT_SET_ZH), cs, zc)

# ---- participation topics
P = N['part']
CASES = [('main', 'Fitted settings (all 342)', '拟合设定（全部 342 组）', None, None),
         ('no_restriction', 'Without the 2021 restriction', '没有 2021 年限制政策', 'Every setting rerun with the 2021 cut in pre-gate tutoring switched off (BAN_RED = 0).', '每组设定都在关闭 2021 年中考前补习削减（BAN_RED = 0）的情况下重新运行。'),
         ('term_low', 'Lowest third on term-time tutoring input', '学期内补习输入最低的三分之一', f'114 settings whose term-time tutoring input (TERM_SHARE) is at most {P["term_thirds"][0]*100:.1f}%.', f'114 组设定，学期内补习输入（TERM_SHARE）不超过 {P["term_thirds"][0]*100:.1f}%。'),
         ('term_high', 'Highest third on term-time tutoring input', '学期内补习输入最高的三分之一', f'114 settings whose term-time tutoring input (TERM_SHARE) is at least {P["term_thirds"][1]*100:.1f}%.', f'114 组设定，学期内补习输入（TERM_SHARE）不低于 {P["term_thirds"][1]*100:.1f}%。'),
         ('hol_low', 'Lowest third on holiday tutoring input', '假期补习输入最低的三分之一', f'114 settings whose holiday tutoring input (HOL_SHARE) is at most {P["hol_thirds"][0]*100:.1f}%.', f'114 组设定，假期补习输入（HOL_SHARE）不超过 {P["hol_thirds"][0]*100:.1f}%。'),
         ('hol_high', 'Highest third on holiday tutoring input', '假期补习输入最高的三分之一', f'114 settings whose holiday tutoring input (HOL_SHARE) is at least {P["hol_thirds"][1]*100:.1f}%.', f'114 组设定，假期补习输入（HOL_SHARE）不低于 {P["hol_thirds"][1]*100:.1f}%。')]
GEN = 'Share of pupils tutored; medians across the settings in each case. Other sampled inputs also vary. Before the zhongkao the denominator is the whole cohort; after it, academic-track pupils (any term-time or holiday tutoring).'
GENZ = '补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。'
def part_topic(id_, series, series_zh, keys, en_label, zh_label, en_desc, zh_desc, metric, metric_zh):
    cs, zc = [], []
    for cid, lab, labz, cap, capz in CASES:
        cs.append(dict(label=lab, id=cid, values=[v3(P[cid][kk]) for kk in keys], caption=(cap + ' ' if cap else '') + GEN))
        zc.append((labz, (capz + ' ' if capz else '') + GENZ))
    topic(id_, dict(label=en_label, description=en_desc, metric=metric, series=series, domain=[0, 100], interval=INT_SET, default=0),
          dict(label=zh_label, description=zh_desc, metric=metric_zh, series=series_zh, interval=INT_SET_ZH), cs, zc)
Pm, Pr = P['main'], P['no_restriction']
part_topic('grade', ['Before the zhongkao, all pupils', 'After the zhongkao, academic-track pupils'], ['中考前（全部学生）', '中考后（普通高中学术轨）'], ['pre', 'post'],
           'Tutoring participation before and after the zhongkao', '中考前后的补习参与率',
           f'In the fitted settings about {Pm["pre"][0]:.0f} in 100 pupils are tutored before the zhongkao and about {Pm["post"][0]:.0f} in 100 academic-track pupils after it. Without the 2021 restriction the pre-zhongkao share would be about {Pr["pre"][0]:.0f} in 100.',
           f'在拟合设定中，中考前约有 {Pm["pre"][0]:.0f}% 的学生接受补习，中考后普通高中学术轨学生约有 {Pm["post"][0]:.0f}%。若没有 2021 年的限制政策，中考前的比例约为 {Pr["pre"][0]:.0f}%。',
           'Participation (%)', '补习参与率（%）')
part_topic('calendar', ['Boarders, term time', 'Day pupils, term time', 'Boarders, any holiday'], ['住校生（学期内）', '走读生（学期内）', '住校生（寒暑假任一时段）'], ['term_board', 'term_day', 'hol_board'],
           'Boarding and the tutoring calendar', '住校制度与补习“时间景观”',
           f'Compares boarders and day pupils in term time with boarders in the holidays. In the fitted settings about {Pm["term_board"][0]:.0f} in 100 boarders tutor in term time, about {Pm["term_day"][0]:.0f} in 100 day pupils do, and about {Pm["hol_board"][0]:.0f} in 100 boarders tutor in some holiday.',
           f'对比住校生与走读生在学期内的补习参与率，以及住校生在寒暑假的参与率。在拟合设定中，学期内补习的住校生约占 {Pm["term_board"][0]:.0f}%，走读生约占 {Pm["term_day"][0]:.0f}%，寒暑假任一时段补习的住校生约占 {Pm["hol_board"][0]:.0f}%。',
           'Participation (%)', '分时段补习参与率（%）')
part_topic('wealth', ['Poorer local academic-track pupils', 'Richer local academic-track pupils'], ['本地收入后40%学术轨学生', '本地收入前40%学术轨学生'], ['post_poor', 'post_rich'],
           'Who buys tutoring', '哪些家庭在购买校外补习？',
           f'After the zhongkao, about {Pm["post_rich"][0]:.0f} in 100 academic-track pupils from the richest 40% of local families tutor, against about {Pm["post_poor"][0]:.0f} in 100 from the poorest 40%.',
           f'中考后，本地收入前 40% 家庭的学术轨学生约有 {Pm["post_rich"][0]:.0f}% 补习，收入后 40% 家庭约为 {Pm["post_poor"][0]:.0f}%。',
           'Participation after the zhongkao (%)', '中考后补习参与率（%）')

# ---- fulltime
cs, zc = [], []
FT = [('All 342 fitted settings', '全部 342 组拟合设定', 'main', None, None),
      ('Lowest third on full-time share', '全日制比例输入最低的三分之一', 'ft_low', f'114 settings whose full-time share (FT_SHARE) is below {P["ft_thirds"][0]*100:.1f}% of the cohort.', f'114 组设定，全日制比例（FT_SHARE）低于队列的 {P["ft_thirds"][0]*100:.1f}%。'),
      ('Middle third on full-time share', '全日制比例输入居中的三分之一', 'ft_mid', f'114 settings whose full-time share (FT_SHARE) is {P["ft_thirds"][0]*100:.1f}% to {P["ft_thirds"][1]*100:.1f}% of the cohort.', f'114 组设定，全日制比例（FT_SHARE）为队列的 {P["ft_thirds"][0]*100:.1f}% 至 {P["ft_thirds"][1]*100:.1f}%。'),
      ('Highest third on full-time share', '全日制比例输入最高的三分之一', 'ft_high', f'114 settings whose full-time share (FT_SHARE) is above {P["ft_thirds"][1]*100:.1f}% of the cohort.', f'114 组设定，全日制比例（FT_SHARE）高于队列的 {P["ft_thirds"][1]*100:.1f}%。')]
for lab, labz, key, cap, capz in FT:
    cs.append(dict(label=lab, values=[v3(P[key]['ft']), v3(P[key]['ft_cand'])], caption=(cap + ' ' if cap else '') + 'Counts per 40,000-pupil cohort; medians and 5th–95th percentiles across settings. Candidates are academic pupils in the weaker half whose family could pay the annual fee for less than half of its income.'))
    zc.append((labz, (capz + ' ' if capz else '') + '每 40,000 人队列中的人数；各设定的中位数与第5–95百分位。候选者指家庭支付年费不超过收入一半的、较弱一半的学术轨学生。'))
topic('fulltime',
      dict(label='How many pupils take full-time tutoring', description=f'In the final model the full-time route is an input: a share of the cohort (FT_SHARE, 0–5%) filled from affordable candidates. In the fitted settings a median of about {P["main"]["ft"][0]:,.0f} pupils per 40,000 take it, drawn from about {P["main"]["ft_cand"][0]:,.0f} candidates. The model has no premium one-to-one market.',
           metric='Pupils per 40,000-pupil cohort', series=['Pupils in full-time preparation', 'Affordable candidates'], domain=[0, 2800], interval=INT_SET, default=0, parameter='FT_SHARE'),
      dict(label='有多少学生接受全日制补习？', description=f'在最终模型中，全日制路线是一项输入：队列中的一定比例（FT_SHARE，0–5%）从付得起学费的候选者中选出。在拟合设定中，每 40,000 人中位数约 {P["main"]["ft"][0]:,.0f} 人接受全日制备考，候选者约 {P["main"]["ft_cand"][0]:,.0f} 人。模型中没有高端一对一市场。',
           metric='每40,000人队列中的人数', series=['全日制备考学生', '付得起的候选者'], interval=INT_SET_ZH), cs, zc)

# ---- schools
Sc = N['schools']
topic('schools',
      dict(label='Does the school inventory change access', description='The poorer group’s median is similar in the stylized and compiled-campus variants, on the same 342 settings.',
           metric='Share securing a university proxy place (%)', series=SER, domain=[0, 100], interval=INT_SET, default=0, parameter='SCHOOLS'),
      dict(label='引入216所真实校区清单是否改变结论？', description='在同样的 342 组设定上，简化学校设定与基于广州 216 所校区的设计，贫困群体的中位数结果非常接近。', metric='进入模拟重点大学通道的比例（%）', series=SER_ZH, interval=INT_SET_ZH),
      [dict(label='Stylized school design', values=[v3(Sc['stylized'][0]), v3(Sc['stylized'][1])], caption='Stylized public schools with the academic share adjusted to match the campus arm (within 0.002). Multiple institutional and school inputs differ; campus plans and bed counts are provisional.'),
       dict(label='216-campus design', values=[v3(Sc['campus'][0]), v3(Sc['campus'][1])], caption='The 216 compiled campuses on a 151,000-pupil cohort; any family able to pay may take a private place. Campus plans and bed counts are provisional.')],
      [('简化的学校设计', '简化的公办学校设定，学术轨比例调整到与校区设计一致（误差在 0.002 以内）。多项制度与学校输入不同；校区招生计划与床位数为暂定。'),
       ('216 个校区的设计', '基于 216 个已汇编校区、151,000 人的队列；任何付得起的家庭都可选择民办学位。校区招生计划与床位数为暂定。')])
# ---- skills
Sk = N['skills']
cs, zc = [], []
for w in ('0.0', '0.125', '0.25', '0.375', '0.5'):
    wl = '0' if w == '0.0' else w
    cs.append(dict(label=f'Additional skill weight {wl}', values=[v3(Sk[w]['c10'][0]), v3(Sk[w]['both10'][0])],
                   caption='The fitted design uses zero extra weight. Here pupils selected for high measured inputs gain as those same inputs receive more weight.'))
    zc.append((f'额外能力权重 {wl}', '拟合设计对额外能力赋予零权重。此处，随着这些被测量的投入获得更大权重，凭这些投入入选的学生受益。'))
topic('skills',
      dict(label='What if a second skill also counts', description='Change the assumed weight of an additional noncognitive skill in the simulation. Poorer local pupils only; medians across the 342 fitted settings.',
           metric='Poorer local pupils securing a university proxy place (%)', series=['Top tenth in cognitive ability', 'Top tenth in both skills'], domain=[0, 100], interval=INT_SET, default=0, parameter='N_WEIGHT'),
      dict(label='如果纳入第二项非认知能力权重会怎样？', description='主模型对额外非认知能力赋予零权重；此处展示逐步提高其权重后的敏感性变化。仅限贫困本地生；数字为 342 组拟合设定的中位数。',
           metric='贫困本地生进入重点大学通道的比例（%）', series=['认知能力前10%', '双项能力均在前10%'], interval=INT_SET_ZH), cs, zc)
# ---- hukou
HK = [('Public academic', '公办普通高中', 'nh_public'), ('Private academic', '民办普通高中', 'nh_private'), ('Modeled exit', '模型中的退出', 'nh_exit'), ('Vocational', '职业教育', 'nh_vocational')]
cap_h = 'Denominator is pupils without local hukou in the simulated cohort. Separate medians across settings can sum to a number other than 100.'
cap_hz = '分母是模拟队列中没有本地户籍的学生。各路径在不同设定间的中位数相加后可能不等于 100。'
topic('hukou',
      dict(label='Where pupils without local registration go', description='Registration restrictions affect access to public academic places, and the model uses different assumed routes for nonlocal pupils.',
           metric='Share of pupils without local hukou (%)', series=['Nonlocal pupils'], domain=[0, 75], interval=INT_SET, default=0, parameter='NONHUKOU'),
      dict(label='非本地户籍学生的升学分流去向', description='户籍名额限制影响公办普高录取，此处展示模型中非本地户籍学生在四类路径间的分布。', metric='占非本地户籍学生的比例（%）', series=['非本地户籍学生'], interval=INT_SET_ZH),
      [dict(label=a, values=[v3(N[c])], caption=cap_h) for a, _, c in HK], [(b, cap_hz) for _, b, _ in HK])
# ---- boarding-home
H = N['home']
def hcase(key, lab, zh, cap, zcap):
    return dict(label=lab, values=[v3(H[key]['poor']), v3(H[key]['rich'])], caption=cap), (zh, zcap)
pc = lambda x: f'{x*100:.0f}%'
rows = [hcase('drawn', 'Fitted settings: family input after the zhongkao as drawn', '拟合设定：中考后的家庭投入按各设定抽取值',
              f'The 342 fitted settings with their own drawn family input after the zhongkao (day pupils regain 0–100% of the faded home advantage; boarders get 0–50% of that). Median same-score richer-to-poorer ratio {H["drawn"]["S"]:.2f}; below 1 in {pc(H["drawn"]["S_below_1"])} of settings.',
              f'342 组拟合设定，中考后的家庭投入取各自抽取的数值（走读生恢复已消退家庭优势的 0–100%，住校生得到其中的 0–50%）。同分数下富贫机会比的中位数为 {H["drawn"]["S"]:.2f}；在 {pc(H["drawn"]["S_below_1"])} 的设定中低于 1。'),
        hcase('principal', 'No family input after the zhongkao', '中考后没有家庭投入',
              f'Same 342 settings and cohorts with the continuing family input switched off. Median same-score richer-to-poorer ratio {H["principal"]["S"]:.2f}; below 1 in {pc(H["principal"]["S_below_1"])} of settings.',
              f'同样的 342 组设定和队列，关闭中考后持续的家庭投入。同分数下富贫机会比的中位数为 {H["principal"]["S"]:.2f}；在 {pc(H["principal"]["S_below_1"])} 的设定中低于 1。'),
        hcase('boarders_cut', 'Full family input, boarders cut off from it', '完整的家庭投入，但住校生得不到',
              f'Day pupils keep their whole home advantage; boarders (84.6%) keep none of the restored part. Median same-score richer-to-poorer ratio {H["boarders_cut"]["S"]:.2f}; below 1 in {pc(H["boarders_cut"]["S_below_1"])} of settings.',
              f'走读生保留全部家庭优势；住校生（84.6%）得不到恢复的那一部分。同分数下富贫机会比的中位数为 {H["boarders_cut"]["S"]:.2f}；在 {pc(H["boarders_cut"]["S_below_1"])} 的设定中低于 1。'),
        hcase('all_home', 'Full family input, every pupil lives at home', '完整的家庭投入，所有学生走读',
              f'No boarding: every pupil keeps the whole home advantage through senior high. Median same-score richer-to-poorer ratio {H["all_home"]["S"]:.2f}; below 1 in {pc(H["all_home"]["S_below_1"])} of settings.',
              f'没有住校：每名学生在高中阶段都保留全部家庭优势。同分数下富贫机会比的中位数为 {H["all_home"]["S"]:.2f}；在 {pc(H["all_home"]["S_below_1"])} 的设定中低于 1。')]
gp = H['gap_allhome_minus_boarders_cut_pp']
topic('boarding-home',
      dict(label='Does family support keep mattering in senior high',
           description=f'The fitted settings draw how much family help continues after the zhongkao and how much of it boarders keep. These runs set it to zero, to full for day pupils only, and to full for everyone at home. With most pupils boarding, results move little; if every pupil lived at home, the able-pupil gap would be a median {gp[1]:.1f} points wider than with boarders cut off (5th–95th percentile {gp[0]:.1f} to {gp[2]:.1f}).',
           metric='Share securing a university proxy place (%)', series=SER, domain=[0, 100], interval=INT_SET, default=0, parameter='HOME_HS'),
      dict(label='高中阶段家庭支持是否仍然重要？',
           description=f'拟合设定会抽取中考后家庭帮助持续多少、住校生能保留多少。这些模拟分别把它设为零、只对走读生完整保留、以及所有学生都走读并完整保留。多数学生住校时结果变化不大；若所有学生都走读，高能力学生的差距比住校生得不到家庭投入时中位数宽 {gp[1]:.1f} 个百分点（第5–95百分位 {gp[0]:.1f} 至 {gp[2]:.1f}）。',
           metric='进入模拟重点大学通道的比例（%）', series=SER_ZH, interval=INT_SET_ZH), [r[0] for r in rows], [r[1] for r in rows])

# remove the legacy topic (comparison with the earlier simplified model)
data.pop('ranks-legacy', None)
order = ['access', 'extremes', 'fairness', 'fade', 'inputs', 'restriction', 'ranks', 'grade', 'calendar', 'wealth', 'fulltime', 'schools', 'skills', 'hukou', 'boarding-home', 'fitted']
assert set(order) == set(data), set(data) ^ set(order)
data = {kk: data[kk] for kk in order}
json.dump(data, open(f'{out}/data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(ZH, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zh_topics_342.json'), 'w'), ensure_ascii=False)

# ---- parameter-sweep.json: the 342 fitted settings
cols = ['DECAY', 'HOME', 'TEACH_ZONE', 'PRE_EFF', 'BAN_GRAD']
rows = [[float(r['in_' + c]) for c in cols] + [float(r.rev26_T), float(r.rev26_poor40)] for _, r in k.iterrows()]
json.dump({'columns': cols + ['T', 'floor10_poor40'], 'rows': rows, 'n': len(rows),
           'source': 'rev26_results_0_20480.csv; the 342 settings with rev26_accepted4 = 1 and local_demand < 0.9'}, open(f'{out}/parameter-sweep.json', 'w'), separators=(',', ':'))
# ---- story_paths.json
json.dump(json.load(open(story)), open(f'{out}/story_paths.json', 'w'), separators=(',', ':'))
print('ok', {kk: len(v['cases']) for kk, v in data.items()}, 'fade bands', bandn)
