#!/usr/bin/env python3
"""Apply the final-model numbers and topic text to i18n.js, index.html and explorer.js.
Usage: apply_i18n_342.py EXPLORER_DIR     (reads data.json, zh_topics.json, assumptions.json, story_paths.json written by the builders)"""
import json, os, re, subprocess, sys
D = sys.argv[1]
I = open(f'{D}/i18n.js').read()
data = json.load(open(f'{D}/data.json')); ZH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zh_topics_342.json')))
asm = json.load(open(f'{D}/assumptions.json')); story = json.load(open(f'{D}/story_paths.json'))
NA = len(asm); NT = len(data)

def match_end(s, i, open_c, close_c):
    """index just after the bracket that closes the one at s[i], skipping quoted strings"""
    depth, j, q = 0, i, None
    while j < len(s):
        c = s[j]
        if q:
            if c == '\\': j += 1
            elif c == q: q = None
        elif c in '"\'`': q = c
        elif c == open_c: depth += 1
        elif c == close_c:
            depth -= 1
            if depth == 0: return j + 1
        j += 1
    raise ValueError

def sub_nth(text, pattern, repl, n, flags=0):
    ms = list(re.finditer(pattern, text, flags)); assert len(ms) > n, (pattern, len(ms))
    m = ms[n]; return text[:m.start()] + repl + text[m.end():]

def must(text, old, new, count=1):
    assert text.count(old) == count, (old[:70], text.count(old)); return text.replace(old, new)

# ---- (a) Chinese topic blocks
i = I.index("    topics: {\n      access: {"); j = match_end(I, I.index('{', i), '{', '}')
node = subprocess.run(['/opt/homebrew/bin/node', '-e', f'const t={I[I.index("{", i):j]};process.stdout.write(JSON.stringify(t))'], capture_output=True, text=True, check=True).stdout
zt = json.loads(node); zt.pop('ranks-legacy', None)
for k, v in ZH.items(): zt[k] = {**zt.get(k, {}), **v}
for k in list(zt):
    if k not in data: zt.pop(k)
zt = {k: zt[k] for k in data}
I = I[:I.index('{', i)] + json.dumps(zt, ensure_ascii=False, indent=2).replace('\n', '\n    ') + I[j:]

# ---- (b) step 3, step 9, notes
P = {k: v for k, v in json.load(open(f'{D}/data.json'))['grade']['cases'][0].items()}
def case(topic, cid): return next(c for c in data[topic]['cases'] if c.get('id') == cid)
r0 = lambda x: round(x)
cal = {c: [r0(v[0]) for v in case('calendar', c)['values']] for c in ('main', 'term_high')}
gr = {c: [r0(v[0]) for v in case('grade', c)['values']] for c in ('main', 'no_restriction')}
fade = [c['values'][0][0] for c in data['fade']['cases']]
S = data['fairness']['cases']
sv = [c['values'][0][0] for c in S]
opts_en = [
 dict(label='Boarders and day pupils in term time', topic='calendar', caseId='main', pill='Fitted settings',
      caption=f'In term time about {cal["main"][0]} in 100 boarders tutor, against about {cal["main"][1]} in 100 day pupils, who have free evenings. About {cal["main"][2]} in 100 boarders buy tutoring in at least one holiday.'),
 dict(label='Settings with the most term-time tutoring', topic='calendar', caseId='term_high', pill='Highest third on term-time tutoring',
      caption=f'In the third of settings with the most term-time tutoring, about {cal["term_high"][0]} in 100 boarders and {cal["term_high"][1]} in 100 day pupils tutor in term, and about {cal["term_high"][2]} in 100 boarders tutor in a holiday.'),
 dict(label='Before and after the zhongkao: fitted settings', topic='grade', caseId='main', pill='Fitted settings',
      caption=f'About {gr["main"][0]} in 100 pupils are tutored before the zhongkao, and about {gr["main"][1]} in 100 academic-track pupils after it.'),
 dict(label='If the 2021 restriction had not happened', topic='grade', caseId='no_restriction', pill='No 2021 restriction',
      caption=f'Without the 2021 restriction about {gr["no_restriction"][0]} in 100 pupils would be tutored before the zhongkao, instead of {gr["main"][0]}. After the zhongkao nothing changes: about {gr["no_restriction"][1]} in 100.')]
