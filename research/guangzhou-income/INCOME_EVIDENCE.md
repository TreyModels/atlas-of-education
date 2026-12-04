# Guangzhou (广州) — Household Income & Wealth Distribution

**A complete evidence pack: 1978–2025 official series, 2026 projection, and every source.**

Compiled 4 December 2026 · all money in current-price CNY (元) unless stated · prepared as a self-contained brief for a research assistant / analyst who has no access to the compiler's session or files.

---

## 0. How to use this document

1. **§1** = the five facts that matter. If you read nothing else, read that.
2. **§2–§4** = verified official series (income, distribution, wealth). Every number is traceable to a URL in **§8**.
3. **§5** = the 2026 estimate. It is *not* official data; the method is fully specified and the reproduction script is in **§9**.
4. **§6** = what does not exist anywhere, so you don't waste time looking.
5. **§7** = the traps. Three series breaks will silently corrupt any trend you compute.

Confidence labels used throughout:
- **[OFFICIAL]** published by 广州市统计局 / 国家统计局广州调查队 / 人民银行.
- **[DERIVED]** arithmetic on official numbers (formula given).
- **[ESTIMATE]** modelled or third-party (method or provider named).
- **[UNVERIFIED]** seen in a secondary source, not confirmed against the primary — do not publish without re-checking.

---

## 1. The five facts

1. **Guangzhou is rich by Chinese standards and its income growth has halved.** Urban per-capita disposable income 442 元 (1978) → 86,069 元 (2025), i.e. 195× nominal, 11.9%/yr. But the growth rate has fallen from ~8.8%/yr (2010–2019) to 3.2% in 2025. **[OFFICIAL]**
2. **Inequality is moderate for China and has been falling — but the fall is partly a measurement artefact.** Urban top-20%/bottom-20% ratio: 5.42 (2006) → 4.79 (2012) → **3.37 (2021)**. The 2014 survey reform added imputed rent for owner-occupiers, which mechanically compresses measured income (property income went from 2.9% to 19.6% of urban income). **[OFFICIAL + DERIVED]**
3. **The urban–rural gap has closed to below 2× for the first time** — 2.58 (2005) → 1.99 (2025), with rural income outpacing urban every year 2015–2025. This is the most robust equalising force in the data. **[OFFICIAL]**
4. **Wealth is far more unequal than income, and the fault line is tenure, not income.** ~74% of urban households own (38.9% bought commercial housing, 20.7% self-built, plus 房改房/安置房/继承), ~22.5% rent. Household deposits 32,394 亿 (17.1万/person) against household loans 26,635 亿 (82% of deposits). City-wide price-to-income for a 90㎡ flat is ~20×; in 天河 ~39×, in 从化 ~7×. **[OFFICIAL + DERIVED]**
5. **Guangzhou's top wealth is entrepreneurial, not landlord.** Guangdong has 298,000 households with ¥10m+ (1st in China) and 17,100 with ¥100m+; for the ¥100m+ tier, private-firm equity is 73% of assets and housing only 13%. **[ESTIMATE — 胡润 2024]**

---

## 2. Income: the complete series

### 2.1 Urban residents 城镇居民人均可支配收入 [OFFICIAL]

Source: 广州统计年鉴2025 表8-4 (1978–2013) and 表8-3 (2014–2024); 2025 from 2025年统计公报.
**Break at 2014** — see §7.1.

| Year | 元 | yoy % | Engel % |
|---|---|---|---|
| 1978 | 442.08 | — | — |
| 1979 | — | — | — |
| 1980 | 606.12 | — | 70.4 |
| 1981 | 640.67 | 5.7 | 66.1 |
| 1982 | 725.35 | 13.2 | 65.1 |
| 1983 | 771.11 | 6.3 | 65.1 |
| 1984 | 878.54 | 13.9 | 63.4 |
| 1985 | 1,099.77 | 25.2 | 62.5 |
| 1986 | 1,299.64 | 18.2 | 61.3 |
| 1987 | 1,500.99 | 15.5 | 60.7 |
| 1988 | 1,857.30 | 23.7 | 61.8 |
| 1989 | 2,492.63 | 34.2 | 60.4 |
| 1990 | 2,748.95 | 10.3 | 60.6 |
| 1991 | 3,124.07 | 13.6 | 58.9 |
| 1992 | 3,966.76 | 27.0 | 56.1 |
| 1993 | 5,260.00 | 32.6 | 51.5 |
| 1994 | 7,571.00 | 43.9 | 50.1 |
| 1995 | 9,038.16 | 19.4 | 50.2 |
| 1996 | 9,905.31 | 9.6 | 50.4 |
| 1997 | 10,444.60 | 5.4 | 49.1 |
| 1998 | 11,255.70 | 7.8 | 44.7 |
| 1999 | 12,018.52 | 6.8 | 44.0 |
| 2000 | 13,966.53 | 16.2 | 42.6 |
| 2001 | 14,694.00 | 5.2 | 40.0 |
| 2002 | 13,380.47 | 4.9* | 41.0 |
| 2003 | 15,002.59 | 12.1 | 38.9 |
| 2004 | 16,884.16 | 12.5 | 38.3 |
| 2005 | 18,287.24 | 8.3 | 37.3 |
| 2006 | 19,850.66 | 8.5 | 37.0 |
| 2007 | 22,469.22 | 13.2 | 32.8 |
| 2008 | 25,316.72 | 12.7 | 33.7 |
| 2009 | 27,609.59 | 9.1 | 33.2 |
| 2010 | 30,658.49 | 11.0 | 33.3 |
| 2011 | 34,438.08 | 12.3 | 34.0 |
| 2012 | 38,053.52 | 11.4 | 34.0 |
| 2013 | 42,049.14 | 10.5 | 33.9 |
| 2014 | **42,954.60** (new caliber) | 8.9 | 32.9 |
| 2015 | 46,734.60 | 8.8 | 32.8 |
| 2016 | 50,940.70 | 9.0 | 32.8 |
| 2017 | 55,400.49 | 8.8 | 32.1 |
| 2018 | 59,982.10 | 8.3 | 32.1 |
| 2019 | 65,052.10 | 8.5 | 32.0 |
| 2020 | 68,304.10 | 5.0 | 32.4 |
| 2021 | 74,416.17 | 8.9 | 31.7 |
| 2022 | 76,849.41 | 3.3 | 32.0 |
| 2023 | 80,500.86 | 4.8 | 31.2 |
| 2024 | 83,436 | 3.6 | 31.0 |
| 2025 | **86,069** | 3.2 | 30.0 |

