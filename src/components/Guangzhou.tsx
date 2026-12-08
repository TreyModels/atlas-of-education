import { useState } from 'react'
import type { Language } from '../types'
import './guangzhou.css'

// All figures: final model, 342 of 20,480 settings kept (research/guangzhou-final/final_numbers.json,
// research/guangzhou-revision-2.6/summary_rev26.json, final_shapley_summary.json), as reported in the 8 Dec 2026 paper.
const links = {
  explorer: 'guangzhou-explorer/',
  paper: 'guangzhou-explorer/paper.html',
  pdf: 'research/guangzhou/paper.pdf',
  word: 'guangzhou-explorer/research/Does_the_Sorting_Machine_Find_Talent_Menefee_2026_12_08.docx',
  zip: 'research/guangzhou/model.zip',
  code: 'https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-final',
  repo: 'https://github.com/TreyModels/atlas-of-education',
  explorerUrl: 'https://treymodels.github.io/atlas-of-education/guangzhou-explorer/',
  yang: 'https://doi.org/10.3390/economies14090415',
  cfps: 'https://www.isss.pku.edu.cn/cfps/en/',
  cfpsCode: 'https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-cfps-recal',
}
const fades = [
  { en: 'Early advantages fade fast', zh: '早期优势消退较快', settings: 94, poor: 61.4, rich: 83.2, S: 0.96 },
  { en: 'All kept settings', zh: '全部保留设定', settings: 342, poor: 56.7, rich: 82.8, S: 1.05 },
  { en: 'Early advantages fade slowly', zh: '早期优势消退较慢', settings: 120, poor: 53.0, rich: 82.7, S: 1.10 },
]
const shares = [
  { en: 'Home environment', zh: '家庭环境', v: 60.5 },
  { en: 'Neighbourhood junior-school teachers', zh: '就近初中的师资', v: 20.3 },
  { en: 'Alternative admission routes', zh: '其他录取途径', v: 10.2 },
  { en: 'Private tutoring', zh: '课外补习', v: 9.1 },
  { en: 'Kindergarten', zh: '幼儿园', v: 2.6 },
  { en: 'Weekday boarding', zh: '周内寄宿', v: -2.8 },
]


