# Revision 2.5 — Part C: search-only verification (Guangzhou model)

Compiled 4 Dec 2026 by `rev25-search`. No code, no repo changes, no commits. All pages fetched directly from the live web on 4 Dec 2026 (some official Chinese hosts block the `web_fetch` proxy, so pages were retrieved over plain HTTPS and parsed locally; literature metadata via Crossref / OpenAlex / ERIC APIs).

**Summary: of 16 numbered items — 9 verified, 3 partly verified (one half official/derived or seats-only), 2 secondary only, 2 not found.** The two errors in Trey's curriculum map are both confirmed and corrected (item 3).

Status key: `verified` = number found at the stated locator in a primary/official document; `secondary only` = number found only in a news/proposal/secondary document, or derived by arithmetic from official inputs; `not found` = no credible published number located.

---

## 1. Kindergarten claims

### 1a. 8.74% non-inclusive kindergarten share — **verified**

- **Claim:** non-inclusive (非普惠性) kindergartens hold 8.74% of Guangzhou's kindergarten children (attributed to Guangzhou Education Bureau 2025 statistics).
- **Source:** 《2025年广州市教育事业发展统计公报》, 广州市教育局 (Guangzhou Education Bureau), published 2026-06-15.
  - https://jyj.gz.gov.cn/gk/sjtj/content/post_10855964.html (mirror: https://jyj.gz.gov.cn/gkmlpt/content/10/10855/mpost_10855961.html)
- **Locator:** §一 学前教育, paragraph 2.
- **Exact numbers (verbatim from the bulletin):** 全市共有幼儿园 2,161 所，其中普惠性幼儿园 1,845 所，占 85.38%；在园幼儿约 **51.10 万人**，其中普惠性幼儿园在园幼儿约 **46.63 万人**，占 **91.26%**.
- **The 8.74%:** 100% − 91.26% = **8.74%** of children in non-inclusive kindergartens (≈ 51.10 − 46.63 = 4.47万 children). The bulletin does not print "8.74%" itself; it prints the inclusive share 91.26% from which it follows exactly.
- **Caveat:** do not confuse the child share (8.74%) with the *institution* share (2,161 − 1,845 = 316 kindergartens = 14.62%).

### 1b. Wang et al. (2024) preschool quality +0.11 SD / attendance +0.47 SD — **verified, one attribution caveat**

- **Paper:** Wang, L., Jiang, D., Pang, J., Yang, C., Zhang, S., & Rozelle, S. (2024). *Preschool quality and developmental outcomes of preschool children in rural China: Evidence from longitudinal and subgroup analyses.* **Children and Youth Services Review**, 166 (Nov 2024), article 107956. DOI: 10.1016/j.childyouth.2024.107956.
- **Locator:** abstract (verified via Semantic Scholar API record for the DOI; Crossref confirms authors/journal/date).
- **Data:** 1,285 children and 683 teachers in 382 preschools, rural western China.
- **Exact figures (abstract):** preschool **attendance** → **+0.47 SD** (p = 0.001) in cognitive development; **global preschool quality** → **+0.11 SD** (p = 0.001); structural quality → +0.09 SD (p = 0.004). Subgroup analyses: children from disadvantaged backgrounds (developmentally delayed before age 3; lower-educated parents; poorer families; rural preschools) benefited more.
- **Caveat:** the +0.11 SD is the **average** effect of global quality, *not* a separate disadvantaged-only estimate. So "≈ +0.11 SD for disadvantaged children" is a conflation of two results: the +0.11 SD quality effect and the (qualitative) finding that it is concentrated among disadvantaged children. The README's sentence "Wang et al. 2024 (quality premium concentrated among disadvantaged children)" is supported; "0.11 SD for disadvantaged" is not literally reported.

### 1c. 2025 Shanghai/Guizhou study, n = 697, null by Grade 2 — **verified**