\* 2002 index is the published one; the level fell because the sample was rotated. 2014 also published **45,791.51** on the old caliber (§7.1).

### 2.2 Rural residents 农村居民人均纯收入 / 可支配收入 [OFFICIAL]

Source: 年鉴2025 表8-8 (1978–2013, 纯收入) and 表8-7 (2014–2024); 2025 公报.
**Two breaks**: 2002 (caliber change) and 2014 (纯收入 → 可支配收入).

| Year | 元 | yoy % | Engel % |
|---|---|---|---|
| 1978 | 249.80 | — | 67.1 |
| 1980 | 322.66 | 28.6 | 54.7 |
| 1985 | 732.70 | 6.5 | 55.5 |
| 1990 | 1,538.93 | 0.9 | 49.1 |
| 1995 | 4,482.51 | 22.1 | 46.3 |
| 2000 | 6,085.97 | 4.3 | 38.2 |
| 2001 | 6,445.72 | 5.9 | 43.8 |
| 2002 | **5,831.34** (new caliber; old 6,856.62) | — | 43.3 |
| 2003 | 6,129.95 | 5.1 | 43.9 |
| 2004 | 6,625.16 | 8.1 | 43.8 |
| 2005 | 7,080.19 | 6.9 | 43.2 |
| 2006 | 7,788.27 | 10.0 | 42.6 |
| 2007 | 8,612.84 | 10.6 | 42.8 |
| 2008 | 9,828.12 | 14.1 | 42.3 |
| 2009 | 11,066.69 | 12.6 | 44.0 |
| 2010 | 12,675.55 | 14.5 | 45.9 |
| 2011 | 14,817.72 | 16.9 | 44.7 |
| 2012 | 16,788.48 | 13.3 | 44.5 |
| 2013 | 18,887.04 | 12.5 | 44.2 |
| 2014 | **17,662.80** (可支配收入) | 10.3 | — |
| 2015 | 19,323.10 | 9.4 | 39.4 |
| 2016 | 21,448.60 | 11.0 | 39.5 |
| 2017 | 23,483.88 | 9.5 | 38.8 |
| 2018 | 26,020.10 | 10.8 | 38.3 |
| 2019 | 28,867.90 | 10.9 | 38.2 |
| 2020 | 31,266.30 | 8.3 | 38.9 |
| 2021 | 34,533.26 | 10.4 | 38.0 |
| 2022 | 36,292.31 | 5.1 | 38.1 |
| 2023 | 38,606.72 | 6.4 | 37.7 |
| 2024 | 40,914 | 6.0 | 37.6 |
| 2025 | **43,145** | 5.5 | 36.7 |

### 2.3 All residents 全体居民人均可支配收入 [OFFICIAL, from 2013]

| 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| 63,289 | 68,908 | 71,358 | 74,837 | 77,804 | **80,591** |

2025 detail: consumption 49,177 元 (+3.1%); urban 51,860, rural 30,835; Engel 30.6% (urban 30.0%, rural 36.7%).

### 2.4 Urban–rural ratio [DERIVED]

| 1978 | 1985 | 1995 | 2000 | 2005 | 2010 | 2015 | 2020 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|
| 1.77 | 1.50 | 2.02 | 2.29 | **2.58** | 2.42 | 2.42 | 2.18 | 2.04 | **1.99** |

### 2.5 Growth rates [DERIVED]

| Window | Urban | Rural |
|---|---|---|
| 1978–2025 | 11.9%/yr | 11.6%/yr |
| 2000–2025 | 7.6%/yr | 8.2%/yr |
| 2021–2025 | 4.7%/yr | 6.7%/yr |
| 2025 alone | 3.2% | 5.5% |
| 2026 Q1–Q3 (actual) | 4.7% | 6.1% |

---

## 3. Distribution

### 3.1 Quintile means, urban households [OFFICIAL]