function Pathways({ chinese = false }: { chinese?: boolean }) {
  return <section className="gz-section gz-pathways">
    <p className="gz-kicker">{chinese ? '升学路径' : 'FOLLOW THE PATHWAYS'}</p>
    <h2>{chinese ? '真实制度与模拟模型' : 'The real system and the model'}</h2>
    <p>{chinese ? '第一张图概括升学路径。实际录取取决于当年政策、资格、志愿和招生计划。第二张图展示程序如何简化这些规则。图中的连接表示可能的路径，不表示所有学生都会走完每一步。' : 'The first diagram outlines possible paths. Actual admission depends on the year, eligibility, preferences and school plans. The second shows how the program simplifies those rules. A connection indicates a possible path, not a guaranteed outcome.'}</p>
    <h3>{chinese ? '广州的升学路径（简化）' : 'Guangzhou’s education pathway, simplified'}</h3>
    <div className="gz-flow" aria-label={chinese ? '广州教育路径图' : 'Guangzhou education pathways'}>
      <div className="gz-node">{chinese ? '小学 → 初中（义务教育）' : 'Primary → junior secondary (compulsory education)'}</div><div className="gz-arrow">↓</div>
      <div className="gz-node">{chinese ? '中考、报考资格与志愿' : 'Zhongkao, eligibility and school preferences'}</div><div className="gz-arrow">↓</div>
      <div className="gz-branches"><div className="gz-node"><strong>{chinese ? '普通高中' : 'General senior high'}</strong><span>{chinese ? '公办或民办；不同批次、资格和计划' : 'Public or private; different admission batches, eligibility and plans'}</span></div><div className="gz-node"><strong>{chinese ? '中等职业教育' : 'Vocational secondary'}</strong><span>{chinese ? '包括不同学校与专业路径' : 'Different schools and programme pathways'}</span></div></div>
      <div className="gz-arrow">↓</div><div className="gz-node">{chinese ? '高中后可继续学习或就业；普通高中学生通常参加高考' : 'Further study or work after secondary school; general-high-school pupils commonly take the gaokao'}</div>
    </div>
    <p className="gz-caption">{chinese ? '名额分配是部分优质普通高中招生的一种途径，按政策规定向符合条件的初中学生开放；它与普通招生及其他类别并行。职业教育学生也可能继续升学。' : 'Quota allocation is one route to certain public high schools for eligible junior-school pupils, alongside general and other admissions categories. Vocational students can also pursue further education.'} <a href="https://jyj.gz.gov.cn/gk/zfxxgkml/ywgz/zsks/content/post_10788402.html">{chinese ? '2026年名额分配规则' : '2026 quota rules'}</a></p>
    <h3>{chinese ? '模拟程序中的路径' : 'Pathways inside the simulation'}</h3>
    <div className="gz-flow" aria-label={chinese ? '模拟模型路径图' : 'Simulation pathways'}>
      <div className="gz-node">{chinese ? '合成学生：家庭资源、初中教师、补习和初始能力' : 'Synthetic pupils: family resources, junior teachers, tutoring and starting ability'}</div><div className="gz-arrow">↓</div>
      <div className="gz-node">{chinese ? '模拟中考成绩与公办普通高中名额排序；非本地户籍受模型名额上限约束' : 'Simulated entrance score and public academic-seat ranking; a modeled cap applies to non-local pupils'}</div><div className="gz-arrow">↓</div>
      <div className="gz-branches"><div className="gz-node"><strong>{chinese ? '公办普通高中' : 'Public academic high school'}</strong><span>{chinese ? '部分名额按初中分配，其余按排名；模型使用简化规则' : 'Some elite seats use junior-school quotas; remaining seats use a simplified ranking'}</span></div><div className="gz-node"><strong>{chinese ? '模型中的民办路径' : 'Modeled private route'}</strong><span>{chinese ? '仅限未获公办名额、达到分数条件且负担得起费用的非本地学生' : 'Only non-local pupils meeting the modeled score condition, denied a public place and able to afford fees'}</span></div><div className="gz-node"><strong>{chinese ? '其他学生' : 'Other pupils'}</strong><span>{chinese ? '未进入模型的普通高中路径；模型不追踪其升学或就业' : 'Outside the modeled academic route; later education and work are not followed'}</span></div></div>
      <div className="gz-arrow">↓</div><div className="gz-node">{chinese ? '普通高中学生：分班 → 可选高二重新分班 → 模拟考试与路线加分 → 全队列10%的大学名额代理' : 'Academic-track pupils: class banding → optional senior-2 re-banding → simulated score and route bonuses → university-place proxy equal to 10% of the full cohort'}</div>
    </div>
    <p className="gz-caption">{chinese ? '模型并未模拟每一所学校、真实志愿、单独的艺术类或联招名额，也未估计这些路径在广州的实际人数。' : 'The model does not simulate each school, actual application choices, separate art or joint-exam capacities, or observed numbers on each pathway.'}</p>
  </section>
}

