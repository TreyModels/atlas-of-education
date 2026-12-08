# CEILING_SEARCH — search-only verification for the Guangzhou ceiling-runs handoff

Scope: the “Also pending (search, not math)” block of
`research/handoff/bridge-2026-12-04-guangzhou-ceiling-runs.md` (branch
`claude/guangzhou-2.4-spec-switches` @ `c99d750`). Search-only: no repo
code edits, no commits, no bridge uploads. No CFPS/CEPS microdata was
consulted or transmitted. The private Bray (2024) Timescapes PDF was not
opened.

**Summary: 10 verified / 1 secondary-only / 2 not found (of 13 sub-claims).**
The two “not found” entries are partial gaps (a Guangzhou-specific *双非*
headcount and the exact coefficient table of one paywalled paper), not
contradictions of the handoff. One caveat: the exact OECD *PISA 2015
Results (Volume I/II)* table number for the 18% could not be opened (OECD
iLibrary is paywalled/Cloudflare-blocked); the 18% itself is verified in
OECD’s own PISA 2015 summary brochure, whose source note points to the
PISA 2015 Database tables.

---

## 1. Hong Kong birth route (for the Guangzhou cohort)

### 1.1 Births in Hong Kong to two mainland parents (“doubly non-permanent-resident” / 双非 births), 2007 / 2008 / 2009, and the 2011 peak

**Claim.** Doubly non-permanent-resident (Type II / 双非) births were
about 18.8k in 2007, 25.3k in 2008, 29.8k in 2009, and peaked at about
35.7k in 2011.