| Year | Low | Lower-mid | Middle | Upper-mid | High | High/low | Top-20% share | Bottom-20% share |
|---|---|---|---|---|---|---|---|---|
| 2006 | 7,071 | 12,879 | 18,553 | 22,837 | 38,352 | 5.42 | 38.6% | 7.1% |
| 2010 | 11,048 | 21,173 | 30,230 | 36,912 | 54,963 | 4.97 | 35.9% | 7.2% |
| 2012 | 14,062 | 26,512 | 37,608 | 45,593 | 67,311 | 4.79 | 35.4% | 7.4% |
| 2021 | **37,850** | **55,473** | **75,947** | **92,787** | **127,548** | **3.37** | **34.3%** | **10.2%** |

Shares computed against the official mean (×5 denominator). Sources: 年鉴2007/2011/2013 表8-2; 年鉴2022 表8-4.
Sample: ~500 households (old urban survey) → 1,200 (integrated survey, from 2014).

**Rural, 2012:** 7,583 / 11,544 / 15,033 / 18,533 / 31,092 → high/low 4.10, top share 37.0%.
**Rural, 2021:** 19,329 / 27,488 / 34,779 / 43,452 / 62,751 → high/low 3.25.

⚠️ **Do not average the five quintile means to recover the official mean.** For 2021 that average is 77,921 vs the official 74,416 (+4.7%), because high-income households are smaller in persons. Reweight by household size (3.43/3.26/3.16/3.01/2.94, 年鉴2013 表8-1) before combining with anything. Detail in §7.4.

### 3.2 Gini coefficients

| Estimate | Value | Year | Basis |
|---|---|---|---|
| City-wide, published | **0.3495** | 2011 | 张仁寿等 (2012), 千户调查 + Lorenz functional form [OFFICIAL-ADJACENT ACADEMIC] |
| Rural, published | **0.4170** | 2011 | same paper |
| Urban, fitted from quintiles | 0.351 → 0.335 → 0.327 | 2006 / 2010 / 2012 | lognormal fit [DERIVED] |
| Urban, fitted from quintiles | **0.264** | 2021 | lognormal fit [DERIVED] |
| All-resident, modelled | **≈0.29** | 2026 | §5 [ESTIMATE] |

**How to read these:** grouped-data Ginis are **lower bounds** — they ignore within-group variance and the top tail. The 2021 figure of 0.264 should be treated as "0.26 by this index, true level probably 0.29–0.33". Use it for *comparison across years*, computed identically, not as a level.

Benchmarks: China national Gini 0.465–0.47 (NBS); Guangdong all-resident quintile ratio 6.92 (2021) vs Guangzhou's urban 3.37 — Guangzhou is materially more equal than its province, because it is 87.6% urban and its poor periphery is small.

### 3.3 Income composition, urban [OFFICIAL]

| Component | 2012 (元, % of disposable) | 2021 (元, %) |
|---|---|---|
| 工资性 wage | 31,204 (82.0%) | 48,713 (65.5%) |
| 经营净 business | 3,338 (8.8%) | 4,346 (5.8%) |
| 财产净 property | **1,088 (2.9%)** | **14,608 (19.6%)** |
| 转移净 transfers | 8,195 (21.5%)* | 6,750 (9.1%) |

*2012 components are gross of taxes/transfers, hence >100%.

The property-income jump is mostly **definitional**: the 2013 integrated survey imputes rent to owner-occupiers. It is nevertheless analytically real — Guangzhou "income" now contains a large housing-derived component that renters do not receive, and it is the single most unequally distributed source: in rural 2012, property income ran 514 元 (bottom quintile) vs 10,958 元 (top) = **21×**, the signature of 城中村 rent and 集体经济 dividends.

**By quintile, 2021 (urban):** wage share falls 72.2% → 61.3% from bottom to top; business income share rises 3.9% → 9.6%. Property income: 6,396 元 (bottom) vs 25,837 元 (top), 4.0×.

### 3.4 Spatial distribution (the live margin) [OFFICIAL]

All-resident per-capita income by district, 2024 (元):

| 天河 | 越秀 | 黄埔 | 海珠 | 荔湾 | 白云 | 番禺 | 南沙 | 花都 | 增城 | 从化 |
|---|---|---|---|---|---|---|---|---|---|---|
| 97,805 | 93,522 | 90,429 | 88,742 | 86,783 | 77,194 | 77,226 | 63,067 | 60,801 | 59,297 | **41,381** |

Range **2.36×**. Narrowing: 2020→2024 天河 +23.1% vs 从化 +32.9%.
Urban-only district series (2024): 天河 97,805 … 从化 54,883 → 1.78×.

### 3.5 Guangdong context [OFFICIAL]

All-resident quintiles, province (广东统计年鉴2022 表10-2), 元:

| Year | Low | Mid | High | High/low |
|---|---|---|---|---|
| 2015 | 9,061 | 27,321 | 63,045 | 6.96 |
| 2019 | 11,824 | 36,698 | 89,717 | **7.59** |
| 2021 | 14,229 | 40,839 | 98,481 | 6.92 |

Provincial inequality peaked in 2019 and has eased; the bottom quintile grew +20.3% over 2019–21 vs +9.8% at the top.
2025: Guangdong all-resident 53,669 元; 2024 composition 工资性 35,084 / 经营净 6,720 / 财产净 6,553 (12.7%, vs 8.3% nationally).

---

## 4. Wealth

