#!/usr/bin/env python3
"""Rebuild the Explorer's assumptions register on the final model.

Ranges and fixed values come from the paper's Tables B1-B8 (as served in paper.html) and from which inputs the saved design
actually samples (the in_* columns of rev26_results_0_20480.csv). Entries for the household-choice model, which the final model
does not contain, are dropped. Wording that referred to earlier revisions or the 1,024-run design is rewritten.
Usage: build_assumptions_342.py PAPER.html RES.csv OLD_ASSUMPTIONS.json OUT_ASSUMPTIONS.json
"""
import html, json, re, sys
import pandas as pd

paper, res, src, path = sys.argv[1:5]
cols = set(pd.read_csv(res, nrows=1).columns)
sampled_ids = {c[3:] for c in cols if c.startswith('in_')}
old = json.load(open(src))
rows = {}
s = open(paper).read()
for m in re.finditer(r'<table.*?</table>', s, re.S):
    t = m.group(0)
    cap = re.findall(r'Table (B\d)\.', s[max(0, m.start() - 400):m.start()] + t)
    if not cap or cap[-1] == 'B8': continue
    for r in re.findall(r'<tr.*?</tr>', t, re.S)[1:]:
        c = [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)]
        ids = [i.strip() for i in c[0].split(',')]
        val = c[2]
        vals = [v.strip() for v in val.split(';')] if ';' in val and len(val.split(';')) == len(ids) else [val] * len(ids)
        for i, v in zip(ids, vals):
            rows[i] = dict(table=cap[-1], plain=c[1], value=v, source=c[3], reports=c[4] if cap[-1] != 'B7' else '', status=c[5] if len(c) > 5 and cap[-1] != 'B7' else c[-1])

def zhv(v):
    v = v.replace(' to ', ' 至 ').replace(' SD', ' 个标准差').replace('/yr', '/年').replace('Top ', '前 ').replace(' each', '（各）')
    for a, b in (('No (code default on; the main design sets it off)', '否（代码默认开启；主设计将其关闭）'), ('(0.5, 0.75 in checks)', '（检验中取 0.5、0.75）'), ('(0–0.2 extension)', '（扩展中取 0–0.2）'),
                 ('(151,000 in checks)', '（检验中为 151,000）'), ('As drawn', '按各设定抽取'), ('On/off', '开/关')):
        v = v.replace(a, b)
    return {'Off': '关闭', 'On': '开启'}.get(v, v)

SAMPLED_EN, SAMPLED_ZH = 'Varies by setting', '各设定不同'
out = []
mism = []
for r in old:
    if r['model'] == 'Revised tutoring choice': continue
    r = dict(r); r['model'] = 'Final Guangzhou model'
    if r['group'] == 'Tutoring and household choices': r['group'] = 'Tutoring and full-time preparation'
    i = r['id']
    if i in rows:
        t = rows[i]; v = t['value']; is_range = bool(re.search(r'\d\s*(–|to)\s*[−\-]?\d', v)); samp = i in sampled_ids
        if is_range != samp and i not in ('QF_CUT', 'QF_BASIS', 'BOARD_PEER', 'BOARD_LAG', 'COMP_EFF'): mism.append((i, v, samp))
        if samp:
            r.update(value=SAMPLED_EN, value_zh=SAMPLED_ZH, range=f'{v}; drawn independently and uniformly across the 20,480 settings (342 retained)',
                     range_zh=f'{zhv(v)}；在 20,480 组设定中独立均匀抽取（保留 342 组）')
        else:
            extra = ' Bracketed values are used in checks or extensions.' if '(' in v else ''
            extra_zh = '括号内的取值用于检验或扩展。' if '(' in v else ''
            r.update(value=v, value_zh=zhv(v), range='Fixed in every setting.' + extra, range_zh='所有设定中固定。' + extra_zh)
    out.append(r)
byid = {r['id']: r for r in out}

def P(i, **kw): byid[i].update(kw)
P('n', value='40,000', value_zh='40,000', range='Fixed at 40,000 in every setting; 151,000 in the full-size campus and robustness checks', range_zh='所有设定中固定为 40,000；整校区与稳健性检验中为 151,000',
  description='Synthetic cohort size is distinct from an observed pupil count. The standalone Python function defaults to 60,000; all 20,480 settings use 40,000.',
  description_zh='模拟队列的规模与真实观察到的学生人数是两回事。独立运行的程序默认为 60,000 人；全部 20,480 组设定均使用 40,000 人。')