opts_zh = [
 dict(label='学期内：住校生与走读生', topic='calendar', caseId='main', pill='拟合设定',
      caption=f'学期内约 {cal["main"][0]}% 的住校生补习，走读生晚上有空，约 {cal["main"][1]}% 补习。约 {cal["main"][2]}% 的住校生至少在一个假期购买补习。'),
 dict(label='学期内补习最多的一批设定', topic='calendar', caseId='term_high', pill='学期内补习最高的三分之一',
      caption=f'在学期内补习最多的三分之一设定中，约 {cal["term_high"][0]}% 的住校生和 {cal["term_high"][1]}% 的走读生在学期内补习，约 {cal["term_high"][2]}% 的住校生在假期补习。'),
 dict(label='中考前后：拟合设定', topic='grade', caseId='main', pill='拟合设定',
      caption=f'中考前约 {gr["main"][0]}% 的学生接受补习，中考后普通高中学术轨学生约 {gr["main"][1]}%。'),
 dict(label='如果没有 2021 年的限制政策', topic='grade', caseId='no_restriction', pill='没有 2021 年限制',
      caption=f'没有 2021 年限制政策时，中考前约有 {gr["no_restriction"][0]}% 的学生补习，而不是 {gr["main"][0]}%。中考后没有变化：约 {gr["no_restriction"][1]}%。')]
def replace_options(text, marker, new):
    k = text.index(marker); a = text.index('"options": [', k); b = match_end(text, a + len('"options": '), '[', ']')
    return text[:a] + '"options": ' + json.dumps(new, ensure_ascii=False, indent=2).replace('\n', '\n        ') + text[b:]
I = replace_options(I, '"controlLabel": "Choose a case from the saved simulation:"', opts_en)
I = replace_options(I, '"controlLabel": "选择一个已保存的模拟情境：",', opts_zh)
I = must(I, "Each dot is a share of pupils out of 100. In the simulation, boarders almost never tutor during term, because the timetable leaves them no time. Holidays are different. Try the buttons.",
         "Each dot is a share of pupils out of 100. In the simulation, boarders tutor in term far less than day pupils, because the timetable leaves them little time. Holidays are different. Try the buttons.")
I = must(I, "每个点表示每 100 名学生中的人数。在模拟中，住校生学期内几乎不补习，因为日程里没有空档；假期则不同。试试下面的按钮。",
         "每个点表示每 100 名学生中的人数。在模拟中，住校生学期内补习的比走读生少得多，因为日程里空档很少；假期则不同。试试下面的按钮。")
I = must(I, "These figures come from the model’s tutoring-choice runs. They show how the school calendar shapes tutoring, not how much tutoring there is in Guangzhou.",
         "These figures come from the 342 fitted settings of the model. They show how the school calendar shapes tutoring in the simulation, not how much tutoring there is in Guangzhou.")
I = must(I, "这些数字来自模型中的补习选择模拟。它们说明校历如何影响补习，而不是广州实际有多少人补习。", "这些数字来自模型的 342 组拟合设定。它们说明校历如何影响模拟中的补习，而不是广州实际有多少人补习。")
I = must(I, "Slide to compare. In our earlier set of 1,024 baseline runs, when little of the early advantage fades, about 58 in 100 talented poorer pupils reach a selective place. When most of it fades, about 70 do.",
         f"Slide to compare. Among the 342 fitted settings, when little of the early advantage fades, about {r0(fade[0])} in 100 talented poorer pupils reach a selective place. When most of it fades, about {r0(fade[-1])} do.")
I = must(I, "拖动比较。在我们早先的 1,024 次基准模拟中，早期优势消退很少时，能力出众的贫困学生每 100 人约有 58 人获得重点大学名额；消退大半时，约有 70 人。",
         f"拖动比较。在 342 组拟合设定中，早期优势消退很少时，能力出众的贫困学生每 100 人约有 {r0(fade[0])} 人获得重点大学名额；消退大半时，约有 {r0(fade[-1])} 人。")