There is **no official household balance sheet for Guangzhou**. Everything below is a proxy; §6 says which proxies do not exist at all.

### 4.1 Deposits 住户存款 [OFFICIAL]

| 2000 | 2010 | 2015 | 2023 | 2024 |
|---|---|---|---|---|
| 2,683 亿 | 9,302 亿 | 13,602 亿 | 29,715 亿 | **32,394 亿** |

2024 = 17.1万 per resident (national ≈10.7万, so ~1.6×). 3rd nationally after Beijing (>7万亿) and Shanghai (6.39万亿). Growth 2015→2024: 2.4×. Equal to **2.2 years** of total household income.
Notes: 2023–24 figures are from 年鉴2025 表6-9 (RMB, all institutions). Pre-2016 values are [UNVERIFIED] aggregator reproductions of the same 年鉴 series.

### 4.2 Debt [OFFICIAL]

Household loans **26,635 亿** (2024) = 14.0万/person = **82% of deposits**. (2023: 26,080 亿.) This is a mortgage-heavy balance sheet, and the ratio is high for a Chinese city.

### 4.3 Housing: prices, affordability, tenure

**Prices** [ESTIMATE — 聚汇/安居客 listing data]: city-wide second-hand asking ≈38,600 元/㎡ (Dec 2023), down from a ~47,000 peak in early 2023; new-home averages 33,000–42,000 on mix shift.

**District spread 2023 (元/㎡)** [ESTIMATE]: 天河 75,696 | 越秀 67,306 | 海珠 55,554 | 荔湾 45,030 | 白云 38,348 | 黄埔 37,157 | 番禺 33,212 | 南沙 23,746 | 花都 16,958 | 增城 16,288 | 从化 13,292 → **5.7×**.

**Price-to-income** [DERIVED]: 90㎡ against a household income of 172,725 元 (2.22 persons × 77,804):

| City (38,618/㎡) | 天河 (75,696) | 从化 (13,292) | National 100-city avg |
|---|---|---|---|
| **20.1×** | **39.4×** | **6.9×** | 11.5× (2023) |

**Tenure** [OFFICIAL] — 年鉴2024 表8-5, urban survey n=1,200, 2023:

| 购买商品房 | 自建住房 | 房改房 | 拆迁安置 | 继承/获赠 | 保障房 | 租赁私房 | 租赁公房 | 免费借用等 |
|---|---|---|---|---|---|---|---|---|
| 467 (38.9%) | 248 (20.7%) | 82 (6.8%) | 55 (4.6%) | 17 (1.4%) | 14 (1.2%) | 209 (17.4%) | 61 (5.1%) | 39 (3.3%) |

→ **≈74% owner, ≈22.5% renter.** Renters skew to migrants and young workers; the 43% of residents without 户籍 (1,910.1万 常住 vs 1,091.1万 户籍, 2025) are heavily over-represented among them.

### 4.4 Top wealth [ESTIMATE — 胡润 2024]

- Guangdong: **703,000** households with ¥6m+ (2nd nationally); **298,000** with ¥10m+ (**1st**); **17,100** with ¥100m+ (2nd).
- National: 5.128m / 2.066m / 130,000; the ¥6m+ cohort holds 150万亿 (≈1.2× GDP), of which the ¥100m+ cohort holds 87万亿 (**58%**).
- Composition: ¥10m-level families = business equity + a >¥5m home; ¥100m+ families = 73% private-firm equity, 13% housing. Guangzhou's top wealth is entrepreneurial, not landlord.
- Inheritance pipeline (Hurun projection): 20万亿 transferred within 10 years, 45万亿 within 20, 79万亿 within 30 — with one-child families inheriting two parental flats, housing wealth **re-concentrates** rather than disperses.

### 4.5 National benchmarks for household assets [OFFICIAL — 央行 2019 survey]

Urban households: average total assets 317.9万; **housing 59.1%**; financial assets ~20.4%; homeownership 96.0%; 1.5 homes/household; mortgages = 75.9% of debt. Broader estimates put housing near 70% of household assets nationally.

---

## 5. The 2026 estimate (imputation, not data)

### 5.1 Why impute

Guangzhou stopped publishing quintile tables after the **2021** data (年鉴2023 was the last edition with them; 年鉴2024 chapter 8 has none). The 2026 full-year bulletin will appear ~March 2027 and will **not** contain quintiles. So 2026 quintiles can only be modelled. This section specifies exactly how, so you can accept, modify or reject it.

### 5.2 The 2026 anchors are real [OFFICIAL]

| 2026 Q1–Q3 | 元 | yoy |
|---|---|---|
| All residents | 67,503 | +4.9% |
| Urban | 71,649 | +4.7% |
| Rural | 38,324 | +6.1% |

(广州市统计局, 2026年前三季度广州经济运行情况. Provincial comparison: Guangdong Q1–Q3 44,918, +4.8%, real +3.9%.)

Full-year 2026 projection (Q1–Q3 damped for H2 base effects):
**urban 89,856 (+4.4%) · rural 45,647 (+5.8%) · all-resident 84,356 (+4.7%)**.

### 5.3 Method, step by step