function Ratios({ zh }: { zh: boolean }) {
  const rows: [string, number, string, string][] = zh
    ? [['中考成绩相同', 1.05, '0.85–1.24', '两组机会接近；63%的设定中较富裕组略占优势，方向取决于早期优势消退速度。'], ['成绩和初始能力都相同', 1.36, '1.15–1.69', '较富裕组获得名额的可能性高约36%。'], ['初始能力相同', 1.72, '1.27–2.38', '较富裕组获得名额的可能性约为1.7倍。']]
    : [['Same entrance score', 1.05, '0.85–1.24', 'Close to equal. Richer pupils lead slightly in 63% of settings; the direction depends on how fast early advantages fade.'], ['Same score and same starting ability', 1.36, '1.15–1.69', 'Richer pupils are about 36% more likely to win a place.'], ['Same starting ability', 1.72, '1.27–2.38', 'Richer pupils are about 1.7 times as likely to win a place.']]
  return <section className="gz-section"><p className="gz-kicker">{zh ? '一个系统，三个问题' : 'ONE SYSTEM, THREE QUESTIONS'}</p><h2>{zh ? '“同样”指什么？' : 'What does “the same” mean?'}</h2>
    <p>{zh ? '每个比例比较广州户籍学生中家庭财富最高40%与最低40%的录取率。1表示两组相同。三个比例比较的人群不同，不能相加。' : 'Each ratio compares the selective-place rate of local pupils from the richest 40% of families with the poorest 40%. A value of 1 means equal rates. The three comparisons use different groups and cannot be added.'}</p>
    <div className="gz-ratios">{rows.map(([label, value, range, text]) => <div className="gz-ratio" key={label}><div className="gz-ratio-label"><strong>{label}</strong><b>{value.toFixed(2)}</b></div><div className="gz-track"><div className="gz-bar" style={{ width: `${value / 2.4 * 100}%` }} /></div><p>{text} {zh ? `（5–95%区间：${range}）` : `(5th–95th percentile: ${range})`}</p></div>)}</div>
    <p className="gz-caption">{zh ? '342组保留设定的中位数，每组40,000名模拟学生。“初始能力”是模型变量，无法直接观测。' : 'Medians across the 342 kept settings, 40,000 simulated pupils each. Starting ability is a model variable and cannot be observed directly.'}</p>
  </section>
}

function Fade({ zh }: { zh: boolean }) {
  const [i, setI] = useState(1)
  const f = fades[i]
  return <section className="gz-section gz-split"><div><p className="gz-kicker">{zh ? '关键未知数' : 'THE IMPORTANT UNKNOWN'}</p><h2>{zh ? '早期优势能持续多久？' : 'How long does an early advantage last?'}</h2>
    <p>{zh ? '中国没有公开数据测量中考到高考之间早期优势的消退。滑块选择保留设定中的不同子集：消退快的94组、全部342组、消退慢的120组。这些是已完成模拟的结果，不是实时估计。' : 'No public Chinese dataset measures how much of an early advantage fades between the zhongkao and the gaokao. The slider picks subsets of the kept settings: the 94 where advantages fade fast, all 342, and the 120 where they fade slowly. These are completed runs, not live estimates.'}</p></div>
    <div className="gz-explore"><label htmlFor="gz-fade">{zh ? f.zh : f.en} <strong>({f.settings})</strong></label><input id="gz-fade" type="range" min="0" max="2" step="1" value={i} onChange={e => setI(Number(e.target.value))} /><div className="gz-ends"><span>{zh ? '消退较快' : 'Fades fast'}</span><span>{zh ? '消退较慢' : 'Fades slowly'}</span></div>
      <div className="gz-big" aria-live="polite">{f.poor.toFixed(1)}% <span>{zh ? `对比 ${f.rich.toFixed(1)}%` : `vs ${f.rich.toFixed(1)}%`}</span></div>
      <p>{zh ? `高能力学生中，较贫困组与较富裕组获得优质大学名额的比例。中考成绩相同时的比例S为${f.S.toFixed(2)}。` : `Able poorer vs richer pupils reaching a selective seat. At equal entrance scores the ratio S is ${f.S.toFixed(2)}.`}</p></div></section>
}

function Shares({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '差距从哪里来' : 'WHERE THE GAP COMES FROM'}</p><h2>{zh ? '六种机制对差距的贡献' : 'Six mechanisms, one gap'}</h2>
    <p>{zh ? '精确Shapley分解把高能力学生的录取差距（平均23.7个百分点）分配给六种机制。家庭环境贡献最大，其次是就近初中的师资、其他录取途径和课外补习；周内寄宿略微缩小差距。' : 'An exact Shapley decomposition divides the able-pupil admission gap (a mean of 23.7 percentage points) among six mechanisms. Home environment contributes most, then neighbourhood junior-school teachers, alternative admission routes and private tutoring. Weekday boarding slightly narrows the gap.'}</p>
    <div className="gz-ratios">{shares.map(m => <div className="gz-ratio" key={m.en}><div className="gz-ratio-label"><strong>{zh ? m.zh : m.en}</strong><b>{m.v > 0 ? '' : '−'}{Math.abs(m.v).toFixed(1)}%</b></div><div className="gz-track"><div className="gz-bar" style={{ width: `${Math.abs(m.v) / 65 * 100}%`, opacity: m.v < 0 ? 0.45 : 1 }} /></div></div>)}</div>
    <p className="gz-caption">{zh ? '家庭环境的作用大小是在一个范围内假设的，并非测量所得。若把它设得较低并假设补习更有效，补习的排名可能超过家庭。' : 'The size of the home contribution is assumed within a range, not measured. When it is set low and tutoring is assumed more effective, tutoring can rank above home.'}</p>
  </section>
}