P('seed', value='Saved per setting', value_zh='每组设定单独保存', range='Each setting has its own saved seed (design seed 1122026, saved in rev26_results_0_20480.csv)', range_zh='每组设定都有各自保存的种子（设计种子 1122026，保存在 rev26_results_0_20480.csv 中）')
P('HOME_HS', basis='Share of the faded home advantage restored by continuing family input; unmeasured. Zero removes continuing family input.', basis_zh='持续的家庭投入补回已消退家庭优势的比例；未经测量。取零表示没有持续的家庭投入。')
P('BOARD_SHARE', value='84.6%', value_zh='84.6%', range='Fixed in every setting; 0% in the every-pupil-at-home comparison', range_zh='所有设定中固定；在“所有学生都走读”的对照中为 0%',
  description='Probability that a pupil boards in senior high. It limits continuing family input and sets each pupil’s term-time tutoring demand (boarders once, day pupils three times).',
  description_zh='学生在高中住校的概率。它限制持续的家庭投入，并决定每名学生的学期内补习需求（住校生一倍，走读生三倍）。')
P('ELITE', range='Fixed at 10% in every setting', range_zh='所有设定中固定为 10%')
P('PEER', basis='Model score units. Broad independent ranges are sensitivity choices.', basis_zh='模型分数单位。各自独立的宽范围属于敏感性设定。')
P('GROW', basis='Open guess; swept from 0.25 to 0.75.', basis_zh='未经测量的猜测；在 0.25 至 0.75 之间扫描。',
  description='Senior-school skill increment per unit of the growth base. The base is latent talent, or, with the compounding weight (see “How much early skill compounds”), a mix of talent and skill at 15.',
  description_zh='高中阶段，增长基数每高一个单位，技能增加的量。增长基数是潜在天赋；若设置了“早期技能的累积程度”，则是天赋与 15 岁技能的混合。')
P('DYN_COMP', description='Weight of skill already gained at 15, relative to talent, in what later growth builds on. At 0, only talent grows and a head start can only fade. At 1, growth builds on skill at 15, so a head start compounds. The input that, together with the fade rate, decides whether richer pupils are ahead at the same entrance score.',
  description_zh='在后期增长所依据的基础中，15 岁时已有技能相对于天赋所占的权重。取 0 时只有天赋在增长，先发优势只会消退；取 1 时增长建立在 15 岁时的技能之上，先发优势会不断累积。它与消退速度一起，决定分数相同时富裕学生是否领先。')
P('DECAY', description='Fraction of the pre-entrance head start that fades by the later high-school stage. The junior-school teacher and early-tutoring parts fade at this rate; the home part fades at its own rate, this rate times the home fade ratio (HOME_FADE_RATIO).',
  description_zh='中考前的先发优势到高中后期消退的比例。初中教师和中考前补习两部分按此速度消退；家庭部分按自己的速度消退，即此速度乘以家庭消退比值（HOME_FADE_RATIO）。')
P('DECAY_HOME', value='This rate times the home fade ratio', value_zh='早期优势消退比例乘以家庭消退比值',
  range='The share of early advantages that fades, multiplied by the home fade ratio (HOME_FADE_RATIO), drawn from 0 to 1', range_zh='早期优势的消退比例乘以家庭消退比值（HOME_FADE_RATIO），后者在 0 到 1 之间抽取',
  description='Share of the home part of the head start lost by senior high. The teacher and early-tutoring parts fade at the common rate. Each fitted setting is paired with a single-fade-rate version to isolate the effect.')
P('NH_TALENT', value='Off in every setting (code default on)', value_zh='所有设定中关闭（代码默认开启）', range='Switch; not swept', range_zh='开关；未做扫描')
P('PRE_EFF', description='Initial-skill gain for a pupil taking pre-gate tutoring, measured in standard deviations of the exam score itself (the model scales it by the score spread), so the stated size matches the test-score evidence.',
  description_zh='参加中考前补习的学生所获得的起始水平提升，以考试成绩本身的标准差衡量（模型按成绩离散程度换算），因此所述幅度与测试成绩研究的口径一致。')
P('BOARD', range='Boarding or day school', range_zh='住校制或走读制学校',
  description='Day schools triple the term tutoring probability scale: the per-pupil boarding flag that limits continuing family input also sets each pupil’s term tutoring demand (boarders once, day pupils three times). The separate school-roster scenario uses school bed capacity ratios.',
  description_zh='走读制学校的学期内补习概率规模是住校制的三倍：限制持续家庭投入的同一个逐生住校标记，也决定每名学生的学期内补习需求（住校生一倍，走读生三倍）。另一套学校名册情景则使用各校的床位比例。')