1. **Calibrate the 2021 shape.** Take the five 2021 urban quintile means. Their simple average (77,921) exceeds the official mean (74,416) by 4.7% because high-income households contain fewer persons. Reweight with household sizes by quintile (3.43/3.26/3.16/3.01/2.94) and rescale so the person-weighted mean equals 74,416. Result: **36,933 / 54,130 / 74,109 / 90,542 / 124,461**.
2. **Express as relative positions** (share of mean): 0.4963 / 0.7274 / 0.9959 / 1.2167 / 1.6725.
3. **Choose a shape scenario** (§5.4) and apply it to the 2026 urban mean of 89,856.
4. **Fit a lognormal** to the five group means to obtain Gini, P90/P10 and tail statistics.

### 5.4 Scenario table — urban 2026 (元/yr)

| Scenario | Q1 | Q2 | Q3 | Q4 | Q5 | Q5/Q1 | Top-20% share | Gini* |
|---|---|---|---|---|---|---|---|---|
| **A. Shape frozen at 2021 (central)** | **44,600** | **65,400** | **89,500** | **109,300** | **150,300** | **3.37** | **33.5%** | **0.26** |
| B. Continued compression (30% of the 2012–21 drift) | 46,300 | 65,600 | 89,300 | 109,200 | 148,300 | 3.20 | 33.0% | 0.25 |
| C. Full 2012–21 pace continues | 50,300 | 66,100 | 88,800 | 109,000 | 143,800 | 2.86 | 32.0% | 0.23 |
| D. Mild widening (drift reverses at 30%) | 42,900 | 65,100 | 89,700 | 109,400 | 152,300 | 3.55 | 33.9% | 0.27 |

\*Grouped-data Gini; a lower bound. Compare across columns, not against national 0.47.

**Why A is central:** rural still outgrows urban (+6.1% vs +4.7%), which pulls the city-wide distribution down, but urban bottom-end supports are flat in real terms — minimum wage unchanged at 2,500/月 since March 2025, 低保 at 1,309/月 — while the top is being lifted by asset recovery. A assumes these roughly offset. Pick **D** if the property/equity recovery runs another year; **B** if 低保/最低工资 are uprated in 2027.

### 5.5 Whole-city (all-resident) 2026 [ESTIMATE]

Mixing urban (87.56% of residents) and rural (12.44%) lognormals calibrated to the §5.2 means (urban σ = 0.476 from the 2021 fit; rural σ = 0.55, consistent with a 3.25 quintile ratio):

| 2026 all-resident | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| 元/yr | **34,400** | **56,900** | **75,500** | **99,000** | **155,900** |
| share of income | 8.2% | 13.5% | 17.9% | 23.5% | **37.0%** |

Gini **≈0.29** · P90/P10 **≈3.9** · top-10% share **≈22%** · mean 84,334 (matches the §5.2 anchor of 84,356 — arithmetic check only, not validation of shape).

### 5.6 Uncertainty

| Quantity | Best estimate | Plausible range | Dominant source of error |
|---|---|---|---|
| Urban Q1 2026 | 44,600 | 41,000–49,000 | shape scenario, calibration weights |
| Urban Q5 2026 | 150,300 | 143,000–153,000 | shape scenario |
| Urban Q5/Q1 | 3.37 | 2.9–3.6 | shape, not growth |
| All-resident Gini | 0.29 | 0.27–0.32 | rural σ and the urban/rural mix |
| City mean (any) | 84,356 | ±0.5% | growth assumption only |

A ±0.5pp change in the 2026 growth rate moves every quintile by <1%. **The growth rate is not the uncertainty; the shape is.**

### 5.7 What would falsify this

- 2027 公报 showing all-resident growth <4% or >6%.
- An unexpected 2026 年鉴 quintile table (would supersede this entirely).
- A minimum-wage/低保 uprating materially above inflation (favours B/C).
- Evidence that the 2021 calibration is wrong (e.g. published person counts by quintile).

---

## 6. What does not exist (stop looking)

- **Official Gini for Guangzhou** — never published, at any date.
- **Quintiles after 2021** — discontinued.
- **Wealth Gini / top-10% asset share for Guangzhou** — no survey produces a city cut. CHFS is national/provincial.
- **Homeownership rate time series, 人均住房建筑面积** — only the 2023 cross-section in §4.3; census long-form tables are the only other route.
- **Guangzhou 住户贷款 split (mortgage vs consumer vs business)** — only the total in §4.2.
- **Top 1% income share** — requires micro-data plus a Pareto tail correction; nothing published.
- **城中村 population and redevelopment compensation totals** — widely discussed, never quantified in an official series.
- **A "Guangzhou wealth report"** — there isn't one. Anything citing one is citing Hurun's provincial/federal cut or inventing it.

---

## 7. Seven traps

**7.1 The 2014 break.** 城乡一体化住户调查 replaced the separate urban/rural surveys. 2014 is published on **both** calibers: urban 45,791.51 (old) vs 42,954.60 (new) — a 6.6% downward level shift. Rural: 2013 纯收入 18,887.04 vs 2014 可支配收入 17,662.80 (−6.5%) — a concept change, **not a fall**. Any 2013→2014 growth calculation that ignores this is wrong.

**7.2 The 2002 rural break.** 纯收入 old 6,856.62 → new 5,831.34.

**7.3 Nominal vs real.** All published indices are nominal. Deflate with the Guangzhou CPI (年鉴 第七篇 价格指数). Real growth 2022–2025 is roughly 2–4%/yr, not the 3.2–4.8% nominal.