function Findings({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '其他主要结果' : 'OTHER FINDINGS'}</p><h2>{zh ? '模型还发现了什么' : 'What else the model finds'}</h2>
    {zh ? <>
      <p><strong>很大一部分差距在15岁前形成。</strong>中考成绩相同时，两组的机会接近；许多不平等在考试关口之前已经形成。</p>
      <p><strong>两端差距更大。</strong>最贫困十分之一家庭的高能力学生中，44.3%获得名额，最富裕十分之一为89.7%。</p>
      <p><strong>观察性研究可能低估补习。</strong>在全部342组设定中，高中补习的真实效果都是正的（中位数+0.066个标准差），但控制中考成绩的回归中位估计为−0.004，53%的设定中为零或负。</p>
      <p><strong>“双减”式限制没有确定的效果。</strong>模拟的2021年式校外补习限制对差距没有确定方向的影响。</p>
      <p><strong>学费负担。</strong>公办普通高中学费加空调寄宿费每年3,350元，约占最贫困十分之一高能力获胜者家庭收入中位数的4.7%。</p>
    </> : <>
      <p><strong>Much of the gap is built before age 15.</strong> At equal entrance scores the two groups have close to equal chances; much of the inequality arises before the examination gates.</p>
      <p><strong>The tails are wider.</strong> Among top-tenth-ability pupils, 44.3% from the poorest tenth of local families reach a selective seat, against 89.7% from the richest tenth.</p>
      <p><strong>Observational studies can miss tutoring.</strong> The true effect of senior-high tutoring is positive in all 342 settings (median +0.066 SD), yet a regression controlling for zhongkao scores returns a median of −0.004 SD and is zero or negative in 53% of settings.</p>
      <p><strong>The 2021 restriction has no determinate effect.</strong> The modelled commercial-tutoring restriction does not move the gap in a consistent direction.</p>
      <p><strong>Affordability.</strong> Public senior-high tuition plus air-conditioned boarding costs ¥3,350 a year, 4.7% of the median income of able winners from the poorest tenth of families, before any assistance.</p>
    </>}
  </section>
}

function Why({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '为什么用模拟' : 'WHY A SIMULATION'}</p><h2>{zh ? '没有数据能跟踪同一批学生走完全程' : 'No dataset follows the same pupils all the way'}</h2>
    {zh ? <>
      <p>要回答“有才能的贫困学生能否和有才能的富裕学生一样进入好大学”，需要跟踪同一批学生：从初始能力和家庭财富，到初中师资、补习、寄宿、中考（高中入学考试），再到高考（全国大学入学考试）。中国没有任何公开数据集做到这一点。</p>
      <p>单个阶段的研究分别估计了补习效果、师资差距或寄宿影响，但把这些系数简单相乘会漏掉考试制度的三个特点：名额固定，一个人得到就意味着另一个人失去；早期优势可能消退，也可能累积；名额分配、寄宿周和重新分班等规则会改变家庭资源转化为结果的方式。</p>
      <p>微观模拟是公共政策中的标准方法，常用于数据不完整或无法做实验的情况：欧洲的EUROMOD和美国的TAXSIM税收模型、纽约市高中录取匹配的重新设计，以及美国把结直肠癌筛查年龄从50岁降到45岁的决定，都依靠模拟。</p>
    </> : <>
      <p>To ask whether a talented child from a poorer family has the same shot at a selective university as a talented richer child, you would need to follow the same pupils from starting ability and family wealth, through junior-school teachers, tutoring and boarding, to the zhongkao (the senior-high entrance exam) and the gaokao (the national university entrance exam). No public Chinese dataset does this.</p>
      <p>Studies of single stages have estimated a tutoring effect here and a teacher gap there. Multiplying those numbers together misses three features of an exam system: seats are fixed, so one pupil’s gain is another’s loss; early advantages can fade or compound; and rules such as quotas, boarding weeks and class re-sorting change how family resources turn into results.</p>
      <p>Microsimulation is a standard policy tool when decisions come before complete data or rules cannot be tested by experiment. Europe’s EUROMOD and the US TAXSIM tax models, New York City’s redesigned high-school match and the US decision to lower colorectal-cancer screening from age 50 to 45 all relied on it.</p>
    </>}
  </section>
}