**Source.** Census and Statistics Department (C&SD), HKSAR Government,
*Fertility Trend in Hong Kong, 1981 to 2019*, Feature Article, **Hong Kong
Monthly Digest of Statistics, December 2020**, **Table 2** “Births born in
Hong Kong to Mainland women, 2001 to 2019”, **p. FA4**.
PDF: https://www.censtatd.gov.hk/en/data/stat_report/product/FA100090/att/B72012FA2020XXXXB0100.pdf
(table also in the C&SD web table “Number of live births born in Hong Kong
to Mainland women”, https://www.censtatd.gov.hk/en/web_table.html?id=115-01012)

**Exact numbers (Type II babies = mother residing in the mainland, spouse
not a Hong Kong Permanent Resident; the C&SD series closest to 双非):**

| Year | Type II (双非) live births | Total live births in HK |
|---|---|---|
| 2007 | **18,816** | 70,875 |
| 2008 | **25,269** | 78,822 |
| 2009 | **29,766** | 82,095 |
| 2010 | 32,653 | 88,584 |
| 2011 | **35,736** (peak) | 95,451 |
| 2012 | 26,715 | 91,558 |
| 2013 | 790 | 57,084 |
| 2014 | 823 | 62,305 |
| 2019 | 393 | 52,856 |

- 2007 = 18,816; 2008 = 25,269; 2009 = 29,766 — all match “roughly 19k /
  25k / 30k”.
- 2011 = **35,736** — confirms the handoff’s “~35.7k” exactly.
- Caveat on definition: C&SD calls these “Type II Babies” (Mainland mother,
  spouse not a HK Permanent Resident). Table 2, note (1) says the category
  includes HK non-permanent residents (e.g. persons from the mainland
  resident in HK < 7 years) and non-HK residents, so it is a very close
  proxy for, but marginally broader than, strict “both parents
  non-resident” 双非. Mainland–HK cross-checks below give the same 35,736.

**Independent official cross-check (same figure).** HKSAR Government news
release, “Mainland child policy will not affect HK”, **18 November 2015**:
“The number of babies born in Hong Kong to Mainland women whose husbands
are not Hong Kong permanent residents … from 35,736 in 2011 to 823 in
2014.”
https://www.news.gov.hk/en/categories/health/html/2015/11/20151118_173106.shtml

**Status: `verified`.**

---

### 1.2 The 2013 zero-quota policy that closed the route (official announcement, date, what it did)

**Claim.** A “zero quota” policy closed the 双非 birth route in 2013.

**Sources (all official HKSAR Government).**

1. **HKSAR Government spokesman, “Government reaffirms its strict
   enforcement of the ‘zero quota’ policy”, 28 December 2012** — states
   that “according to the ‘zero quota’ policy promulgated earlier, all
   public hospitals will not accept any bookings by non-local pregnant
   women for delivery in Hong Kong **from January 1, 2013 onwards**.
   Private hospitals have also unanimously agreed to stop accepting
   bookings from Mainland pregnant women whose husbands are not Hong Kong
   permanent residents for delivery in Hong Kong in 2013.”
   URL: https://www.info.gov.hk/gia/general/201212/28/P201212280415_print.htm
   (Chinese version: https://www.news.gov.hk/tc/categories/health/html/2012/12/20121228_170122.shtml)
2. **Department of Health press release, 6 August 2012** — announces the
   2013 private-hospital arrangement for wives of HK residents and records
   that “the Government had earlier announced that the 2013 quota for
   non-local pregnant women who, like their husbands, are **not** Hong Kong
   residents coming to Hong Kong to give birth is **zero**” (Chinese
   original: 「政府已早前宣布二零一三年夫妇均非香港居民的非本地孕妇赴港产子的
   『配额为零』」); the Hospital Authority also stopped accepting non-local
   2013 bookings.
   URL: https://www.dh.gov.hk/chs/press/2012/120806-2.html
3. **2013 Policy Address (16 January 2013), paragraph 14, p. 12** — “I have
   decided to **maintain the ‘zero delivery quota’ policy** for expectant
   Mainland mothers whose husbands are not Hong Kong residents.”
   URL: https://www.policyaddress.gov.hk/2013/eng/p12.html

**What it did / effect.** From 1 January 2013, public hospitals took no
non-local maternity bookings and private hospitals took no 双非 bookings
(only the capped “single-non” special arrangement continued). Type II
births fell from 26,715 (2012) to **790 (2013)**, 823 (2014) and 393
(2019) — C&SD *Fertility Trend*, Table 2, p. FA4 (URL in 1.1).

Note: the 6 Aug 2012 release refers to an earlier announcement of the zero
quota; the exact date of that earlier announcement was not located, but
the policy’s effective date (1 Jan 2013) and content are documented by
sources 1–3.

**Status: `verified`.**

---

### 1.3 How many such children live / study in Guangzhou or Guangdong

**Claim (as asked).** There is evidence on how many HK-born 双非 children
live or study in Guangzhou / Guangdong.

**Sources and exact numbers.**

1. **Ministry of Education (PRC), reply to NPC proposal No. 7193,
   14 December 2018** — “据统计，目前在广东省中小学就读的港籍学生达
   **5.4万余人**” (statistics: **54,000+ Hong Kong-status students** are
   enrolled in primary and secondary schools in Guangdong); “广东是港籍学生
   在内地的主要聚居地” (Guangdong is the main mainland place of residence
   of HK-status students); it also describes Guangzhou’s arrangement
   (免试就近入学 into private schools or qualified public schools).
   URL: http://www.moe.gov.cn/jyb_xxgk/xxgk_jyta/jyta_gjs/201812/t20181214_363628.html
2. **Guangzhou Municipal Government / Guangzhou Education Bureau press
   conference, 28 April 2021; article published 30 April 2021** (reproduced on the Zengcheng District
   Government portal) — “在穗就读的港澳台中小学生**超过1.8万人**” (**more
   than 18,000** Hong Kong/Macao/Taiwan primary and secondary students
   studying in Guangzhou); 9 schools in 6 districts run 25 港澳子弟班; one
   HK/Macao children’s school; 14 schools for children of foreign
   personnel. Also sets out the admission route (public school places by
   proximity, points-based scheme, or private schools).
   URL: http://www.zc.gov.cn/zx/ztjj/gaqnlsfzxdjh/content/post_7283579.html
3. **Secondary estimate for the cumulative 双非 population in the
   mainland.** *New Beijing News* (新京报) report reprinted 19 April 2016 —
   “目前在内地的双非儿童累计人数**超过20万人**” (cumulative 双非 children
   in the mainland **>200,000**); it also quotes a 2013 LegCo statistic
   that over 11 years 291,522 Mainland women gave birth in HK, of which
   **202,314** were 双非; and gives 24,990 cross-border students in
   Shenzhen in 2015.
   URL: https://www.itaiwannews.cn/2016-04-19/24fd2ec1-e71b-bc76-7e48-26c9c31c88b3.html

**Interpretation.** The official Chinese figures are for **“港籍学生”
(HK-status students)**, which include 双非 plus 单非 and other HK-resident
children; they are not a 双非-only headcount. No official statistic
specific to 双非 children residing in Guangzhou or Guangdong was found;
the credible secondary estimate is the >200,000 cumulative mainland total
(mostly in the Pearl River Delta).

**Status.** Guangdong 5.4万+ HK-status students: **`verified`** (MOE,
official). Guangzhou >1.8万 HK/Macao/Taiwan students: **`verified`**
(Guangzhou municipal government). 双非-only Guangzhou/Guangdong headcount:
**`not found`**. Cumulative mainland 双非 >200,000: **`secondary only`**.

---

### 1.4 How they enter mainland universities: the joint entrance exam for Hong Kong/Macao/Taiwan students (港澳台侨联招考试)

**Claim (as asked).** There is a dedicated joint exam run by a defined
body, with cut-offs that can be compared with the gaokao.

**Who runs it.**

- **普通高校联合招收华侨港澳台学生办公室 (“联招办”, Joint Admissions
  Office for Overseas Chinese, Hong Kong, Macao and Taiwan Students)**
  under the Ministry of Education. Legal basis cited by the annual
  prospectus: 《教育部等四部门关于做好普通高校联合招收华侨港澳台学生工作的
  通知》(教学〔2018〕4号). 联招办 reviews eligibility, publishes the pass
  lists and **sets the minimum admission control lines**; provincial exam
  authorities administer the test in 7 examination regions (Beijing,
  Shanghai, Zhejiang, Fujian, Guangdong, Hong Kong, Macao).
- Source: *2026年中华人民共和国普通高等学校联合招收华侨港澳台学生简章*,
  published 20 January 2026, source 广东省教育考试院, on the official
  information portal 内地（祖国大陆）高校面向港澳台招生信息网
  (https://www.gatzs.com.cn, operated by 教育部学生服务与素质发展中心).
  URL: https://www.gatzs.com.cn/gatzs/pz/hongkong/202601/20260120/2293447012.html
  Registration system: 全国联招管理系统, http://www.eeagd.edu.cn/lzks/
  Hong Kong examination region: 香港考试及评核局 (HKEAA); Guangdong
  registration points: 暨南大学 (Guangzhou) and 深圳市招生考试办公室.
- Eligibility for the 双非 cohort: “港澳地区考生，具有①《港澳居民来往内地
  通行证》或《港澳居民居住证》和②香港或澳门居民身份证” — i.e. the
  HK-born children qualify as Hong Kong candidates with a Home Return
  Permit/Residence Permit plus HK ID.
- Subjects/total: 理工类 = Chinese, Mathematics, English, Physics,
  Chemistry; 文史类 = Chinese, Mathematics, English, History, Geography;
  **150 marks per subject, 750 total per category**.

**Cut-offs (official notices by 联招办, published by 广东省教育考试院).**

| Year | 本科 普通类 文史 / 理工 | 本科 高分线 文史 / 理工 | 艺术 / 体育 | 预科 文史 / 理工 (暨大、广中医) |
|---|---|---|---|---|
| 2024 | **365 / 390** | **465 / 510** | 265 / 290 | 345 / 370 (445 / 490) |
| 2023 | **360 / 380** | **460 / 480** | 260 / 280 | 340 / 360 (440 / 460) |

- 2024 notice: https://eea.gd.gov.cn/gkmlpt/content/4/4441/post_4441430.html
  (广东省教育考试院, 18 June 2024; signed 中华人民共和国普通高等学校联合招收
  华侨港澳台学生办公室).
- 2023 notice: https://eea.gd.gov.cn/tzgg/content/post_4205263.html
  (联招〔2023〕19号, 21 June 2023).

**Comparison with the gaokao (Guangdong 2024, same 750-point total).**

| Channel (Guangdong, 2024) | 本科线 | 特殊类型/高分线 |
|---|---|---|
| Gaokao 普通类 (历史 / 物理) | **428 / 442** | 539 / 532 |
| 全国联招 (文史 / 理工) | **365 / 390** | 465 / 510 |

- Gaokao lines: *广东省2024年普通高校招生录取最低分数线公布* (广东省教育
  考试院, 25 June 2024; municipal-government reproduction).
  URL: https://www.zhanjiang.gov.cn/zhjedu/gkmlpt/content/1/1923/post_1923419.html
- So the 联招 本科线 is 63 (文史 vs 历史) / 52 (理工 vs 物理) points below the
  Guangdong gaokao 本科线, and the 联招 高分线 is 74 / 22 points below the
  Guangdong 特殊类型招生控制线. Caveat: these are different candidate
  pools with separate quotas and different subject papers, so the
  comparison is indicative, not an equivalence.

**Status: `verified`.**

---

## 2. Three “not yet checked” figures

### 2.1 Liu, Peng & Luo (2020), *Educational Psychology Review* — r = 0.243, 78 samples, 215,649 students

**Claim.** Overall SES–achievement correlation r = 0.243, from 78
independent samples and 215,649 students.

**Source.** Juan Liu, Peng Peng, Liang Luo, “The Relation Between Family
Socioeconomic Status and Academic Achievement in China: A Meta-analysis”,
**Educational Psychology Review 32(1): 49–76** (March 2020; online 1 Aug
2019), DOI 10.1007/s10648-019-09494-0.
Article page: https://link.springer.com/article/10.1007/s10648-019-09494-0

**Exact text (abstract, p. 49).** “…we conducted a meta-analysis on the
relation between SES and academic achievement based on **215,649
students** from **78 independent samples** in the basic education stage
from mainland China. The results indicated a moderate relation between SES
and academic achievement (**r = 0.243**) in general.”

**Locator.** Abstract, p. 49 (first page of the article, pp. 49–76). The
pooled-effect table in the Results section is behind the paywall and could
not be opened, so a Results-table number is not given here; all three
numbers asked about are stated verbatim in the abstract.

**Status: `verified`.**

---

### 2.2 PISA 2015 B-S-J-G (China): % of science variance explained by ESCS (~18%?)

**Claim.** PISA 2015 B-S-J-G (Beijing–Shanghai–Jiangsu–Guangdong): about
18% of the variance in science performance is explained by ESCS.

**Source (opened).** OECD, ***PISA 2015 Results in Focus*** (© OECD 2018;
the PISA 2015 results summary brochure), **p. 8, table “Snapshot of equity
in education”**, row “B-S-J-G (China)”.
PDF: https://web.archive.org/web/20240613191912id_/https://www.oecd.org/pisa/pisa-2015-results-in-focus.pdf
(the live OECD URL is https://www.oecd.org/pisa/pisa-2015-results-in-focus.pdf;
OECD web pages are behind Cloudflare, hence the archived copy used for the read).

**Exact values (p. 8, row “B-S-J-G (China)”).**

| Indicator (column in the table) | B-S-J-G (China) |
|---|---|
| Mean science score, PISA 2015 | 518 |
| PISA Coverage index 3 | 0.64 |
| **Percentage of variation in science performance explained by students’ socio-economic status** | **18 (%)** |
| Score-point difference in science associated with a one-unit increase on the ESCS index | 40 |
| Percentage of “resilient” students | 45.3 |
| Difference in science performance between immigrant and non-immigrant students, after accounting for ESCS and language spoken at home | 135 |
| Change 2006→2015 | m (not available; B-S-J-G only took PISA in 2015) |

**What the number measures (exactly).** It is the **share of the total
variation in 15-year-olds’ science performance that is explained by
students’ own socio-economic status**, where SES is the PISA **ESCS index
of economic, social and cultural status** (an R²-type quantity for
student-level ESCS). It is *not* the achievement gap, *not* the share of
variance explained by schools, and *not* the combined student+school ESCS
decomposition — the column is explicitly about **students’**
socio-economic status. The companion column shows the gradient: a
one-unit increase in ESCS is associated with **40 score points** in
science for B-S-J-G.

**Locator caveat (important).** The OECD source note for this table reads:
“Source: OECD, PISA 2015 Database, Tables I.2.3, I.6.1, I.6.3a, I.6.7,
I.6.17, I.7.1 and I.7.15a.” That places the underlying series in *PISA 2015
Results (Volume I)* Chapter 6 (“Socio-economic status, student performance
and students’ attitudes towards science”, DOI 10.1787/9789264266490-10-en).
The exact Volume I table number could **not** be pinned down, because OECD
iLibrary / oecd.org are paywalled/Cloudflare-blocked in this environment
(no archived copy of the chapter PDF could be retrieved). Do **not** cite
a specific Volume I table number on the strength of this search; cite the
OECD *PISA 2015 Results in Focus* p. 8 table if a verifiable URL is needed,
or cite Volume I Chapter 6 without a table number.

**Status: `verified` for the 18% (OECD publication, exact value and
definition); Volume I/II table locator unconfirmed.**

---

### 2.3 Yang, Tan & Yang (2025), *Asia Pacific Education Review* — CNAEQ 2015, 48,964 eighth-graders, 2,459 schools, SES predicts teacher support at both levels

**Claim.** Using CNAEQ 2015 with 48,964 eighth-graders in 2,459 schools,
student and school SES predict teacher support at both levels.

**Source.** Jianqiang Yang, Yuting Tan, Tao Yang, “Teacher Support and
Socioeconomic Status (SES) at the Student and School Levels: Implications
for Educational Equity in China”, **The Asia-Pacific Education Researcher
34(6): 2071–2084** (December 2025; online 2 July 2025), DOI
10.1007/s40299-025-01015-8.
Article page: https://link.springer.com/article/10.1007/s40299-025-01015-8

**Exact text (abstract).** “Data were obtained from the China National
Assessment of Education Quality (CNAEQ) in 2015, which included **48,964
eighth-grade students** nested within **2,459 schools**. … Multilevel
moderation analysis showed that **both student and school SES were
positively related to the two types of teacher support**. Furthermore,
school SES moderated the impact of student SES on teacher emotional
support.”

**Locator.** Abstract (the article is not open access — Springer metadata
reports `Open Access: N` — and no accessible full text was found). The
abstract confirms the sample sizes and the at-both-levels direction, but
the exact coefficients / model tables are not available without a
subscription; no page/table number for the coefficients can be given.

**Status: `verified` for 48,964 / 2,459 / “both levels positive”
(abstract); exact coefficient figures `not found` (paywalled).**

---

## Final status table

| # | Item / claim | Exact number found | Status | Source locator |
|---|---|---|---|---|
| 1 | HK Type II (双非) births 2007 / 2008 / 2009 | 18,816 / 25,269 / 29,766 | `verified` | C&SD, *Fertility Trend in Hong Kong, 1981 to 2019*, HKMDS Dec 2020, Table 2, p. FA4 — https://www.censtatd.gov.hk/en/data/stat_report/product/FA100090/att/B72012FA2020XXXXB0100.pdf |
| 2 | HK Type II births 2011 peak (~35.7k) | **35,736** | `verified` | Same C&SD Table 2, p. FA4; cross-checked in news.gov.hk 18 Nov 2015 — https://www.news.gov.hk/en/categories/health/html/2015/11/20151118_173106.shtml |
| 3 | 2013 zero-quota policy (announcement, date, effect) | Effective 1 Jan 2013; Type II births 26,715 (2012) → 790 (2013) | `verified` | HKSAR Govt 28 Dec 2012 — https://www.info.gov.hk/gia/general/201212/28/P201212280415_print.htm; DH 6 Aug 2012 — https://www.dh.gov.hk/chs/press/2012/120806-2.html; 2013 Policy Address p. 12 — https://www.policyaddress.gov.hk/2013/eng/p12.html |
| 4 | HK-status students in Guangdong schools | **54,000+ (5.4万余人)** | `verified` | Ministry of Education reply, 14 Dec 2018 — http://www.moe.gov.cn/jyb_xxgk/xxgk_jyta/jyta_gjs/201812/t20181214_363628.html |
| 5 | HK/Macao/Taiwan students in Guangzhou schools | **>18,000 (超过1.8万人)** | `verified` | Guangzhou municipal press conference, 28 Apr 2021 — http://www.zc.gov.cn/zx/ztjj/gaqnlsfzxdjh/content/post_7283579.html |
| 6 | 双非-only headcount living/studying in Guangzhou or Guangdong | — | `not found` | No official 双非-specific statistic located |
| 7 | Cumulative 双非 children in the mainland | **>200,000** (secondary estimate) | `secondary only` | 新京报 report, reprinted 19 Apr 2016 — https://www.itaiwannews.cn/2016-04-19/24fd2ec1-e71b-bc76-7e48-26c9c31c88b3.html |
| 8 | Who runs the joint exam (港澳台侨联招) | 联招办 (MOE), 教学〔2018〕4号; 7 exam regions; 750 total | `verified` | 2026 简章, 20 Jan 2026 — https://www.gatzs.com.cn/gatzs/pz/hongkong/202601/20260120/2293447012.html |
| 9 | Joint-exam cut-offs vs Guangdong gaokao | 2024 联招 本科 365/390, 高分 465/510 vs gaokao 本科 428/442, 特殊类型 539/532 | `verified` | 联招 2024 — https://eea.gd.gov.cn/gkmlpt/content/4/4441/post_4441430.html; 联招 2023 — https://eea.gd.gov.cn/tzgg/content/post_4205263.html; gaokao 2024 — https://www.zhanjiang.gov.cn/zhjedu/gkmlpt/content/1/1923/post_1923419.html |
| 10 | Liu, Peng & Luo 2020: r = 0.243; 78 samples; 215,649 students | 0.243 / 78 / 215,649 | `verified` | *Educational Psychology Review* 32(1): 49–76, DOI 10.1007/s10648-019-09494-0, abstract p. 49 — https://link.springer.com/article/10.1007/s10648-019-09494-0 |
| 11 | PISA 2015 B-S-J-G: % science variance explained by ESCS | **18%** (student-level ESCS; gradient 40 points/ESCS unit) | `verified` (OECD summary; Volume I table no. unconfirmed) | OECD, *PISA 2015 Results in Focus*, p. 8, “Snapshot of equity in education” — https://web.archive.org/web/20240613191912id_/https://www.oecd.org/pisa/pisa-2015-results-in-focus.pdf |
| 12 | Yang, Tan & Yang 2025: 48,964 students; 2,459 schools; both levels | 48,964 / 2,459 / both positive | `verified` (abstract) | *Asia-Pacific Education Researcher* 34(6): 2071–2084, DOI 10.1007/s40299-025-01015-8, abstract — https://link.springer.com/article/10.1007/s40299-025-01015-8 |
| 13 | Yang et al. exact coefficients / model table | — | `not found` | Paywalled (no OA); abstract only |

**Counts: 10 `verified`, 1 `secondary only`, 2 `not found`** (rows 1–5,
8–12 verified; row 7 secondary only; rows 6 and 13 not found).

---

## Limits of this search / what the Lead should know

1. **OECD primary table for the PISA figure.** The 18% is confirmed in an
   OECD publication, but the requested *PISA 2015 Results (Volume I or II)*
   page/table locator could not be opened in this environment (OECD
   iLibrary and oecd.org return Cloudflare challenges; no archived copy of
   the Chapter 6 PDF was retrievable). If a Volume I table number is
   required for the paper, it needs to be pulled from a subscribed copy;
   otherwise cite *PISA 2015 Results in Focus*, p. 8, and Volume I Chapter
   6 without a table number.
2. **Joint-exam vs gaokao comparison** is between different candidate
   pools, different papers and separate quotas; the numbers above are
   indicative cut-off differences, not an equivalence.
3. **“双非” definition.** C&SD’s Type II series is “Mainland mother, spouse
   not a HK Permanent Resident”, a close but slightly broader proxy for
   strict “both parents non-HK-resident” 双非.
4. No CFPS/CEPS microdata was used or sent to any AI; the private Bray
   (2024) Timescapes PDF was not opened; nothing was committed, pushed or
   attached to the bridge (the Lead publishes).