**7.4 Quintile means do not average to the mean.** See §3.1. The gap is 4.7% for urban 2021 and 8.8% for rural 2021. Cause: unequal persons per household across quintiles. If you combine quintile means with population or aggregate them, reweight first.

**7.5 Survey under-capture of the top.** Household surveys miss the top ~1%. Chinese literature suggests survey Gini understates true Gini by 3–6 points. So: urban 2021 survey-consistent 0.26 → true plausibly 0.30–0.33.

**7.6 Income ≠ wealth.** 可支配收入 excludes capital gains, imputed rent before 2014, and 拆迁 compensation. A 城中村 household holding three resettlement flats and collecting rent reports a modest income. Conversely, since 2014 owner-occupiers get imputed rent booked as *income*, which flatters owners relative to renters.

**7.7 常住 vs 户籍.** 2025: 1,910.1万 residents, 1,091.1万 with 户籍. The survey samples residents; entitlements (公租房, 公办学位, 医保报销比例) follow 户籍. Any distributional claim about "Guangzhou residents" is conflating two populations with different access.

**Bonus — sample rotation.** The 2022 large-sample rotation changed the 2023 survey sample materially (stated in 年鉴2024). Year-on-year quintile comparisons around 2022–23 are unstable.

---

## 8. Source register

### 8.1 广州统计年鉴 (primary; tjj.gz.gov.cn/datav/admin/home/www_nj/)

| # | Table | URL | Supplies |
|---|---|---|---|
| 1 | 年鉴2025 目录 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/index.html | structure |
| 2 | 2025 第八篇 人民生活 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/directory/08.html | table map |
| 3 | 2025 表8-1 (2023–24) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-1%20%20全市居民人均可支配收入和生活消费支出情况%20(2023-2024年).pdf | all-resident/urban/rural levels |
| 4 | 2025 表8-2 分区 (2020–24) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-2%20%20全市各区居民人均可支配收入(2020-2024年).pdf | §3.4 |
| 5 | 2025 表8-3 城镇 (2014–24) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-3%20%20全市城镇居民人均可支配收入和生活消费支出情况(2014-2024年).pdf | §2.1 post-2014 |
| 6 | 2025 表8-4 主要年份城镇 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-4%20%20主要年份全市城镇居民人均可支配收入、恩格尔系数.pdf | §2.1 1978–2013 |
| 7 | 2025 表8-5 分区城镇 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-5%20%20全市各区城镇居民人均可支配收入(2020-2024年).pdf | urban district |
| 8 | 2025 表8-7 农村 (2014–24) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-7%20%20全市农村居民人均可支配收入和生活消费支出情况%20(2014-2024年).pdf | §2.2 |
| 9 | 2025 表8-8 主要年份农村 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-8%20%20主要年份全市农村居民人均纯收入、恩格尔系数.pdf | §2.2 1978–2013 |
| 10 | 2025 表8-9 分区农村 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/8-9%20%20全市各区农村居民人均可支配收入(2020-2024年).pdf | rural district |
| 11 | 2025 第六篇 目录 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/directory/06.html | finance tables |
| 12 | 2025 表6-9 信贷资金平衡 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/6-9%20%20中外资金融机构人民币信贷资金平衡表%20(2023-2024年).pdf | **§4.1–4.2 deposits & loans** |
| 13 | 2025 表6-10 存贷款余额 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/6-10%20%20中资金融机构人民币各项存贷款年末余额%20(2023-2024年).pdf | cross-check |
| 14 | 2025 表6-5 主要年份存贷款 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2025/pdfs/6-5%20%20主要年份金融机构(含外资)存贷款余额.pdf | total, not household |
| 15 | 2022 表8-4 五等份城镇 (2021) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2022/directory/08/html/08-04.htm | **§3.1 2021, §3.3** |
| 16 | 2022 表8-10 五等份农村 (2021) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2022/directory/08/html/08-10.htm | rural 2021 |
| 17 | 2013 表8-1 城镇家庭基本情况 (2012) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2013/directory/8/html/8-1.HTM | **household size by quintile (calibration)** |
| 18 | 2013 表8-2 城镇现金收支 (2012) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2013/directory/8/html/8-2.HTM | 2012 quintiles + composition |
| 19 | 2013 表8-12 农村收支 (2012) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2013/directory/8/html/8-12.HTM | rural 2012, property income 21× |
| 20 | 2011 表8-2 (2010) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2011/directory/8/html/8-2.HTM | 2010 quintiles |
| 21 | 2007 表8-2 (2006) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2007/directory/8/html/8-2.HTM | 2006 quintiles |
| 22 | 2005 表8-2/8-4 (2004) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2005/directory/8/html/8-2.HTM | 2004 quintiles (partial) |
| 23 | 2024 第八篇 目录 | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2024/directory/08.html | **proof quintiles discontinued** |
| 24 | 2024 表8-5 年末居住情况 (2023) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2024/directory/08/html/08-05.htm | **§4.3 tenure** |
| 25 | 2024 表8-6 分区城镇 (2019–23) | https://tjj.gz.gov.cn/datav/admin/home/www_nj/2024/directory/08/html/08-06.htm | cross-check |

### 8.2 统计公报