P('POST_EFF', description='Gaokao-skill gain per term or holiday tutoring episode, measured in standard deviations of the exam score itself (the model scales it by the score spread), so the stated size matches the test-score evidence.',
  description_zh='每参加一次学期内或假期补习，高考技能的提升幅度，以考试成绩本身的标准差衡量（模型按成绩离散程度换算），因此所述幅度与测试成绩研究的口径一致。')
P('ART_BONUS', description='Additive effective-score advantage for the art route, in standard deviations of the gaokao score.', description_zh='艺考路线额外加到有效分数上的数值，以高考分数的标准差为单位。')
P('HK_BONUS', description='Additive effective-score advantage for the joint-exam route, in standard deviations of the gaokao score.', description_zh='联招路线额外加到有效分数上的数值，以高考分数的标准差为单位。')
P('MED_INCOME', basis='Official statistic plus derivation (paper Table B1)', basis_zh='官方统计加推算（论文表 B1）', value='¥163,000 per year', value_zh='每年 163,000 元')
P('REBAND', value='On', value_zh='开启', range='On in every setting; off in one saved comparison', range_zh='所有设定中开启；一项已保存的对照中关闭')
P('HS_TEACH_SD', value='= TEACH_SD', value_zh='= TEACH_SD', range='Equal to the junior teacher spread in every setting', range_zh='所有设定中都等于初中教师质量的离散程度')
P('N_WEIGHT', value='0', value_zh='0', range='Off (0) in every setting; 0, 0.125, 0.25, 0.375 and 0.50 in the extension runs', range_zh='所有设定中关闭（0）；扩展运行中取 0、0.125、0.25、0.375 和 0.50',
  description='Senior-high gain per unit of noncognitive skill. The baseline sets this to zero.', description_zh='非认知能力每增加一个单位，高中阶段增长的幅度。基准设计把它设为零。')
P('v5_later_learning', description='School value added and class effects are added to initial talent, the retained early advantage and later growth. Later growth builds on talent alone or on a mix of talent and skill at 15 (the compounding weight). The optional noncognitive term appears only in senior high school.',
  description_zh='学校增值和班级效果，加在初始天赋、保留下来的早期优势和后期增长之上。后期增长只建立在天赋上，或建立在天赋与 15 岁技能的混合之上（累积权重）。可选的非认知能力项只出现在高中阶段。')
P('v5_university_capacity', range='Fixed target; 4,000 in 40,000-pupil cohorts',
  description='Admission is based on final effective score. The original code admits all tied at the cutoff; the cut-off sweep tests capacity at the top 5%, 10%, 15% and 20% of the cohort. Alternative routes change who enters the pool.',
  description_zh='录取依据最终有效分数。原始代码会把与分数线持平的学生全部录取；分数线扫描在队列前 5%、10%、15% 和 20% 处检验名额总量。其他升学路线会改变进入竞争池的人群。', range_zh='目标固定；在 40,000 人的队列中为 4,000')
P('v5_legacy_spending', name='Five-year spending proxy', name_zh='五年补习开支（近似）',
  description='Multiply each participation indicator by this amount and add. Assumes early purchases for three years and senior purchases for two years.',
  description_zh='把每一项参与指标乘以这个金额后相加。假定中考前三年和高中两年都有购买。')
P('v5_design', name='Sampling design', name_zh='抽样设计', value='20,480 independent parameter settings, 40,000 pupils each; 342 retained on four calibration targets and a local-demand screen',
  value_zh='20,480 组独立的参数设定，每组 40,000 名学生；按四项校准目标和本地需求筛查保留 342 组', range='42 uniformly sampled independent inputs', range_zh='42 个均匀抽样的独立输入')
P('v5_campus_assumptions', description='Uses observed cutoff ordering where available and ownership medians where missing. The sampled ranges include school-quota values below 50% and nonlocal cap values above some cited 2026 district limits.',
  description_zh='有观察到的录取分数线顺序时就用它，缺失时用办学性质的中位数补齐。抽样范围包括低于 50% 的学校指标比例，以及高于 2026 年某些已引用区级上限的非本地户籍上限。')
for i in ('TUT_TAL_SLOPE', 'EFF_SLOPE'):
    pass