fn_en = f'This chart shows the median across the 342 fitted settings: richer ÷ poorer chances of {sv[0]:.2f} at the same score, {sv[1]:.2f} at the same score and talent, and {sv[2]:.2f} at the same talent. The first depends on how fast early advantages fade: it is 0.96 if they fade fast and 1.10 if they fade slowly.'
fn_zh = f'这张图显示 342 组拟合设定的中位数：分数相同时，富裕学生的机会 ÷ 贫困学生的机会为 {sv[0]:.2f}；分数和能力都相同时为 {sv[1]:.2f}；能力相同时为 {sv[2]:.2f}。第一个数字取决于早期优势消退得有多快：消退得快为 0.96，消退得慢为 1.10。'
I = sub_nth(I, r"  fairnessNote: '.*?',\n", f"  fairnessNote: '{fn_en}',\n", 0)
I = sub_nth(I, r"  fairnessNote: '.*?',\n", f"  fairnessNote: '{fn_zh}',\n", 1)
I = must(I, "fairnessJumpFitted: 'See the newer, survey-matched answer'", "fairnessJumpFitted: 'See fast and slow fade-out'")
I = must(I, "fairnessJumpFitted: '查看与调查相符的新答案'", "fairnessJumpFitted: '查看消退快与慢两种情形'")
mp_en = 'The main charts change one saved case at a time. Here you can compare two assumptions across the 342 fitted settings. Each square averages the saved outcomes in that pair of ranges.'
mp_zh = '主图一次切换一个已保存场景。这里可以在 342 组拟合设定中同时比较两个假设。每个方格显示落入两个区间的模拟结果平均值。'
for key, n in (('mapIntro', 0), ('mapLead', 0)): I = sub_nth(I, rf"  *{key}: '.*?',\n", f"    {key}: '{mp_en}',\n" if key == 'mapIntro' else f"  {key}: '{mp_en}',\n", n)
for key, n in (('mapIntro', 0), ('mapLead', 0)): I = sub_nth(I, rf"  *{key}: '[^']*[一-鿿][^']*',\n", f"    {key}: '{mp_zh}',\n" if key == 'mapIntro' else f"  {key}: '{mp_zh}',\n", n)
sl_en = 'The final model was run on 20,480 parameter settings with 40,000 synthetic pupils each (819.2M student-runs). The 342 settings that match four survey-based targets and a local-demand screen are kept, and every chart is rerun on those 342 at their saved seeds. Files and code: research/guangzhou-explorer-342.'
sl_zh = '最终模型在 20,480 组参数设定上运行，每组 40,000 名合成学生（共 8.192 亿学生次）。保留与四项调查目标及本地需求筛查相符的 342 组设定，每张图都在这 342 组设定、沿用已保存的种子重新运行。文件与代码见 research/guangzhou-explorer-342。'
I = sub_nth(I, r"    srcLead: '.*?',\n", f"    srcLead: '{sl_en}',\n", 0)
I = sub_nth(I, r"    srcLead: '[^']*[一-鿿][^']*',\n", f"    srcLead: '{sl_zh}',\n", 0)
sp_en = 'The final model tried 20,480 sets of assumptions, with 40,000 imaginary pupils in each. We kept the 342 that match survey data, and every chart on this page comes from those 342. All of them use imaginary pupils, to show what follows from stated assumptions.'
sp_zh = '最终模型尝试了 20,480 组假设，每组有 4 万名虚拟学生。我们保留了与调查数据相符的 342 组，本页的每张图都来自这 342 组。所有实验用的都是虚拟学生，用来展示在既定假设下会得出什么。'
I = sub_nth(I, r"  srcLeadPlain: '.*?',\n", f"  srcLeadPlain: '{sp_en}',\n", 0)
I = sub_nth(I, r"  srcLeadPlain: '[^']*[一-鿿][^']*',\n", f"  srcLeadPlain: '{sp_zh}',\n", 0)
I = I.replace('141', str(NA))
I = must(I, 'documented assumptions across both models', 'documented assumptions in the final model')
I = sub_nth(I, r"    assumpLead: '[^']*[一-鿿][^']*',\n", "    assumpLead: '查看模型中每项假设的起始取值、测试范围和证据依据。标注“可动手试”的假设带有一个小滑块，可以看到调整该假设后结果如何变化；你也可以对任意一条假设提出修改建议。“SD”指标准差，即学生之间的典型差距。研究者可以在任意一行展开“研究者专用：代码名称”，查看它在代码中的对应名称。',\n", 0)
I = I.replace('(16)', f'({NT})').replace('All 16 topics', f'All {NT} topics').replace('全部 16 个主题', f'全部 {NT} 个主题')
I = must(I, "choice: 'Tutoring Choice & Timescapes'", "choice: 'Tutoring & Timescapes'"); I = must(I, "choice: '补习选择与时间景观'", "choice: '补习与时间景观'")
I = must(I, "      'Original Guangzhou model': '主升学模拟模型（原始设计）',\n      'Revised tutoring choice': '家庭补习选择扩展模型'\n", "      'Final Guangzhou model': '广州最终模型'\n")
I = must(I, "'Tutoring and household choices': '校外补习与家庭选择'", "'Tutoring and full-time preparation': '校外补习与全日制备考'")
lead = story['points']['poor10_top10'][1]
a, b = round(lead[0]), round(lead[1])
ordn = lambda n: f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'
I = must(I, "(91st percentile) to her final rank in the simulation (92nd percentile)", f"({ordn(a)} percentile) to her final rank in the simulation ({ordn(b)} percentile)")
I = must(I, "（第 91 百分位）和她在模拟中的最终排名（第 92 百分位）", f"（第 {a} 百分位）和她在模拟中的最终排名（第 {b} 百分位）")
I = must(I, 'kicker: "A SIMULATION STUDY OF FAIRNESS IN SCHOOL ADMISSIONS · REVISION 2.3 DRAFT"', 'kicker: "A SIMULATION STUDY OF FAIRNESS IN SCHOOL ADMISSIONS · FINAL MODEL, 8 DECEMBER 2026"')
I = must(I, 'kicker: "关于招生公平的模拟研究 · 修订版 2.3 草稿"', 'kicker: "关于招生公平的模拟研究 · 最终模型，2026 年 12 月 8 日"')
open(f'{D}/i18n.js', 'w').write(I)