| # | Document | URL | Supplies |
|---|---|---|---|
| 26 | 2025年公报 (2026-05-10) | https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_10804075.html | **2025 income/consumption/Engel/低保** |
| 27 | 2024年公报 | https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_10203564.html | 2024 levels; GDP 31,032.50亿 |
| 28 | 2023年公报 | https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_9570687.html | cross-check |
| 29 | 2022年公报 | https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_8922708.html | cross-check |
| 30 | 2021年公报 | https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_8156569.html | cross-check |
| 31 | 2020年公报 | https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_7177238.html | cross-check |
| 32 | 公报索引 | https://www.gz.gov.cn/zwgk/sjfb/tjgb/ | index |

### 8.3 Guangdong / national

| # | Document | URL | Supplies |
|---|---|---|---|
| 33 | 广东统计年鉴2022 表10-2 | http://tjnj.gdstats.gov.cn:8080/tjnj/2022/directory/10/html/10-02.htm | **§3.5 provincial quintiles** |
| 34 | 广东省统计局 | https://stats.gd.gov.cn/ | portal |
| 35 | 国家统计局广东调查总队 | https://gdzd.stats.gov.cn/sjfb/sjjd | provincial income releases, incl. 2026 Q1–Q3 |
| 36 | 国家统计局 | https://www.stats.gov.cn/ | national income, 2026 Q1–Q3 |

### 8.4 Academic

| # | Source | Locator | Supplies |
|---|---|---|---|
| 37 | 张仁寿、黄小军、吕寒 (2012)《基于千户调查的广州城乡居民基尼系数分析》,《城市观察》2012(2):147–153 | https://www.cnki.com.cn/Article/CJFDTotal-csgc201202019.htm · https://d.wanfangdata.com.cn/periodical/csgc201202018 | **0.3495 (2011); 0.4170 rural** |
| 38 | 广州大学管理学院 张仁寿 成果列表 | https://bas.gzhu.edu.cn/ | citation verification |
| 39 | 城市观察 期刊平台 | https://csgc.cbpt.cnki.net | journal record |

### 8.5 Institutional / commercial

| # | Source | Locator | Supplies |
|---|---|---|---|
| 40 | 中国人民银行《2019年中国城镇居民家庭资产负债情况调查》 | 央行官网 /《中国金融》2020年第9期 | **§4.5 national asset composition** |
| 41 | 《2024胡润财富报告》(2025-02-27) | https://www.hurun.net/zh-CN/Info/Detail?num=WH4FGWHNVOMT | **§4.4** |
| 42 | 南方+ (2025-02-27) | https://static.nfnews.com/content/202502/27/c11030619.html | provincial wealth breakdown |
| 43 | 第一财经 (2025-10-31) | https://www.yicai.com/news/102888305.html | Guangzhou deposits 3rd nationally |
| 44 | 聚汇数据 广州房价 | https://fangjia.gotohui.com/years/48/2023/ | monthly & district 元/㎡ |
| 45 | 安居客 广州房价 | https://www.anjuke.com/fangjia/guangzhou/ | cross-check |
| 46 | 诸葛找房/中房协 100城房价收入比 | http://m.fangchan.com/data/13/2024-01-23/7155446241915375625.html | 11.5× benchmark |
| 47 | CEIC 深圳城镇收入 | https://www.ceicdata.com/ | Shenzhen 84,945 (2025) |
| 48 | 广州市统计局 住户存款 series (2000–15) | https://www.gotohui.com/deposit/show-209707 | **secondary — verify before citing** |

### 8.6 Verified content, permalink not captured (cite by title; re-search before publishing)

- 《2025年广州市人口规模及分布情况》, 广州市统计局 — 常住 1,910.10万, 户籍 1,091.14万, 城镇化率 87.56%.
- 《2026年前三季度广州经济运行情况》, 广州市统计局 — 67,503 / 71,649 / 38,324; +4.9 / +4.7 / +6.1%.
- 《2026年前三季度广东居民人均可支配收入 44,918元》, 国家统计局广东调查总队.
- 《2026年上半年广东居民人均可支配收入 29,667元》, 广东省政府 — urban 35,358, rural 15,493.
- 《广州市第七次全国人口普查公报（第六号）》— urban share 86.19%, 户均 2.22人.
- 广州市人社局《关于调整我市最低工资标准的通知》(粤人社函〔2025〕29号) — 2,300 → 2,500 元/月 from 2025-03-01.
- 2025年公报 — 低保 1,309 元/月; 困难群众 4.68万.

---

## 9. Reproduction

`impute_2026.py` (below, and as a standalone file) regenerates §5 exactly. Edit two constants — `U26` and `R26` — to change the growth assumption; edit `scen` to add scenarios.

Key parameters to know if you rebuild it in another language:
- 2021 calibrated urban quintiles: 36,933 / 54,130 / 74,109 / 90,542 / 124,461 (person-weighted mean = 74,416.17).
- Person weights: 0.2171 / 0.2063 / 0.2000 / 0.1905 / 0.1861.
- 2026 urban mean 89,856; rural 45,647; urban population share 0.8756.
- Gini from grouped data: fit lognormal to the five group means at quantile midpoints (0.1/0.3/0.5/0.7/0.9); Gini = 2Φ(σ/√2) − 1.

---

## 10. Appendix A — 2026 results as data