- **Paper:** Rao, N., Yang, Y.-H., Gong, J., Su, Y., Perlman, M., Sun, J., Zhang, L., & Zhou, J. (2025). *Regional Disparities in Family Environments, Preschool Quality and Early School Attainment in China.* **International Journal of Early Childhood.** DOI: 10.1007/s13158-025-00418-4.
- **Locator:** abstract (OpenAlex record for the DOI).
- **Exact figures:** **N = 697** children (M age 57.6 months; 367 boys), **52 classrooms in 29 preschools** in **Shanghai and Guizhou**; assessed in preschool (Fall 2017 and Summer 2019) and in **Grade 2 (Fall 2020)**.
- **Finding (verbatim):** "When we controlled for children's baseline abilities and family characteristics, results showed limited associations with child outcomes three years later at Grade 2… **In both regions, preschool quality was not associated with child outcomes.**"
- **Caveat:** home environment (not preschool quality) was the factor with some associations; the null is specifically about *preschool quality* by Grade 2.

---

## 2. Guangzhou data

### 2a. Household income distribution and household median — **verified (official series); household median = secondary only (derived)**

- **Official 2025 levels** — 《2025年广州市国民经济和社会发展统计公报》, 广州市统计局, §九 人民生活和社会保障:
  - https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_10804075.html
  - 全年广州居民人均可支配收入 **80,591 元** (+3.6%); 城镇居民 **86,069 元** (+3.2%); 农村居民 **43,145 元** (+5.5%); 人均消费支出 49,177 元; 全体居民恩格尔系数 30.6%.
  - 年末常住人口 1,910.10 万; 户籍人口 1,091.14 万; 城镇化率 87.56%.