function Calibration({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '如何与现实对照' : 'FITTING IT TO THE REAL WORLD'}</p><h2>{zh ? '20,480种组合，只保留342种' : '20,480 combinations, 342 kept'}</h2>
    {zh ? <>
      <p>模型有42个不确定的输入，例如家庭环境对15岁时成绩的影响有多大、补习有多有效、早期优势消退多快。我们不挑选一组“最佳猜测”，而是在合理范围内抽取20,480种组合，每种都模拟40,000名学生。</p>
      <p>只有同时重现四项真实基准的组合被保留：中考成绩中由家庭财富解释的比例（8%–17%，参照PISA北京-上海-江苏-浙江）；2021年后中考前补习参与率（15%–30%）及最富与最穷四分之一家庭之比（2.5–6.0，来自中国教育财政家庭调查）；高中补习参与率（20%–40%）；另加本地需求筛选。结果是342组。</p>
      <p>每个输入都标明证据等级：广州直接测量、中国其他地区的测量、国际证据、理论或教师观察、以及未测量的关系。校准大大收窄了补习参数，但对高中阶段的优势消退和师资差距约束很少，这正是论文第7节研究议程的出发点。</p>
    </> : <>
      <p>The model has 42 uncertain inputs, such as how much the home environment shapes skill at age 15, how effective tutoring is, and how fast early advantages fade. Rather than pick one set of best guesses, the study draws 20,480 combinations across stated ranges and simulates 40,000 pupils for each.</p>
      <p>Only combinations that reproduce four real-world benchmarks at once are kept: the share of zhongkao score differences explained by family wealth (8–17%, anchored to PISA’s Beijing-Shanghai-Jiangsu-Zhejiang sample); post-2021 tutoring participation before the zhongkao (15–30%) and its ratio between the richest and poorest quarters of families (2.5–6.0, from the China Institute for Educational Finance Research household survey); and senior-high tutoring participation (20–40%), plus a local-demand screen. That leaves 342.</p>
      <p>Every input is labelled by the strength of its evidence: direct Guangzhou measurement, measurement elsewhere in China, international evidence, theory or teacher observation, or an unmeasured relationship swept across a wide range. The benchmarks pin down tutoring sharply but leave senior-high fade-out and teacher gradients open, which is why the paper ends with a research agenda.</p>
    </>}
  </section>
}

