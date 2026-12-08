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
      <Ratios zh={zh} />
      <Fade zh={zh} />
      <Shares zh={zh} />
      <Findings zh={zh} />
      <Pathways chinese={zh} />
      <section className="gz-section"><p className="gz-kicker">{zh ? '方法' : 'HOW IT WAS BUILT'}</p><h2>{zh ? '透明的微观模拟' : 'A transparent microsimulation'}</h2>
        <p>{zh ? '模型结合广州2025–2026年的招生规则、规定收费和已发表研究，生成40,000名合成学生，跟踪他们从家庭和初中到中考、高中分班、补习，再到相当于全队列10%的模拟优质大学名额。每组设定在规定范围内抽取参数；只有符合四项实证基准并通过本地需求筛选的342组被保留。' : 'The model combines Guangzhou’s 2025–2026 admission rules, regulated fees and published research. It creates 40,000 synthetic pupils and follows them from home and junior school through the zhongkao, senior-high placement and tutoring to a simulated selective-university place equal to 10% of the cohort. Each setting draws its inputs from stated ranges; only the 342 that match four empirical benchmarks and pass a local-demand screen are kept.'}</p>
        <p>{zh ? '验证包括：简化线性版本的解析解、独立模拟器对照、Lean证明助手检查、对广州216所真实校园的核对，以及跨模型代码审查。每个数字都由保存的输出文件生成。' : 'Checks include an analytic solution of a simplified linear version, an independent simulator, the Lean proof assistant, comparison with Guangzhou’s 216 real campuses, and cross-model code review. Every number is written from saved output files.'}</p>
        <div className="gz-actions"><a className="gz-primary" href={links.explorer}>{zh ? '在探索器中查看全部结果' : 'See every result in the Explorer'}</a><a href={links.code}>{zh ? '代码和保存的结果 ↗' : 'Code and saved results ↗'}</a><a href={links.zip}>{zh ? '下载模型压缩包' : 'Download the model (zip)'}</a></div>
      </section>
    </div>
  </main>
}
