import type { Language } from '../types'
import type { Text } from './types'

/** The text in the reader's language, or English with `fallback: true` when there is no translation yet. */
export function pick(text: Text, language: Language): { value: string; fallback: boolean } {
  if (language === 'en') return { value: text.en, fallback: false }
  if (language === 'zh-Hans' && text.zh) return { value: text.zh, fallback: false }
  return { value: text.en, fallback: true }
}

/** Chrome strings for project pages. Kept here so a project page never loads the 680 KB site dictionary. */
const chrome: Record<string, { zh: string }> = {
  'Atlas Worlds': { zh: 'Atlas 世界' },
  'All projects': { zh: '全部项目' },
  'Skip to content': { zh: '跳到正文' },
  'Why is this a question?': { zh: '为什么这是个问题？' },
  'What others found': { zh: '已有研究发现了什么' },
  'How the model works': { zh: '模型如何运作' },
  'If you assume…': { zh: '如果你假设……' },
  'Why it matters': { zh: '为什么重要' },
  'What we’re unsure about': { zh: '我们还不确定的地方' },
  'Run it yourself': { zh: '自己运行' },
  'Explore': { zh: '探索' },
  'Read more': { zh: '延伸阅读' },
  'What changed': { zh: '更新记录' },
  'What we see': { zh: '现实中观察到的' },
  'Closest to what we see': { zh: '最接近现实' },
  'None of these worlds reproduces what we see.': { zh: '这些设定都无法再现现实中观察到的结果。' },
  'Matching the real numbers does not prove an assumption is true; other assumptions might match too.': { zh: '与真实数字吻合并不能证明某个假设为真；其他假设也可能吻合。' },
  'Real-world data': { zh: '真实数据' },
  'Simulated': { zh: '模拟结果' },
  'Ruled out': { zh: '已排除' },
  'Open question': { zh: '悬而未决' },
  'Method': { zh: '方法' },
  'Range across runs': { zh: '多次运行的范围' },
  'What we got wrong before': { zh: '我们之前的错误' },
  'Download the kit': { zh: '下载工具包' },
  'Copy prompt': { zh: '复制提示词' },
  'Copied': { zh: '已复制' },
  'Check the download': { zh: '核对下载文件' },
  'Numbers as text': { zh: '数字（文字版）' },
  'Stored model run': { zh: '已存储的模型运行' },
  'Stored results, revealed': { zh: '已存储的结果' },
  'Diagram, no data': { zh: '示意图（无数据）' },
  'English': { zh: 'English' },
  'Home': { zh: '首页' },
  'Guangzhou': { zh: '广州' },
  'Pinnacle Point': { zh: 'Pinnacle Point' },
  'Research': { zh: '研究成果' },
  'Research with results': { zh: '有结果的研究' },
  'Experimental': { zh: '实验中' },
  'Teaching': { zh: '教学' },
  'What didn’t work': { zh: '没有成功的尝试' },
  'Everything': { zh: '全部内容' },
  'About': { zh: '关于' },
  'Menu': { zh: '菜单' },
  'Close': { zh: '关闭' },
  'Site': { zh: '网站导航' },
  'Read the full page': { zh: '阅读完整页面' },
  'Run any of these yourself': { zh: '每个模型都可以自己运行' },
  'Why I model': { zh: '我为什么做模型' },
  'Page': { zh: '页面' },
  'Workbench': { zh: '工作台' },
  'Write-up': { zh: '文章' },
  'Lab': { zh: '实验室' },
  'Write-up coming': { zh: '文章撰写中' },
}
export function chromeText(value: string, language: Language): string {
  return language === 'zh-Hans' ? chrome[value]?.zh ?? value : value
}