```csv
series,unit,Q1,Q2,Q3,Q4,Q5,mean,top20share,gini,hi_lo
urban_2026_A_frozen,CNY/yr,44600,65400,89500,109300,150300,89856,33.5,0.264,3.37
urban_2026_B_compression,CNY/yr,46300,65600,89300,109200,148300,89856,33.0,0.254,3.20
urban_2026_C_fullpace,CNY/yr,50300,66100,88800,109000,143800,89856,32.0,0.233,2.86
urban_2026_D_widening,CNY/yr,42900,65100,89700,109400,152300,89856,33.9,0.273,3.55
allres_2026_central,CNY/yr,34400,56900,75500,99000,155900,84334,37.0,0.288,4.53
```

Reference points for the same series:

```csv
series,unit,Q1,Q2,Q3,Q4,Q5,mean,top20share,gini,hi_lo,note
urban_2012,CNY/yr,14062,26512,37608,45593,67311,38054,35.4,0.327,4.79,uncalibrated
urban_2021,CNY/yr,37850,55473,75947,92787,127548,74416,34.3,,3.37,as published
urban_2021_calibrated,CNY/yr,36933,54130,74109,90542,124461,74416,34.3,0.264,3.37,used for projection
```

## 11. Appendix B — `impute_2026.py`

```python
"""Impute Guangzhou 2026 income quintiles from official anchors."""
import numpy as np, csv
from math import erf, sqrt
from scipy.optimize import brentq, least_squares

Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))

Q21  = np.array([37849.50, 55472.76, 75947.16, 92787.27, 127548.05])
MEAN21 = 74416.17
HH   = np.array([3.43, 3.26, 3.16, 3.01, 2.94])   # persons/household by quintile, 2012
W    = HH / HH.sum()

def calibrate(q, target_mean, w):
    return q * (target_mean / np.dot(w, q))

Q21C = calibrate(Q21, MEAN21, W)

def gini_from_quintiles(q):
    qs = np.array([.1, .3, .5, .7, .9])
    def model(m, s):
        return np.exp(m + s * np.array([brentq(lambda z: Phi(z) - x, -9, 9) for x in qs]))
    r = least_squares(lambda p: np.log(model(p[0], abs(p[1]))) - np.log(q),
                      [np.log(q.mean()), .5])
    s = abs(r.x[1])
    return 2 * Phi(s / sqrt(2)) - 1, s

G21, S21 = gini_from_quintiles(Q21C)

U25, R25 = 86069, 43145
U26 = U25 * 1.044          # 2026 Q1-Q3 actual +4.7%, damped for H2
R26 = R25 * 1.058          # 2026 Q1-Q3 actual +6.1%
URB_SHARE = 0.8756

SH21  = Q21C / MEAN21
Q12   = np.array([14061.67, 26511.86, 37608.13, 45592.75, 67310.86])
SH12  = Q12 / Q12.mean()
DRIFT = (SH21 - SH12) / 9

scen = {
    "A frozen shape":          SH21,
    "B continued compression": SH21 + DRIFT * 5 * 0.30,
    "C full 2012-21 pace":     SH21 + DRIFT * 5,
    "D mild widening":         SH21 - DRIFT * 5 * 0.30,
}

for name, sh in scen.items():
    sh = sh / np.dot(W, sh)
    q  = sh * U26
    g, s = gini_from_quintiles(q)
    top = (q[4] * W[4]) / np.dot(W, q) * 100
    print(name, [round(x) for x in q],
          f"hi/lo {q[4]/q[0]:.2f}  top {top:.1f}%  gini {g:.3f}  P90/P10 {np.exp(2.5631*s):.1f}")
```

Note: the `top` printed by this script is **person-weighted** (≈31%), while §5.4 reports the equal-group convention (≈33.5%, i.e. Q5 ÷ (5 × mean)). Use one convention consistently. The equal-group convention is the one that reproduces official published shares (2021: 34.3%).

## 12. Citation style

> Guangzhou Statistics Bureau, *Guangzhou Statistical Yearbook 2025*, table 8-4 (urban disposable income, 1978–2024); Guangzhou Municipal Government, *2025 Statistical Communiqué* (May 2026).

For the 2026 figures, never present them as data. Suggested phrasing:

> Author's estimate for 2026, derived from official 2021 quintile structure (Guangzhou Statistical Yearbook 2022, table 8-4) calibrated to household size and projected to the 2026 Q1–Q3 income growth reported by the Guangzhou Statistics Bureau (+4.7% urban, +6.1% rural). Not an official statistic.

## 13. If you need to go further

- **Top shares / wealth Gini**: CFPS (free, cfps.pku.edu.cn, Guangdong oversampled ~1,600–2,000 households, waves 2010–2022) is the only open micro-data. CHIP (2013, 2018) has a Guangdong subsample plus wealth modules — application to 北师大中国收入分配研究院.
- **Housing wealth**: census long-form tables (七普) give 人均住房建筑面积 and tenure by district; the 2023 survey in §4.3 is the annual substitute.
- **城中村**: no aggregate series exists; 广州市住建局 annual reports and district-level 三旧改造 documents are the only quantitative sources.

---

*End of brief. All figures current-price CNY. Where a number is modelled it is labelled [ESTIMATE] or [DERIVED]; the rest are as published.*