# ---- index.html and explorer.js
H = open(f'{D}/index.html').read()
H = H.replace('141', str(NA)).replace('All 16 topics', f'All {NT} topics')
H = H.replace('REVISION 2.3 DRAFT', 'FINAL MODEL, 8 DECEMBER 2026')
H = must(H, 'across the full 1,024-setting sweep', 'across the 342 fitted settings')
H = must(H, 'The main admissions experiment tried 1,024 sets of assumptions.', 'The final model tried 20,480 sets of assumptions and kept the 342 that match survey data.')
H = must(H, '<li><a href="https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-working-paper"', '<li><a href="https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-explorer-342" target="_blank" rel="noopener" data-i18n="linkExplorerFiles">Explorer rerun scripts and saved outputs on the 342 settings (GitHub)</a></li>\n          <li><a href="https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-working-paper"')
open(f'{D}/index.html', 'w').write(H)
I = open(f'{D}/i18n.js').read()
I = must(I, "  fairnessJumpDials:", "  linkExplorerFiles: 'Explorer rerun scripts and saved outputs on the 342 settings (GitHub)',\n  fairnessJumpDials:", 1) if False else I
I = I.replace("  forResearchers: 'For researchers: code name',", "  linkExplorerFiles: 'Explorer rerun scripts and saved outputs on the 342 settings (GitHub)',\n  forResearchers: 'For researchers: code name',", 1)
I = I.replace("  forResearchers: '研究者专用：代码名称',", "  linkExplorerFiles: '在 342 组设定上重新运行的脚本与已保存输出（GitHub）',\n  forResearchers: '研究者专用：代码名称',", 1)
open(f'{D}/i18n.js', 'w').write(I)
E = open(f'{D}/explorer.js').read()
E = must(E, "topics: ['inputs', 'restriction', 'ranks', 'ranks-legacy']", "topics: ['inputs', 'restriction', 'ranks']")
a = E.index('const topicsFor = {'); b = E.index('let topics = null;')
E = E[:a] + '''const topicsFor = {
  HOME_HS: 'boarding-home', BOARD_HOME: 'boarding-home', BOARD_SHARE: 'boarding-home',
  SCHOOLS: 'schools', N_WEIGHT: 'skills', NONHUKOU: 'hukou', QUOTA: 'hukou',
  DECAY: 'fade', HOME: 'inputs', TEACH_ZONE: 'inputs', PRE_EFF: 'restriction',
  POST_EFF: 'restriction', REBAND: 'inputs', BAN_GRAD: 'restriction', BAN_RED: 'grade',
  TERM_SHARE: 'calendar', HOL_SHARE: 'calendar', FT_SHARE: 'fulltime'
};

const exactCasesFor = {
  HOME: ['inputs', 1], TEACH_ZONE: ['inputs', 2], REBAND: ['inputs', 6],
  BAN_RED: ['grade', 'no_restriction'], TERM_SHARE: ['calendar', 'term_high'], HOL_SHARE: ['calendar', 'hol_high'],
  FT_SHARE: ['fulltime', 3], BOARD_SHARE: ['boarding-home', 3]
};

''' + E[b:]
open(f'{D}/explorer.js', 'w').write(E)
print('i18n applied; assumptions', NA, 'topics', NT)