P('TUT_TAL_SLOPE', basis=byid['TUT_TAL_SLOPE']['basis'])

# new entries from the paper's tables
NEW = {
 'INC_SIGMA': ('Population and household resources', 'MED_INCOME', '家庭收入对数的离散程度', '各家庭收入对数的标准差。依据《广州统计年鉴》的五等分收入数据（2021 年最高与最低相差约 3.37 倍）与分组基尼系数的下限；2026 年基尼系数在 0.30–0.33 之间较为合理，对应对数正态的 sigma 为 0.48–0.58。', '官方统计加推算'),
 'KG_SHARE': ('Population and household resources', 'MINBAN_PEN', '收费幼儿园在读儿童的比例', '广州市教育局 2025 年统计公报：普惠性幼儿园在园儿童占 91.26%，非普惠性占 8.74%。', '官方统计'),
 'KG_EFF': ('Population and household resources', 'MINBAN_PEN', '优质幼儿园的优势在 15 岁时还剩多少', '文献给出的上下界；优势能否持续到 15 岁没有证据，属猜测。', '文献界限；能否持续到 15 岁为未经测量的猜测'),
 'KG_ACC_SHARE': ('Population and household resources', 'MINBAN_PEN', '最贫困家庭中上不了优质学前教育的比例', '没有直接数据。', '未经测量的猜测'),
 'KG_ACC_GAP': ('Population and household resources', 'MINBAN_PEN', '因没上优质学前教育而在 15 岁时损失的技能', '文献只显示弱势儿童从高质量学前教育中获益更大，没有给出具体幅度。', '未经测量的猜测'),
 'PRE_SLOPE': ('Tutoring and full-time preparation', 'PRE_SHARE', '中考前补习需求随财富升高的斜率', '2025 年学科类补习参与率：消费最高四分位 36.9%，最低四分位 9.3%（比值 4.0）。', '文献（拟合目标）'),
 'HOME_FADE_RATIO': ('School learning', 'DECAY_HOME', '家庭优势消退速度相当于通用消退速度的几分之几', '没有直接数据。取 1 时家庭优势与其他优势按同一速度消退。', '未经测量的猜测'),
 'QF_CUT': ('Tutoring and full-time preparation', 'N_WEIGHT', '质量下限：低于它的廉价补习什么也教不会', '扩展机制，基准设计中关闭。依据 Loyalka 与 Zakharov（2016）。', '扩展检验（论文附录 B7 / F4）'),
 'QF_BASIS': ('Tutoring and full-time preparation', 'N_WEIGHT', '质量下限按财富还是按能力确定', '扩展机制，基准设计中关闭。与质量下限（QF_CUT）配合使用。', '扩展检验（论文附录 B7 / F4）'),
 'BOARD_LAG': ('School learning', 'N_WEIGHT', '有能力的贫困学生延迟出现的住校收益', '扩展机制，基准设计中关闭。依据 Behaghel、de Chaisemartin 与 Gurgand（2017）对法国寄宿学校抽签的研究。', '扩展检验（论文附录 B7 / F4）'),
 'COMP_INV': ('School learning', 'N_WEIGHT', '15 岁时的技能提高高中教学与补习的生产率', '扩展机制，基准设计中关闭。依据 Cunha 与 Heckman（2007）。', '扩展检验（论文附录 B7 / F4）'),
 'BOARD_FADE': ('School learning', 'N_WEIGHT', '住校生的家庭先发优势至少与学校增益消退得一样快', '压力测试，基准设计中关闭。依据作者的田野观察（周日至周五无手机住校）。', '压力测试（论文附录 E / F4）'),
 'BOARD_PEER': ('School learning', 'N_WEIGHT', '住校生最高档班级同伴优势的放大倍数', '压力测试，基准设计中关闭；同伴优势乘以 1 加上该值。依据作者的田野观察。', '压力测试（论文附录 E / F4）'),
 'COMP_EFF': ('School learning', 'N_WEIGHT', '15 岁以后对贫困学生的补偿性增益', '压力测试，基准设计中关闭；增益为该值乘以（1 减去财富排名）个标准差。以 0.29 个标准差的结构化补习效果为参照（Nickow 等，2024）。', '压力测试（论文附录 E / F4）；未经测量的猜测'),
}
fin_after = {}
for i, (grp, anchor, name_zh, desc_zh, basis_zh) in NEW.items():
    t = rows[i]; v = t['value']; samp = i in sampled_ids
    ext = t['table'] == 'B7'
    en_desc = (f'{t["source"]}.' + (f' {t["reports"]}.' if t['reports'] and t['reports'] != '—' else '')).replace('..', '.')
    if ext: en_desc = f'Optional mechanism, off in the baseline. {t["source"]}.'
    rec = dict(id=i, name=t['plain'][:1].upper() + t['plain'][1:], group=grp, model='Final Guangzhou model',
               value=SAMPLED_EN if samp else ('Off in the baseline' if ext else v), range=(f'{v}; drawn independently and uniformly across the 20,480 settings (342 retained)' if samp else (f'{v} in the extension and stress-test runs' if ext else 'Fixed in every setting')),
               basis=t['status'], description=en_desc,
               name_zh=name_zh, description_zh=desc_zh, basis_zh=basis_zh, value_zh=SAMPLED_ZH if samp else ('基准设计中关闭' if ext else zhv(v)),
               range_zh=(f'{zhv(v)}；在 20,480 组设定中独立均匀抽取（保留 342 组）' if samp else (f'扩展与压力测试运行中为 {zhv(v)}' if ext else '所有设定中固定')))
    fin_after.setdefault(anchor, []).append(rec)
