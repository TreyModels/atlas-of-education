#!/usr/bin/env python3
"""Update methods.html and math.html to the final-model reruns. Usage: patch_pages_342.py EXPLORER_DIR NUMBERS.json NAIVE.json"""
import json, re, sys
D, numf, naivef = sys.argv[1:4]
N = json.load(open(numf)); NV = json.load(open(naivef))
A = N['analytic']; SD = N['split_decay']; H = N['home']
pct = lambda x: f'{x*100:.0f}%'
gp = H['gap_allhome_minus_boarders_cut_pp']
poor = {k: H[k]['poor'][0] for k in H if isinstance(H[k], dict)}
def must(t, old, new): assert t.count(old) == 1, (old[:60], t.count(old)); return t.replace(old, new)

# ---- math.html
M = open(f'{D}/math.html').read()
M = must(M, 'the sign of the first agrees with the full model in 59% of the 735 fitted settings of the Revision 2.3 run, not rerun for Revision 2.4 (83% once tutoring, full-time study and the art and Hong Kong routes are removed)',
         f'the sign of the first agrees with the full model in {pct(A["match_fit_S"])} of the 342 fitted settings ({pct(A["match_noroute_S"])} once tutoring, full-time study and the art and Hong Kong routes are removed)')
M = must(M, 'the “same score” ratio S rises by a median 0.025 and the rich–poor gap in the university rate widens by about 1.2 points (S rises in 94.2% of the 735 fitted settings of the Revision 2.3 run; the check was not rerun for Revision 2.4)',
         f'the “same score” ratio S rises by a median {SD["dS_median"]:.3f} and the rich–poor gap in the university rate widens by about {SD["gap_change_pp"]:.1f} points (S rises in {SD["share_S_rises"]*100:.1f}% of the 342 fitted settings)')
open(f'{D}/math.html', 'w').write(M)

# ---- methods.html
L = open(f'{D}/methods.html').read().split('\n')
def find(pat, start=0):
    for i in range(start, len(L)):
        if re.search(pat, L[i]): return i
    raise KeyError(pat)
def en_dd(dt_pat, new_dt, new_dd):
    i = find(rf'<dt>{dt_pat}'); L[i] = f'      <dt>{new_dt}</dt>'; assert L[i + 1].strip().startswith('<dd>'); L[i + 1] = f'      <dd>{new_dd}</dd>'
def en_drop(dt_pat):
    i = find(rf'<dt>{dt_pat}'); del L[i:i + 2]
def zh_dd(dt_pat, new_dt, new_dd):
    i = find(rf'<dt>{dt_pat}'); assert '</dd>' in L[i]; L[i] = f'      <dt>{new_dt}</dt><dd>{new_dd}</dd>'
def zh_drop(dt_pat):
    i = find(rf'<dt>{dt_pat}'); del L[i]