function Robustness({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '冻结的模型，两项稳健性检验' : 'A FROZEN MODEL, TWO ROBUSTNESS CHECKS'}</p><h2>{zh ? '换一套全国数据，结论是否改变？' : 'Do the conclusions survive national data?'}</h2>
    {zh ? <>
      <p>342组的广州模型确定后即被冻结。随后用另一套数据重新检验：<a href={links.yang}>Yang（2026）</a>根据<a href={links.cfps}>中国家庭追踪调查（CFPS）</a>2018–2022年得出的全国补习参与率和收入梯度。</p>
      <p>检验A在四项广州基准之外再加三项CFPS区间（保留97组）；检验B去掉补习四分位比（保留317组）。两项检验中，主要比例保持接近（T为1.68–1.70，S为1.05），六种机制的排序不变。替换其他筛选条件时，结论也相似。<a href={links.cfpsCode}>检验的代码和结果</a>。</p>
      <p>这些检验说明结论不依赖某一项校准选择，但不能证明模拟“正确”。CFPS区间是描述性的，不是置信区间，而且覆盖全国城乡12–18岁儿童，不只是广州。</p>
    </> : <>
      <p>Once the 342-setting Guangzhou model was settled, it was frozen. It was then rechecked against a different source: national tutoring participation and income gradients that <a href={links.yang}>Yang (2026)</a> derived from the <a href={links.cfps}>China Family Panel Studies (CFPS)</a>, 2018–2022.</p>
      <p>Check A keeps all four Guangzhou benchmarks and adds three CFPS bands (97 settings pass). Check B drops the tutoring quartile ratio (317 pass). In both, the headline ratios stay close (T 1.68–1.70, S 1.05) and the ranking of the six mechanisms is unchanged. Swapping in alternative screens gives similar results. <a href={links.cfpsCode}>Code and results for these checks</a>.</p>
      <p>These checks show the conclusions do not hinge on one calibration choice. They cannot prove a simulation correct: the CFPS bands are descriptive rather than confidence intervals, and they cover urban and rural children aged 12–18 across China, not Guangzhou alone.</p>
    </>}
  </section>
}

function Deciles({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '最穷与最富的十分之一' : 'BOTTOM TENTH VS TOP TENTH'}</p><h2>{zh ? '两端差距几乎翻倍' : 'At the extremes the gap nearly doubles'}</h2>
    <div className="gz-ratios">{[[zh ? '最贫困十分之一家庭' : 'Poorest tenth of local families', 44.3], [zh ? '较贫困40%' : 'Poorer 40%', 56.7], [zh ? '较富裕40%' : 'Richer 40%', 82.8], [zh ? '最富裕十分之一家庭' : 'Richest tenth of local families', 89.7]].map(([label, v]) => <div className="gz-ratio" key={label as string}><div className="gz-ratio-label"><strong>{label}</strong><b>{(v as number).toFixed(1)}%</b></div><div className="gz-track"><div className="gz-bar" style={{ width: `${v}%` }} /></div></div>)}</div>
    <p>{zh ? '起始能力位于前十分之一的本地学生中获得优质大学名额的比例（342组设定的中位数）。从“底线”看，最贫困家庭的高能力学生获得名额的可能性是普通学生的四倍多；从“公平竞争”看，他们的机会约为最富裕同龄人的一半。' : 'Share of local pupils in the top tenth of starting ability who reach a selective seat (medians across the 342 settings). Judged as a floor, an able pupil from the poorest tenth is more than four times as likely as the average pupil to win a seat. Judged as fair competition, they have about half the chance of an equally able peer from the richest tenth.'}</p>
  </section>
}

function Useful({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '对社会科学研究者的用处' : 'WHY SOCIAL SCIENTISTS MIGHT USE IT'}</p><h2>{zh ? '一个可以检查、修改和移植的工具' : 'A tool you can inspect, change and carry elsewhere'}</h2>
    {zh ? <ul>
      <li><strong>说明回归为何会漏掉效果。</strong>模型中高中补习的真实效果始终为正（+0.066个标准差），但常见的控制中考成绩的回归中位估计为−0.004，53%的设定中为零或负，因为家庭会根据成绩决定是否补习。</li>
      <li><strong>每个假设都公开并在范围内变化。</strong>读者可以看到哪些结论稳健、哪些取决于未测量的参数。</li>
      <li><strong>规则与参数分开。</strong>替换录取规则并按当地基准重新校准，就能用于北京、上海或首尔。</li>
      <li><strong>产生可检验的研究议程。</strong>论文列出16个可测量的问题，其中几个可以在一所学校内开始。</li>
    </ul> : <ul>
      <li><strong>It shows why regressions can miss effects.</strong> In the model the true effect of senior-high tutoring is always positive (+0.066 SD), yet the usual regression controlling for zhongkao scores returns a median of −0.004 SD and is zero or negative in 53% of settings, because families choose tutoring in response to scores.</li>
      <li><strong>Every assumption is explicit and swept.</strong> You can see which conclusions are robust and which depend on unmeasured inputs.</li>
      <li><strong>Rules are separate from parameters.</strong> Swap in local admission rules and recalibrate against local benchmarks to study Beijing, Shanghai or Seoul.</li>
      <li><strong>It produces a testable research agenda.</strong> The paper lists 16 measurable questions, several of which could begin inside a single school.</li>
    </ul>}
  </section>
}