- **Distribution (quintiles)** — 《广州统计年鉴-2022》表 8-4《按收入五等份分组的城镇居民人均收支及构成 (2021年)》:
  - http://tjj.gz.gov.cn/datav/admin/home/www_nj/2022/directory/08/html/08-04.htm
  - 2021 urban per-capita disposable income by quintile: 总平均 **74,416.17**; 低收入户 **37,849.50**; 中等偏下 **55,472.76**; 中等 **75,947.16**; 中等偏上 **92,787.27**; 高收入户 **127,548.05** 元/yr.
  - (Quintile tables were discontinued after 2021 — the pack's §6 is correct that no later official quintiles exist.)
- **Household size** — 《广州市第七次全国人口普查公报（第一号）》 §三 户别人口, 2021-05-18:
  - http://tjj.gz.gov.cn/stats_newtjyw/tjsj/tjgb/glpcgb/content/post_8540192.html
  - 家庭户 7,185,023 户, 家庭户人口 15,977,731; **平均每个家庭户 2.22 人**.
- **Household median:** no official Guangzhou *household median* is published anywhere. The pack's **≈163,000 元/yr** is [DERIVED]: official mean per-capita 84,356 (2026 estimate) × lognormal median/mean factor (σ ≈ 0.53) × household size 2.22 ≈ 163,000. This is arithmetic on official inputs, not a published statistic — status **secondary only (derived)**.

### 2b. Non-local share of 2026 zhongkao candidates — **verified**

- **Source (primary):** 广州市招生考试委员会办公室《2026年广州市中考志愿填报准时结束》, published 2026-06-05.
  - https://gzzk.gz.gov.cn/gkmlpt/content/10/10844/post_10844384.html
- **Locator:** body paragraph 3.
- **Exact numbers:** 2026 填报志愿考生 **149,479 人**; 其中广州市户籍考生 **117,827 人**; **非广州市户籍考生 31,652 人**; 其中符合报考公办普通高中条件的随迁子女考生 **29,451 人**.
- **Shares (derived):** non-hukou = 31,652 / 149,479 = **21.17%**; eligible 随迁子女 = 29,451 / 149,479 = **19.70%**.
- Cross-check (secondary): 南方日报 via gd.gov.cn, 2026-06-08 — https://www.gd.gov.cn/gdywdt/dsdt/content/post_4908006.html — same numbers.

### 2c. Non-local cap: 8–18% in 2026, 8–20% from 2027 — **verified**

- **2026 rule (8–18%)** — 《2026年广州市高中阶段学校招生考生报考范围一览表》 (市招考办 table), item 4:
  - https://www.xkb.com.cn/articleDetail/495176 (新快网 reproduction of the official table)
  - Verbatim: "省、市属和各区公办普通高中招收非政策性照顾的非广州市户籍初中毕业生的计划为该校当年招生计划的 **8%至18%**。区属公办普通高中的具体比例由各区根据实际情况确定，省市属公办普通高中的具体比例由学校自行确定。"
- **2027–2029 rule (8–20%)** — 广州市教育局《2027年—2029年广州中考新政》 press release:
  - https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10298282.html
  - Verbatim: "公办普通高中招收随迁子女计划比例上限从'8%—18%'调整为'**8%—20%**'" and "相较原本的'8%至18%'，比例上限提高了2%".
- **Caveat:** the parameter register's phrasing "2026 rules: 8–15% core districts, 8–18% outer" is *not* what the 2026 报考范围表 says — that table gives a uniform 8–18% range, with the district-level number to be set by each district. Treat "8–15% core" as unverified.

### 2d. Private senior-high fees (2026) — **secondary only**

- There is **no citywide machine-readable official fee schedule** online; fees are printed per school in the 《2026年广州市高中阶段学校报考指南》 (PDF, not freely downloadable as data).
- **Newspaper report citing the 报考指南:** 新快报, 2026-05-19, p. A16, "学费标准下降、民办公费班计划数大幅增加、新设民办普高线" — https://ep.ycwb.com/epaper/xkb/resfile/2026-05-19/A16/xkb20260519A16.pdf
  - 广州市明贤实验高级中学: 2025 **39,000 元/学期** → 2026 **26,000 元/学期** (one-year fee down 26,000).
  - 广州市新亚高级中学: 2025 **34,000 元/学期** → 2026 **22,000 元/学期** (down 24,000/yr).
  - Another school in the article: 2026 高一/高二 **19,800 元/学期**, 高三 **26,800 元/学期**.
  - 广州市黄广中学 2026: total plan 300, 公费班 30; 公费班学费按公办标准; 住宿费 3,000 元/学期; in 2025 黄广 took only 自费生, 末位 673 分.
- **Range in the dossier (secondary):** 普通班 22,000–50,000 元/学期; 国际课程 49,000–164,000 元/学期 (research/guangzhou-revision-2.4/plain-paper/huamei-report.md and record/dossier/07_costs.md).
- **Model relevance:** `PRIVATE_COST = 75,000 元/yr` ≈ 37,500 元/semester, inside the observed 22,000–50,000 普通班 band.

### 2e. 2025 private-place completion 60.4% — **secondary only**

- **Source:** 广州市政协 (CPPCC Guangzhou) website, 2026-01-21, 市政协委员胡国胜 (民盟广州市教育委员会主任) 提案报道, "市政协委员胡国胜：推动民办高中分类发展，破解结构性困境":
  - https://www.gzzx.gov.cn/index/wyfc/wyzxd/202601/t20260121_168949.htm
  - Verbatim: "2025年总体招生计划完成率仅为**60.4%**，较上年进一步下降，部分学校甚至出现'零录取'现象"; also "2025年普通高中招生计划较上年增长12.51%，公办学位占比达77.57%".
- **Caveat:** this is a CPPCC member's proposal statement, not a 市教育局 statistical release. A second CPPCC page (garbled encoding) adds 2024 = 64.95% (−4.55 pp) and a gap of 7,676 — cite only after re-checking the encoding or the original proposal PDF.
- **Context (official numbers, secondary reporting of 市招考办 data):** 2025 overall public-HS plan completion before 补录 was 89.4% (90,476 plans, 80,855 admitted), while 民办普高+中外合作 accounted for 99.9% of the *increase* in 补录 plans — 南方都市报, 2025-07-27 — https://static.nfnews.com/content/202507/27/c11555475.html. Consistent with the 民办 sector being the weak segment.

### 2f. Art-exam and HK/Macau/Taiwan counts — **seat counts verified; candidate counts not found**

- **Art (seats, not candidates):** 2026 admissions plan:
  - 第一批次（外语、艺术类）**1,222** places (2025: 1,184).
  - 第一批次 特长生 3,646 places total = 体育类 1,905 + **艺术类 1,741**; 美术 **523** places.
  - Sources: 自主选拔在线 reproduction of the official 2026 plan table — https://www.zizzs.com/gk/zhongkao/221467.html ; 羊城晚报 2026-04-13 — https://ep.ycwb.com/epaper/ycwb/html/2026-04/13/content_2980_747953.htm ; 广州日报 via gd.gov.cn 2026-04-07 — http://www.gz.gov.cn/zwgk/zdlyxxgkzl/jy/content/mpost_4879108.html
  - **No published count of Guangzhou art-exam (艺术类高考) candidates** was found. The model's `ART_SHARE` (0–6% of cohort) cannot be checked against a candidate count, only against seat counts (1,222 + 1,741 of 101,720 plan ≈ 2.9%).
- **HK/Macau/Taiwan:** 2026 公办港澳子弟班 plan **720** places (2025: 600; +120) — 南方都市报 via gz.gov.cn, 2026-05-18 — https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10844890.html; private 港澳台班 plans exist (e.g., 华美 100). **No published Guangzhou-specific candidate count** for the 港澳台侨联考 was found; only national/aggregate secondary figures (e.g., a 2026-05-18 Sohu article), which I did not verify and would not cite.

### 2g. Exam test-retest reliability — **not found (test-retest); one published reliability estimate verified for a different quantity**

- **No test-retest reliability estimate** for Guangzhou zhongkao or for gaokao was located in any credible published source.
- Closest published measurement estimate (verified): Jiang, C., Kim, D.-H., Wang, C., & Wang, J. (2019). *Premises and Challenges of High-Stakes Examinations: National Higher Education Entrance Examination Mathematics Test Scores in China.* **Journal of Applied Educational and Policy Research, 4(1)**. DOI: 10.55370/jaepr.v4i1.768 (PDF: https://journals.charlotte.edu/jaepr/article/download/768/774).
  - Rasch analysis of the 2014 gaokao mathematics test: item reliability **.99** (item separation 11.79); **person reliability 0.67 (lower bound) / 0.73 (upper bound)**; person separation 1.43 / 1.66.
  - This is internal-consistency / person-separation reliability, not test-retest — do not label it as test-retest in the paper.

### 2h. Teacher-effect SD source behind "0.17–0.50 SD" — **not found (source unnamed; range not supported as a single study's SD)**

- The register (`research/guangzhou-revision-2.4/PARAMETER_PROVENANCE.md`, `TEACH_SD` row) says only "literature range for teacher effects roughly 0.17-0.50 SD, narrowed to 0.15-0.45 (ASSUMPTIONS.md)" and itself marks it "named motivation is not calibration". No paper is named anywhere in the repo.
- No single study reporting a teacher-effect **SD of 0.17–0.50** was located. Verified adjacent literature:
  - Rivkin, S. G., Hanushek, E. A., & Kain, J. F. (2005). *Teachers, Schools, and Academic Achievement.* **Econometrica 73(2): 417–458.** DOI: 10.1111/j.1468-0262.2005.00584.x. Abstract (Econometric Society page): teacher-quality variation is large enough that "the effects of a costly ten student reduction in class size are smaller than the benefit of moving one standard deviation up the teacher quality distribution"; teacher quality is poorly explained by observables. (The paper's widely quoted ~0.11 SD estimate is not stated in the abstract — flag if quoted.)
  - Nye, B., Konstantopoulos, S., & Hedges, L. V. (2004). *How Large Are Teacher Effects?* **Educational Evaluation and Policy Analysis 26(2).** ERIC record: random-assignment estimates "similar in magnitude to those of previous econometric studies", larger in mathematics than reading, and much larger teacher-effect variance in low-SES schools (no single SD number in the abstract).
  - Chinese secondary estimates (from the saved search notes in Trey's dossier, `数据/q2.txt` — **not independently primary-verified**): Zhou (2018) junior-high value-added teacher effects 0.17–0.21 SD (math), 0.19–0.25 (Chinese), 0.15–0.19 (English); 雷万鹏 & 马红梅 (2022), 22 counties in Hubei/Guangdong: replacing a median teacher with a top-16% teacher raises class achievement 0.3–0.5 SD, and replacing the median teacher with the worst teacher lowers it 0.5–0.7 SD.
- **Reading:** the low end of the model range (0.17) matches Chinese junior-high estimates; the high end (0.50) matches a *median-to-top-16% teacher gap*, which is not an SD. "0.17–0.50 SD" therefore conflates two quantities. Status: not found as stated.

### 2i. Fade-out literature for `DECAY` — **verified**

- **Study:** Jacob, B. A., Lefgren, L., & Sims, D. P. (2010). *The Persistence of Teacher-Induced Learning.* **Journal of Human Resources 45(4): 915–943.** DOI: 10.3368/jhr.45.4.915.
  - JHR abstract (via OpenAlex): "teacher-induced learning has low persistence, with **three-quarters or more fading out within one year**."
  - NBER Working Paper 14065 (2008), same paper: "our point estimates suggest a **one-year persistence of about one-fifth** and rule out a one-year persistence rate higher than one-third." https://www.nber.org/papers/w14065
- **Implication for `DECAY` (swept 0–0.9):** the US teacher-value-added evidence implies 67–80% of the teacher component fades within one year, i.e. a `DECAY` near 0.7–0.9 on a one-year horizon is the empirically supported end; `DECAY` near 0 is not supported by this literature (it is the Caplan/lock-in alternative the register flags as unmeasured).

### 2j. Elite (示范性高中) seat share vs `ELITE = 10%` — **official shares verified; `ELITE = 10%` does not match the 示范性 share**

- **2026 plan totals:** 普通高中招生计划 **101,720** (2025: 90,476; +11,244); 公办 **77,242** (75.9%); 公办 + 民办公费班 **79,211** (77.87%); 民办普高 **22,509** (22.1%), of which 公费班 1,969; 省市属普高 **14,260** (14.0% of plan; +1,594). Source: 南方都市报 via gd.gov.cn, 2026-05-18 — https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10844890.html (same article on 网易: https://www.163.com/dy/article/KT7NKBD405129QAF.html).
- **名额分配 (quota) 2026:** 31,858 places = **31.32%** of the total plan; schools = 86 schools/109 campuses: 国家级示范性 43 schools/61 campuses → 19,319 places; 市示范性 27/31 → 8,318; 省一级 9 → 2,511; 优质 7/8 → 1,710. Source: 南方日报 via gd.gov.cn, 2026-05-13 — https://www.gd.gov.cn/gdywdt/dsdt/content/mpost_4896219.html
  - **Rule (official):** 公办的示范性普通高中（含国家级、市示范性）和省一级普通高中应将**不低于50%**的招生计划分配到初中；中考服务平台按**招生总计划的50%**计算名额分配计划. Source: 市招考办《关于做好2026年普通高中名额分配招生工作的通知》, 2026-04-27 — https://www.gz.gov.cn/xw/tzgg/content/mpost_10788681.html
- **Derived shares:** 示范性高中（国家级+市级）plans ≈ 2 × (19,319 + 8,318) = **55,274** seats = **54.3%** of the 101,720 plan; 示范性+省一级+优质 ≈ 2 × 31,858 = **63,716** = **62.6%**.
- **Conclusion:** `ELITE = 10%` (top decile of the cohort; 10% of the ~151,000 cohort ≈ 15,100 pupils) is **not** the official 示范性高中 share (≈54%). The closest official anchor to a "top decile" elite tier is the 省市属普高 total: 14,260 seats = 14.0% of the plan, or 9.5% of the 149,479 candidates — close to 10%. The paper should either redefine `ELITE` as "省市属/top-tier schools (≈10–14% of places)" or report the 54% 示范性 share as a mismatch.

---

## 3. Trey's school-lines CSV and curriculum map — **files found (data), map file itself not found; both errors corrected**

### 3a. Files used

1. **Admission cut-off lines table (the "2026 zhongkao lines CSV"):**
   `/Users/treymenefee/Documents/Codex/2026-11-27/hey-so/work/guangzhou_handoff/record/dossier/数据/b3.json`
   - 169 rows, fields `no, name, nature, cut`; nature split: **公办 104, 民办 47, 中外合作 18**.
   - This is the only file that carries the 18 international (中外合作) codes with their 2026 cut-offs.
2. **School inventory (plans/beds):**
   `/Users/treymenefee/Documents/Codex/2026-11-27/hey-so/work/guangzhou_handoff/record/dossier/数据/all_uniq.json` — 216 records (`name, d, plan, beds, page`), the basis of the repo CSV.
3. **Repo aggregate CSV (216 campuses):**
   `research/guangzhou-revision-2.4/phase3/schools_2026.csv` at commit `1d7e5f9`, columns `name,district,ownership,plan,beds,cutoff,cutoff_imputed`.
   - Read via `git -C ~/code/atlas-of-education show 1d7e5f9:research/guangzhou-revision-2.4/phase3/schools_2026.csv` and saved to `/tmp/rev25_search/schools_2026.csv`.
   - Identical local copies: `~/code/atlas-of-education/research/guangzhou-revision-2.4/phase3/schools_2026.csv`, `~/code/gz-spec/research/guangzhou-revision-2.4/phase3/schools_2026.csv`, `~/Documents/Codex/2026-11-28/audit-the-latest-guangzhou-model-and/work/Guangzhou-model/schools_2026.csv`, `~/Documents/Codex/2026-11-29/pick-up-astra-s-atlas-bridge/Guangzhou-model-revision/schools_2026.csv`, `.../Guangzhou-model-v15/schools_2026.csv`, `.../admissions-sensitivity-pilot/schools_2026.csv`, `.../so-check-the-atlas-bridge-look/checks/model-original/schools_2026.csv` (the phase3 README says "all seven local copies identical").
4. **A separate "curriculum map" file was NOT found.** Spotlight filename + full-text searches over `~/Downloads`, `~/Documents`, `~/.atlas-bridge/attachments`, `~/code` for `curriculum*`, `分数线`, `zhongkao`, `中考`, `中外合作`, `国际`, `黄广`, `694` returned no map document. The map's content corresponds to the 18 中外合作 rows of `b3.json`; verification below was done against `b3.json` and the CSV.

### 3b. Error 1 — "six of 18 international codes ended at 412" → **corrected: exactly two**

- In `b3.json`, the 18 international rows are #48–#65. Rows with `cut == 412`: **exactly two**:
  - #58 广州市西关外国语学校（中外合作办学项目） — **412**
  - #59 广州市华美英语实验学校（中外合作办学项目） — **412**
- Corrected statement: **two of the 18 international codes ended at the 412 control line** (not six).
- Cross-check in the repo aggregate CSV: it also has exactly **two** rows at 412, but they are a different pair — 广州市华美英语实验学校（普通高中, 民办, plan 690, cutoff 412) and 广州市博萃德学校（民办, plan 650, cutoff 412). So the handoff's parenthetical "(the CSV has two at exactly 412)" is true of `schools_2026.csv` only as a count; the identity of the two international rows can only be checked against `b3.json`.

### 3c. Error 2 — "黄广 中外合作 listed as 694" → **corrected: 497**

- In `b3.json`: #65 广州市黄广中学（中外合作办学项目） = **497**.
- The **694** figure belongs to #30 广州市黄广中学 (nature 民办) — its ordinary/self-funded line. Related 黄广 rows: 黄广公费班 749 (#31); 黄广附属学校公费班 723 (#41); 黄广牛剑高级中学 635 (repo CSV, `cutoff_imputed = 1`).
- Corrected statement: the 黄广 中外合作办学项目 line is **497**; **694** is the self-funded/general line of 广州市黄广中学.
- News cross-check for context: 新快报 2026-05-19 (p. A16) says 2025 黄广 took only 自费生, 末位 673 分; 2026 first offers 公费班 (30 places of 300 total) — consistent with a large gap between the self-funded line and the 中外合作 line, but the exact 2026 values come from `b3.json`/the official 报考指南 appendix.

---

## Final status table

| # | Item | Exact number | Status |
|---|---|---|---|
| 1a | Non-inclusive kindergarten child share (Guangzhou EB 2025) | **8.74%** (=100−91.26; 4.47万 of 51.10万) | verified |
| 1b | Wang et al. 2024, quality +0.11 SD / attendance +0.47 SD | **+0.11 SD** (global quality, p=.001); **+0.47 SD** (attendance, p=.001) | verified (attribution caveat) |
| 1c | Shanghai/Guizhou 2025, n=697, null by Grade 2 | **N=697**, 52 classes/29 preschools; preschool quality null at Grade 2 | verified |
| 2a | Guangzhou income distribution + household median | 2025 per-capita: **80,591** (all), 86,069 (urban), 43,145 (rural); 2021 quintiles 37,849.50 / 55,472.76 / 75,947.16 / 92,787.27 / 127,548.05, mean 74,416.17; household size **2.22**; household median **≈163,000 (derived)** | verified (official series); median secondary only (derived) |
| 2b | Non-local share of 2026 zhongkao candidates | **31,652 / 149,479 = 21.17%** (eligible 随迁 29,451 = 19.70%) | verified |
| 2c | Non-local cap 8–18% (2026) / 8–20% (from 2027) | **8%–18%**; **8%–20%** | verified |
| 2d | Private senior-high fees (2026) | 22,000–26,000 元/学期 reported after cuts; 普通班 band 22k–50k; 国际 49k–164k | secondary only |
| 2e | 2025 private-place completion 60.4% | **60.4%** (2024: 64.95%) | secondary only |
| 2f | Art / HK-Macau-Taiwan candidate counts | Seats: 外语艺术类 **1,222**, 艺术特长生 **1,741** (美术 523), 港澳子弟班 **720**; candidate counts | seats verified; candidate counts **not found** |
| 2g | Exam test-retest reliability | none located; closest: gaokao math Rasch person reliability **0.67–0.73** (2014 math) | **not found** (test-retest); other estimate verified |
| 2h | Teacher-effect SD source for "0.17–0.50 SD" | no source named; no single study gives that SD; adjacent US/China estimates differ | **not found** |
| 2i | Fade-out literature for DECAY | one-year persistence **≈1/5**; **≥3/4 fades within one year** | verified |
| 2j | 示范性高中 seat share vs ELITE=10% | 示范性 ≈**55,274 seats = 54.3%** of plan (省一级/优质 included: ≈63,716 = 62.6%); 省市属 **14,260 = 14.0%** of plan (9.5% of candidates) | verified numbers; ELITE=10% mismatch flagged |
| 3a | Lines CSV / curriculum map files | `b3.json` (169 rows; 104/47/18), `all_uniq.json` (216), `schools_2026.csv` (216) | files found; map file **not found** |
| 3b | "six of 18 international codes at 412" | **two** (#58 西关外国语 412; #59 华美 412) | verified correction |
| 3c | "黄广 中外合作 = 694" | **497** (694 = 黄广中学 民办 self-funded line) | verified correction |

### Not found (do not cite until located)
1. Guangzhou art-exam (艺术类) and HK/Macau/Taiwan **candidate counts** for 2026 (only seat plans exist).
2. **Test-retest** reliability for zhongkao/gaokao.
3. A named paper reporting a **teacher-effect SD of 0.17–0.50** — and the separate "curriculum map" file itself.

### Rules observed
No CFPS/CEPS microdata was accessed or sent anywhere; Anna's Archive was not used or named; the Bray (2024) Timescapes PDF was not opened, uploaded, or committed; no repo file was modified, committed, or pushed; nothing was attached to the bridge (the Lead publishes).