i = find(r'40\.96 million'); L[i] = '    <p><strong>819.2 million simulated pupil-runs</strong> in the main experiment. We simulated a 40,000-pupil cohort under each of 20,480 sets of assumptions and kept the 342 that match four survey-based targets. Each pass of one synthetic pupil through the model counts once. The charts then rerun those 342 settings with one assumption changed at a time; each chart’s saved output is listed in research/guangzhou-explorer-342.</p>'
i = find(r'4,096 万模拟学生次'); L[i] = '    <p>主实验共计 <strong>8.192 亿模拟学生次</strong>。每组假设模拟 4 万名合成学生，共 20,480 组，并保留与四项调查目标相符的 342 组。每名合成学生每经过模型一次计为一次。各图再对这 342 组设定逐项改变一个假设重新运行；每张图的已保存输出列在 research/guangzhou-explorer-342 中。</p>'
en_dd('Monte Carlo sweep and grouped sensitivity', 'Monte Carlo sweep and grouped sensitivity', 'Run one cohort under each of 20,480 sampled settings and keep the 342 that match the survey targets, to see which findings persist as assumptions move. The early-advantage chart groups the 342 settings by how much earlier gains fade. The heatmap groups them by two inputs at a time while other inputs also vary. Rank correlations and partial rank correlations summarize global associations, including after adjusting for other input ranks.')
zh_dd('蒙特卡洛模拟与敏感性分析', '蒙特卡洛模拟与敏感性分析', '用 20,480 组假设检验结果能否保持，并保留与调查目标相符的 342 组。按早期优势消退程度对这 342 组分组，用热图展示两个输入的组合，并用秩相关及偏秩相关衡量参数与结果的关联。')
en_dd('Paired mechanism tests', 'Paired mechanism tests', 'Rerun each of the 342 fitted settings on the same cohort with one mechanism removed: home inputs, neighborhood teaching advantages, early tutoring, post-gate paid inputs, or class reassignment. Removing one mechanism at a time shows how much the result depends on that modeled mechanism. Combined removals test what happens when multiple channels change together.')
zh_dd('配对机制实验', '配对机制实验', '在同一队列上，对 342 组拟合设定逐项或同时关闭家庭资源、社区师资、早期补习、高中付费渠道或重新分班，检验结果依赖哪些机制。')
en_dd('Tutoring restrictions and unequal enforcement', 'Tutoring restrictions and unequal enforcement', 'Compare an evenly borne restriction with one richer families mostly evade at the same aggregate reduction in expected early tutoring take-up. Cross those cases with tutoring effects at 0.5 to 4 times each setting’s own fitted size. This tests whether enforcement and learning gains change the direction or size of the simulated effect.')
zh_dd('补习限制与执法', '补习限制与执法', '在预期早期补习参与总体减少幅度相同的条件下，对比均匀限制和较富裕家庭大多规避限制，并把补习效应取为各设定自身拟合值的 0.5 至 4 倍。')
en_drop('Historical scenarios and policy decomposition'); en_drop('Revised household tutoring choice')
zh_drop('历史情景与政策分解'); zh_drop('修订后的家庭补习选择')
en_dd('Rank displacement', 'Rank displacement', 'Compare rank bands with and without the modeled contribution of tutoring and full-time study bought by richer households. The fixed-placement diagnostic holds school and track assignments in place to isolate rank movement. The chart repeats it at 0.5 to 4 times each setting’s own fitted tutoring effect.')
en_dd('Family support in senior high and boarding', 'Family support in senior high and boarding',
      f'The fitted settings draw how much of the faded home advantage continues in senior high: 0–100% for day pupils, and 0–50% of that amount for boarders, who make up 84.6% of pupils (beds per planned place in the 2026 public campus inventory). The poorer high-ability rate is {poor["drawn"]:.1f}% as drawn and {poor["principal"]:.1f}% with the continuing input set to zero. Two contrasts give everyone the full continuing input: with boarders cut off from it the rate is {poor["boarders_cut"]:.1f}%; with every pupil living at home it falls to {poor["all_home"]:.1f}%, and the rich–poor gap is a median {gp[1]:.1f} points wider than with boarders cut off (5th–95th percentile {gp[0]:.1f} to {gp[2]:.1f}).')
zh_dd('高中阶段家庭支持与住校', '高中阶段家庭支持与住校',
      f'拟合设定会抽取高中阶段持续的家庭优势有多少：走读生恢复已消退家庭优势的 0–100%，住校生获得其中 0–50%；住校生占 84.6%（依据 2026 年公办校区床位与招生计划之比）。较贫困高能力学生的比例，按各设定抽取值为 {poor["drawn"]:.1f}%，把持续投入设为零时为 {poor["principal"]:.1f}%。若让所有学生获得全部延续投入：住校生不获得时为 {poor["boarders_cut"]:.1f}%；所有学生走读时降至 {poor["all_home"]:.1f}%，贫富差距比住校生得不到时扩大中位数 {gp[1]:.1f} 个百分点（第 5 至第 95 百分位 {gp[0]:.1f} 至 {gp[2]:.1f}）。')
pn, pv = NV['post'], NV['pre']
en_dd('Analytic benchmark, phase diagram', 'Analytic benchmark, phase diagram and naive regressions (342 fitted settings)',
      f'A linear-Gaussian version of the model gives a formula for when richer pupils are ahead at equal scores, and shows they are ahead at equal score and talent whenever any head start survives or compounds. It is checked against a linear simulator over 864 combinations of inputs and against the full model, where its sign agrees in {pct(A["match_fit_S"])} of the 342 fitted settings ({pct(A["match_noroute_S"])} once tutoring, full-time study and the art and Hong Kong routes are removed; every disagreement favours richer pupils more than the formula predicts). A phase diagram plots the median ratio at the same score over how much of the early advantage fades and how much early skill compounds. A third analysis runs, on the synthetic pupils, the regressions that observational studies use and compares them with the true effect the model added: a post-gate regression with wealth and zhongkao controls is zero or negative in {pct(pn["share_naive_le0"])} of the 342 settings although the true effect is positive in all of them (median +{pn["true"][0]:.3f} of a standard deviation against a regression median of {pn["naive"][0]:.3f}), and the pre-gate regression recovers the true effect (medians {pv["naive"][0]:.3f} and {pv["true"][0]:.3f}). This illustrates selection in the model, not an estimate for China. Split decay: where home advantage fades more slowly than school gains, the same-score ratio rises in {SD["share_S_rises"]*100:.1f}% of the 342 settings (median +{SD["dS_median"]:.3f}). The code is analytic_benchmark.py, phase_map.py and naive_vs_true.py in the research folder; the 342-setting reruns are in research/guangzhou-explorer-342.')