function GetCode({ zh }: { zh: boolean }) {
  return <section className="gz-section"><p className="gz-kicker">{zh ? '获取全部代码' : 'GET EVERYTHING'}</p><h2>{zh ? '下载、运行，或让你的AI来读' : 'Download it, run it, or point your AI at it'}</h2>
    {zh ? <>
      <p>所有代码、参数来源和保存的结果都是公开的。</p>
      <ul>
        <li><strong>让AI助手帮你：</strong>把探索器网址 <a href={links.explorerUrl}>{links.explorerUrl}</a> 或GitHub仓库 <a href={links.repo}>{links.repo}</a> 交给你的AI助手，请它解释或重新运行模型。</li>
        <li><strong>自己运行：</strong>如果你熟悉Python，下载<a href={links.zip}>模型压缩包</a>，按README运行 <code>research/guangzhou-final/final_arms.py</code>。它会先检查能否精确重现保存的结果。</li>
        <li><strong>阅读：</strong><a href={links.paper}>在线论文</a> · <a href={links.pdf}>PDF</a> · <a href={links.word}>Word</a> · <a href={links.code}>最终代码</a></li>
      </ul>
    </> : <>
      <p>All the code, parameter sources and saved results are public.</p>
      <ul>
        <li><strong>Ask your AI:</strong> point your AI assistant at the Explorer, <a href={links.explorerUrl}>{links.explorerUrl}</a>, or the GitHub repository, <a href={links.repo}>{links.repo}</a>, and ask it to explain or rerun the model.</li>
        <li><strong>Run it yourself:</strong> if you know Python, download the <a href={links.zip}>model bundle</a> and follow its README, starting with <code>research/guangzhou-final/final_arms.py</code>. It first checks that it reproduces the saved results exactly.</li>
        <li><strong>Read:</strong> <a href={links.paper}>paper online</a> · <a href={links.pdf}>PDF</a> · <a href={links.word}>Word</a> · <a href={links.code}>final model code</a></li>
      </ul>
    </>}
  </section>
}

function Sources({ zh }: { zh: boolean }) {
  const refs: [string, string][] = [
    ['Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. Economies, 14(9), 415.', 'https://doi.org/10.3390/economies14090415'],
    ['China Family Panel Studies (CFPS), Institute of Social Science Survey, Peking University.', links.cfps],
    ['Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring. Oxford Review of Education, 44(2), 221–238.', 'https://doi.org/10.1080/03054985.2017.1389710'],
    ['Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children’s educational performance in contemporary China. Chinese Sociological Review, 48(1), 64–82.', 'https://doi.org/10.1080/21620555.2015.1096193'],
    ['Zheng, Q., & Yu, A. (2024). Inequality in the shadow: The role of private tutoring in SES achievement gaps. Social Science Research, 122, 103053.', 'https://doi.org/10.1016/j.ssresearch.2024.103053'],
    ['Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances. China Economic Review, 55, 143–167.', 'https://doi.org/10.1016/j.chieco.2019.03.004'],
  ]
  return <section className="gz-section"><p className="gz-kicker">{zh ? '资料来源与相关论文' : 'SOURCES AND RELATED PAPERS'}</p><h2>{zh ? '模型依据的研究' : 'Research the model builds on'}</h2>
    <ul>{refs.map(([r, u]) => <li key={u}><a href={u}>{r}</a></li>)}</ul>
    <p className="gz-caption">{zh ? <>完整参考文献见<a href={links.paper}>论文</a>。</> : <>The full reference list is in the <a href={links.paper}>paper</a>.</>}</p>
  </section>
}