TARGETS = [('target_pre_participation', 'Pre-zhongkao tutoring participation (calibration target)', '中考前补习参与率（校准目标）', '15–30%', '15–30% of the cohort', '占同龄人的 15–30%',
            'Sources: Liu et al. (2024) report 19.75% at one Guangzhou school; Wei (2026) reports 20.1% nationally in 2025.', '来源：Liu 等（2024）报告广州一所学校为 19.75%；Wei（2026）报告 2025 年全国为 20.1%。'),
           ('target_senior_participation', 'Senior-high tutoring participation (calibration target)', '高中补习参与率（校准目标）', '20–40%', '20–40% of academic-track pupils', '占普通高中学术轨学生的 20–40%',
            'Source: Wei (2024, table 5): 39.6% subject tutoring in first-tier-city senior highs, 2018–19, treated as a ceiling.', '来源：Wei（2024，表 5）：2018–19 年一线城市高中学科类补习为 39.6%，视为上限。'),
           ('target_wealth_r2', 'Zhongkao-score variance explained by wealth (calibration target)', '家庭财富对中考成绩方差的解释比例（校准目标）', '8–17%', '8–17% of zhongkao score variance', '占中考成绩方差的 8–17%',
            'Source: OECD (2019, vol. II, table II.1): 12.6% in Beijing-Shanghai-Jiangsu-Zhejiang (OECD average 12.0%).', '来源：OECD（2019，第二卷表 II.1）：北京-上海-江苏-浙江为 12.6%（OECD 平均 12.0%）。'),
           ('target_pre_quartile_ratio', 'Pre-zhongkao tutoring, top over bottom wealth quartile (calibration target)', '中考前补习：最富与最贫四分位之比（校准目标）', '2.5–6.0', 'Ratio of 2.5 to 6.0', '比值在 2.5 至 6.0 之间',
            'Source: Wei (2026, figure 3): 36.9% vs. 9.3% by consumption quartile (ratio 4.0).', '来源：Wei（2026，图 3）：按消费四分位为 36.9% 对 9.3%（比值 4.0）。'),
           ('target_local_demand', 'Local seat-demand screen', '本地学位需求筛查', '< 0.90', 'Local demand below 0.90', '本地需求低于 0.90',
            'A retained setting must also pass this screen on local demand for public places; exactly 342 of 20,480 settings (1.67%) satisfy all four targets and the screen.', '保留的设定还必须通过这项对本地公办学位需求的筛查；20,480 组设定中恰有 342 组（1.67%）同时满足四项目标与该筛查。')]
tg = [dict(id=i, name=n, group='Outcomes and comparisons', model='Final Guangzhou model', value=v, range=rg, basis='Calibration target', description=d, name_zh=nz, description_zh=dz, basis_zh='校准目标', value_zh=v, range_zh=rgz)
      for i, n, nz, v, rg, rgz, d, dz in TARGETS]
final = []
for r in out:
    final.append(r)
    final.extend(fin_after.get(r['id'], []))
    if r['id'] == 'v5_design': final.extend(tg)
assert all(a in {r['id'] for r in final} for a in NEW), 'anchor'
json.dump(final, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(final), 'entries;', 'range/sampling mismatches:', mism)