zh_dd('解析基准、相图与朴素回归', '解析基准、相图与朴素回归（342 组拟合设定）',
      f'模型的线性高斯简化版给出一个公式，说明分数相同时富裕学生何时领先，并表明只要还有领先优势保留下来或不断累积，分数和能力都相同时富裕学生就领先。这个公式用线性模拟器在 864 种输入组合上核对，也与完整模型对照：在 342 组拟合设定中它的符号与完整模型一致的有 {pct(A["match_fit_S"])}（去掉补习、全日制和艺考、港澳台路线后为 {pct(A["match_noroute_S"])}；所有不一致都是完整模型比公式预测的更有利于富裕学生）。相图展示分数相同时的比值中位数，随早期优势消退多少和早期技能累积多少而变化。第三项分析在虚拟学生上运行观察性研究常用的回归，并与模型实际加入的补习效应比较：控制财富和中考分数的中考后回归，在 342 组设定中有 {pct(pn["share_naive_le0"])} 结果为零或负，尽管真实效应在所有设定中都为正（中位数 +{pn["true"][0]:.3f} 个标准差，回归中位数为 {pn["naive"][0]:.3f}）；中考前的回归则能还原真实效应（中位数分别为 {pv["naive"][0]:.3f} 和 {pv["true"][0]:.3f}）。这说明的是模型里的选择效应，不是对中国的估计。分速消退：家庭优势比学校增益消退得更慢时，分数相同时的比值在 {SD["share_S_rises"]*100:.1f}% 的设定中上升（中位数 +{SD["dS_median"]:.3f}）。代码为研究文件夹中的 analytic_benchmark.py、phase_map.py 和 naive_vs_true.py；342 组设定的重跑结果在 research/guangzhou-explorer-342 中。')
en_dd('Structural robustness and repeated cohorts', 'Structural robustness', 'Compare the stylized school system with the compiled 216-campus inventory on the same 342 settings, and run five additional-skill weights to test how strongly conclusions depend on what exams reward.')
zh_dd('排名档位与稳健性', '排名档位与稳健性', '比较扣除较富裕家庭补习与全日制贡献前后的排名档位，并在拟合效果的 0.5 至 4 倍下重复。固定分流分析保持学校和轨道分配不变。在同样的 342 组设定上比较简化学校结构与 216 个校区的名册，并比较五种额外技能权重。')
T = '\n'.join(L)
T = must(T, 'Most principal charts give the median and the 5th to 95th percentiles across settings. Household-choice charts give a mean and the minimum and maximum across eight matched seeds. Those intervals describe variation within the simulation design.',
         'Most charts give the median and the 5th to 95th percentiles across the 342 fitted settings; the restriction chart gives a mean. Those intervals describe variation within the simulation design.')
T = must(T, 'The revised choice study checks baseline parity, zero-access controls, and reproducibility of reruns.', 'Every rerun for this explorer first reproduces the saved final-model results for the same setting and seed to 12 decimal places.')
T = must(T, '主实验通常展示设定间中位数及第 5 至第 95 百分位，家庭补习选择图通常展示八个种子的均值、最小值和最大值。这些反映模拟设计中的变动。', '多数图展示 342 组拟合设定间的中位数及第 5 至第 95 百分位，限制政策图展示均值。这些反映模拟设计中的变动。')
T = must(T, '以及修订模型的基准一致性和无供给对照。', '以及本页每次重跑都先复现同一设定、同一种子下已保存的最终模型结果（精确到小数点后 12 位）。')
T = T.replace('工作论文（修订版 2.3 草稿，英文）', '工作论文（2026 年 12 月 8 日，英文）')
open(f'{D}/methods.html', 'w').write(T)
print('pages patched')