export function Guangzhou({ language }: { language: Language }) {
  const zh = language === 'zh-Hans'
  return <main id="main-content" className="gz">
    <header className="gz-hero"><div className="gz-wrap">
      <p className="gz-kicker">{zh ? '教育世界地图 · 主打模型 · 广州' : 'ATLAS OF EDUCATION · FEATURED MODEL · GUANGZHOU'}</p>
      <h1>{zh ? <>考试机器<br /><em>能找到人才吗？</em></> : <>Does the sorting machine<br /><em>find talent?</em></>}</h1>
      <p className="gz-lead">{zh ? '影子教育、寄宿与家庭背景如何影响广州高能力学生的升学机会。' : 'Shadow education, boarding and family background in Guangzhou.'}</p>
      <p>{zh ? '在20,480组参数设定中，有342组符合四项实证基准。在这些设定中，较贫困40%家庭的高能力本地学生有56.7%获得优质大学名额，较富裕40%为82.8%。' : 'Of 20,480 parameter settings, 342 match four empirical benchmarks. In them, a median 56.7% of able local pupils from the poorer 40% of families reach a selective university seat, against 82.8% from the richer 40%.'}</p>
      <div className="gz-actions"><a className="gz-primary" href={links.explorer}>{zh ? '打开广州探索器' : 'Open the Guangzhou Explorer'}</a><a href={links.paper}>{zh ? '在线阅读论文（英文）' : 'Read the paper online'}</a><a href={links.pdf}>PDF</a><a href={links.word}>Word</a></div>
    </div></header>
    <div className="gz-wrap">
      <aside className="gz-note"><strong>{zh ? '这是模拟研究，不是调查。' : 'A simulation, not a survey.'}</strong> {zh ? '结果描述在明确假设下的合成队列，不是对广州真实录取差距或政策因果效果的估计。' : 'These results describe synthetic cohorts under stated assumptions. They are not estimates of Guangzhou’s actual admission gaps or causal effects of policy.'}</aside>
      <Why zh={zh} />
      <Pathways chinese={zh} />
      <Calibration zh={zh} />
      <Robustness zh={zh} />
      <Deciles zh={zh} />
      <Ratios zh={zh} />
      <Fade zh={zh} />
      <Shares zh={zh} />
      <Findings zh={zh} />
      <Useful zh={zh} />
      <section className="gz-section"><p className="gz-kicker">{zh ? '方法' : 'HOW IT WAS BUILT'}</p><h2>{zh ? '透明的微观模拟' : 'A transparent microsimulation'}</h2>
        <p>{zh ? '模型结合广州2025–2026年的招生规则、规定收费和已发表研究，生成40,000名合成学生，跟踪他们从家庭和初中到中考、高中分班、补习，再到相当于全队列10%的模拟优质大学名额。每组设定在规定范围内抽取参数；只有符合四项实证基准并通过本地需求筛选的342组被保留。' : 'The model combines Guangzhou’s 2025–2026 admission rules, regulated fees and published research. It creates 40,000 synthetic pupils and follows them from home and junior school through the zhongkao, senior-high placement and tutoring to a simulated selective-university place equal to 10% of the cohort. Each setting draws its inputs from stated ranges; only the 342 that match four empirical benchmarks and pass a local-demand screen are kept.'}</p>
        <p>{zh ? '验证包括：简化线性版本的解析解、独立模拟器对照、Lean证明助手检查、对广州216所真实校园的核对，以及跨模型代码审查。每个数字都由保存的输出文件生成。' : 'Checks include an analytic solution of a simplified linear version, an independent simulator, the Lean proof assistant, comparison with Guangzhou’s 216 real campuses, and cross-model code review. Every number is written from saved output files.'}</p>
        <div className="gz-actions"><a className="gz-primary" href={links.explorer}>{zh ? '在探索器中查看全部结果' : 'See every result in the Explorer'}</a><a href={links.code}>{zh ? '代码和保存的结果 ↗' : 'Code and saved results ↗'}</a><a href={links.zip}>{zh ? '下载模型压缩包' : 'Download the model (zip)'}</a></div>
      </section>
      <GetCode zh={zh} />
      <Sources zh={zh} />
    </div>
  </main>
}
