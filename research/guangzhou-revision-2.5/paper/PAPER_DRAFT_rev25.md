# Does the Sorting Machine Find Talent? A Transparent Simulation of Guangzhou's Path from Junior Secondary School to Selective University

James W. Menefee III

First draft, Revision 2.5, 4 December 2026

> **Draft notes (remove before circulation).** Every number in this draft is read from a saved file named in Appendix C. Results are statements about a model, not measurements of Guangzhou. Items marked [CHECK] still need a primary-source check. This draft is for rewriting; numbers, sources and the [CHECK] marks must survive the rewrite unchanged.

---

## Abstract

China's examination system claims to sort students by merit. This article asks whether Guangzhou's sorting machinery, taken as a whole and on its own terms, finds the students it says it is looking for. The test is simple: does a pupil whose ability places them in the top tenth of their cohort reach a top-tenth university place, whatever their family's means? No public dataset follows the same pupils from the senior-high entrance examination (zhongkao) to the university entrance examination (gaokao), so I build a microsimulation of one Guangzhou cohort from the city's 2026 admissions rules, official statistics and published studies of tutoring, schooling and skill formation. Uncertain inputs are drawn from wide ranges across 20,480 settings, and only the 732 settings that reproduce three observed features of Guangzhou are kept. In the model, 56% of able pupils from poorer local families reach a selective place, against 83% from richer families. The loss is concentrated at the elite tier of the zhongkao, not at the academic–vocational divide, and most of it is in place before age 15. At equal zhongkao scores and equal starting ability, richer pupils are ahead in every one of the 732 settings. Whether the system is fair at equal scores alone depends on whether early advantages fade or compound between 15 and 18, which no public Chinese data yet measure. The model is a way of joining a scattered literature into one account and of identifying which missing measurements matter most. Its code and inputs are public, so anyone with better data can replace a guess with a value and run it again.

**Keywords:** China; shadow education; examinations; educational inequality; simulation; Guangzhou

---

## 1. Introduction

Many of the students I teach at a Guangzhou boarding school believe the examination system is fair. It is meant to be. The zhongkao at about age 15 and the gaokao at about 18 are impersonal: a score decides, and the score does not know where a pupil lives or what their parents earn. This article takes that claim seriously and asks whether the system is fair on its own terms.

A system that sorts on merit should pass a plain test. Take a pupil who genuinely belongs among the top tenth of the cohort by ability. Does the system place that pupil in a university place among the top tenth? Or does family background, the economic and cultural baggage a pupil carries, hold them back?

The question has two familiar answers in the literature. One, associated with Caplan (2018), treats schooling largely as a signalling device. On that view, what matters is whether the examinations read underlying ability accurately; advantages bought along the way, such as tutoring, may lift scores without lasting much. The other, developed across decades of research on shadow education (Bray, 1999, 2024), stresses how private resources are converted into examination advantage and how that advantage is protected over time. The two views make different predictions about one quantity in particular: whether an early advantage fades or locks in between 15 and 18. That quantity turns out to be the largest single unknown in this study.

This article does not test either view directly. Instead it asks a narrower, measurable question: given what the literature reports about each part of Guangzhou's system, where in the sorting machinery are able pupils from poorer families lost, and how much of that loss depends on things nobody has yet measured? The "machinery" here is more than the two examinations. It includes kindergarten, the neighbourhood junior school, the quota rules and hukou caps at the zhongkao, private places, the boarding regime, class re-sorting within senior high, holiday tutoring, full-time private preparation and the special admission routes at the gaokao.

The data that would answer this directly do not exist in public. Nobody outside the schools and the examination authorities can follow the same pupils from one gate to the next. I therefore build a simulation: a computer model of a Guangzhou cohort that applies the city's actual admissions rules to synthetic pupils whose ability, family background and path are all known. The study has three contributions. First, it brings a literature that is scattered across economics, sociology, comparative education and official statistics into one account that can be checked step by step. Second, it shows which conclusions hold whatever the unknowns are and which turn on one or two of them. Third, the model is released as open code with a complete record of where every input comes from (Appendix A), so that researchers with better data can replace a guess with a measurement.

Section 2 describes Guangzhou's system and the literature on each part of it. Section 3 explains why simulation is a standard tool for questions like this one. Section 4 describes how the model was built, including the role of AI systems. Section 5 sets out the model and how it is tested against what is known. Section 6 reports results. Section 7 discusses them, Section 8 sets out what data would settle the open questions, and Section 9 concludes.

---

## 2. Guangzhou's sorting machinery

### 2.1 From kindergarten to the zhongkao

Sorting in Guangzhou begins well before any examination. Kindergarten attendance is close to universal, but kindergartens differ. In 2025, 91.26% of Guangzhou's 511,000 kindergarten children attended "inclusive" (普惠性) kindergartens with regulated fees; the remaining 8.74%, about 44,700 children, attended fee-charging kindergartens (Guangzhou Education Bureau, 2026). Many of the latter sell bilingual instruction, often with foreign teachers.

What such early advantages are worth later is uncertain. A study of 1,285 children in rural western China found that attending preschool at all was associated with 0.47 SD higher cognitive development, and that preschool quality was associated with a further 0.11 SD, with larger gains among disadvantaged children (Wang et al., 2024). But a longitudinal study of 697 children in Shanghai and Guizhou found that, after controlling for baseline ability and family characteristics, preschool quality was not associated with outcomes by Grade 2 (Rao et al., 2025). The first result describes children aged 3 to 5; the second suggests that differences in preschool quality may not survive the first years of primary school.

Compulsory schooling in Guangzhou is assigned by residence. Families with Guangzhou hukou attend the public junior school of their neighbourhood. Many families without it attend private (民办) junior schools or purchased places. In 2026, 31,652 of the 149,479 zhongkao candidates (21.2%) did not hold Guangzhou hukou (Guangzhou Admissions Office, 2026a). Because richer families cluster in better-resourced neighbourhoods, residential sorting carries family advantage into the school a child attends.

### 2.2 Tutoring before and after 2021

Private supplementary tutoring was widespread in urban China before 2021. National household surveys by the China Institute for Educational Finance Research put participation among primary and secondary pupils at 36.1% in 2017 (Wei, 2024). In July 2021 the central authorities restricted for-profit tutoring in core subjects for compulsory-stage pupils, the "Double Reduction" policy (General Office of the CPC Central Committee & General Office of the State Council, 2021). Large parts of the market closed: Bray (2024, p. 899) reports that 92% of tutoring institutions shut. Participation nationally fell to 13.5% in 2023 and recovered to 20.1% in 2025 (Wei, 2026). At one Guangzhou school, Liu et al. (2024) found 19.75% of pupils still tutored after the policy.

Tutoring did not vanish; it moved. Bray's (2024) analysis of the "timescapes" of shadow education is directly relevant here. Tutoring is organised around school time: it takes "waiting time" before examinations (p. 897), and it can take time from school itself, which Bray, drawing on Fadil's work in Egypt, calls "poached time" (p. 894). Bray also describes how, in China, regulations limited weekday tutoring to before 9 p.m. (p. 895) and how some tutorial centres offered boarding (p. 896). His discussion of an "educational arms race" (p. 898) and of how economic, social and cultural capital shape who tutors and how (pp. 898–899, drawing on Bourdieu) gives the model three of its mechanisms: richer families buy more, families buy more when their peers do, and families with more resources may buy more effective tutoring.

How much tutoring raises scores is contested. A meta-analysis of 89 randomised trials of structured tutoring programmes, mostly outside China, found an average effect of 0.29 SD (Nickow et al., 2024). Chinese observational studies of ordinary commercial tutoring, by contrast, often find small, null or even negative effects (Zhang & Xie, 2016; Zhang, L., 2024; Zhang, Z. et al., 2025). In Russia, Loyalka and Zakharov (2016) found that shadow education helped high achievers prepare for university, while lower achievers tended to use lower-quality programmes. Section 6.6 returns to why observational studies in China might find no effect even where one exists.

### 2.3 The first gate: the zhongkao

The zhongkao divides the cohort between academic senior high and vocational education, and within the academic track between more and less selective schools. In 2026 Guangzhou planned 101,720 general senior-high places: 77,242 public (75.9%) and 22,509 private (22.1%) (*Nanfang Daily*, 2026). At applicable public "model" and first-tier schools, at least half of each school's plan must be allocated as quota places (名额分配) to junior schools, subject to a minimum score; in 2026 these quotas totalled 31,858 places (Guangzhou Admissions Office, 2026b). Public schools may admit non-local pupils without special eligibility only up to 8–18% of their plan, a range rising to 8–20% from 2027 (Guangzhou Admissions Office, 2026c; Guangzhou Education Bureau, 2024). Non-local pupils who do not meet the conditions for public senior high may apply only to private schools and Sino-foreign programmes.

Most academic pupils board. The 2026 admissions guide lists 62,167 boarding beds for 73,515 public places in my school-by-school extraction, a ratio of 0.846; across all schools the official totals are 90,737 beds for 101,720 places. Boarding pupils live at school from Sunday evening to Friday, which limits weekday tutoring and weekday help at home.

### 2.4 Senior high and the second gate

Inside senior high, pupils are commonly grouped into class bands and re-sorted in the second year on recent performance. Studies of magnet classes and elite schools in China find gains of up to 0.435 SD, about seven-tenths of it attributable to peers (Wu et al., 2019), and school value-added effects of 0 to 0.20 SD (Park et al., 2015; Dee & Lan, 2015). Holiday tutoring is common: before 2021, 39.6% of senior-high pupils in first-tier cities took part (Wei, 2024). A small group of wealthy families withdraw their children from regular classes for full-time private preparation, which informants price at ¥60,000–80,000 per semester, and up to about ¥100,000 per month for full-time one-to-one tutoring.

At the gaokao, some pupils reach university through routes other than the general examination, notably the art examination and the joint examination for residents of Hong Kong, Macau and Taiwan. Both routes are open mainly to families with money or the right residence status.

### 2.5 What is known and what is not

Each of these pieces is studied somewhere. What is missing is an account of how they combine for the same pupils over the same years. A tutoring study measures tutoring; a school-effect study measures schools; a policy analysis describes rules. None follows an able child from a poorer family through every gate. That is the gap this study tries to fill, with a method suited to combining evidence of uneven quality.

---

## 3. Why a simulation

### 3.1 Simulation as a policy tool

Simulation models of this kind are routine in public policy. They are used when a decision must be made before full data exist, or when the question is what would happen under rules that cannot be tried. Governments simulate how tax and benefit reforms change each household's income before they are passed; EUROMOD does so for every member state of the European Union (Sutherland & Figari, 2013), and the NBER's TAXSIM model has long served the same purpose in the United States (Feenberg & Coutts, 1993). When New York City redesigned its high-school match in the mid-2000s, design choices were evaluated with simulations on real application data (Abdulkadiroğlu, Pathak & Roth, 2009). The US Preventive Services Task Force's 2021 decision to begin colorectal cancer screening at age 45 rather than 50 drew on three independent simulation models of patient cohorts, because no trial can test every starting age (Knudsen et al., 2021). In education, Reardon and colleagues built a simulation of how students sort into US colleges by family resources and used it to estimate what different admissions policies could achieve (Reardon et al., 2016, 2018). This study belongs to the last family: a model of who sorts where, and why.

### 3.2 Why simulation fits this question

The fairness test needs three things that ordinary data cannot provide at once. It needs to follow the same pupils through both examinations; public data do not link zhongkao and gaokao records. It needs to hold everything else fixed while one thing changes, for example the same pupils with and without boarding; real pupils cannot be run twice. And it needs to see underlying ability separately from scores, because the test is defined by ability and every examination measures ability with error.

The usual tools of comparative education—surveys, interviews, document analysis and regression on survey data—are indispensable, and this model is built from their findings. But each sees part of the system. A simulation sees all of it at once, because every synthetic pupil's ability, family and path are known. Its weakness is the mirror image: it knows only what it is told. The answer to that weakness is not to trust the model but to test it, as Section 5 describes.

### 3.3 Why Monte Carlo

"Monte Carlo" means running a model many times with randomness built in and studying the spread of results. Two kinds of randomness are involved. Within one run, each of 40,000 synthetic pupils has a random starting ability, family wealth, teacher and examination-day luck, as real pupils do. Across runs, the assumptions themselves vary. How much does a family's resources add to a score by 15? How fast does an early advantage fade? Rather than choose one value for each such unknown, I draw each from a range and run the model again, 20,480 times.

The result is not a single answer but a map: which conclusions hold whatever the unknowns are, and which change sign depending on one or two of them. That map is the main product. It tells a reader where the evidence is already strong enough to support a conclusion, and where a particular new measurement would change the answer. I follow the standard structure for reporting simulation studies (aims, data-generating mechanism, estimands, methods and performance measures; Morris, White & Crowther, 2019).

### 3.4 What the model is for

The model is best understood as a device for synthesis. Its logic is conditional: if each mechanism works roughly as the studies cited in Appendix A report, then this is how they combine in Guangzhou, and these are the places where the combination depends on something not yet measured. It is not a forecast and it is not an estimate of Guangzhou's actual outcomes. It is a structured way of asking what the existing literature, taken together, implies, and of making each step open to challenge.

---

## 4. How the model was built

### 4.1 Origins

The project did not begin with Guangzhou. It began with Cambodia and Egypt, two well-studied cases in the shadow-education literature. In Cambodia, teachers charge their own pupils for supplementary lessons, and mastering the curriculum in practice requires both school and paid tutoring (Brehm & Silova, 2014; Bray et al., 2016). In Egypt, tutoring is so widespread in general secondary schools that teachers and pupils both invest less in regular classes (Sieverding, Krafft & Elbadawy, 2019).

My starting idea was that there is a certain amount of preparation a pupil must do to compete at an examination gate at their level of ability, and that this burden is carried somewhere: in school, at home or in paid tutoring. Policy moves it between them. Guangzhou looked like the reverse of Cambodia. It had closed much of its tutoring market in 2021, and most of its senior-high pupils board. If the burden cannot go to the market, does it go into the school, through long days and heavy homework, or into homes, where better-resourced families can carry more of it?

A general model of that idea soon gave way to a model of what actually happens in Guangzhou: the real admissions rules, the real hukou restrictions, the real share of beds. Two parts of the model came from fieldwork. When I asked my boarders about tutoring, they said they did little during term. A tutor in Guangzhou, reviewing about fifty of the model's assumptions with me, pointed to the holidays: demand had moved into the school breaks. That matched the temporal patterns described by Bray (2024), and holiday tutoring became a separate part of the model. The same conversations described the top of the market, full-time one-to-one preparation.

One hypothesis I brought to the project was that cheap tutoring adds little. Loyalka and Zakharov (2016) had already reported a closely related pattern in Russia, and Revision 2.4 tested it as a "quality floor" (Section 6.8).

### 4.2 Finding the documents and the literature

AI systems did much of the searching. DeepSeek, working through an agent harness, was particularly effective at finding Guangzhou and Guangdong policy documents and statistical releases on the Chinese internet; Gemini and ChatGPT also searched. Where possible, full texts of studies were obtained and read rather than abstracts alone, and several mechanisms in the model changed as a result. Every official number used in the model was then checked against its source; Appendix A gives each locator. Some numbers could be verified only in secondary reports, and these are marked.

### 4.3 From assumptions to code

I wrote each assumption in words. AI coding assistants (Claude and ChatGPT/Codex) translated them into Python. The model itself is short: one function of about 260 lines inside a file of 362. I am not trained to audit such code line by line, so the workflow was designed so that correctness did not depend on my reading it. Every new feature is switched off by default and, when off, reproduces the previous version exactly; its effect is measured by running the same synthetic pupils with it on and off. Different AI systems reviewed one another's code, and these reviews caught real errors, including a boarding flag applied to the wrong pupils and two bonuses measured in the wrong units. Each was corrected and its effect reported. Every number in this article is read from a saved output file, never typed by hand.

### 4.4 A formal backstop

A simplified version of the model, in which every relationship is linear and every random part is normally distributed, can be solved exactly. That solution was checked against a separate simple simulator (the signs agreed in 98% of 864 test cases), against the full model, and in Lean, a proof assistant used by mathematicians. Lean confirms that the algebra of the simplified version contains no errors. This is a backstop, not a proof: it shows the core logic is internally consistent. It says nothing about whether the full simulation is correct in every detail, or whether its assumptions describe Guangzhou.

### 4.5 What the AI systems did not do

The research question, the fairness test, the choice of Guangzhou, the framing that runs from Cambodia to Guangzhou, the decision to model holiday tutoring separately and the judgments about which assumptions are plausible are mine. AI systems searched, translated, coded and reviewed. They did not choose the conclusions, which are read from saved runs. Where results contradicted earlier versions, the earlier versions were corrected openly in the project record.

---

## 5. The model and how it is tested

### 5.1 The model in six steps

The model is one function that runs through six steps. Model names appear in brackets for readers who wish to find them in the code; Appendix A gives each line.

**Step 1: the cohort.** Forty thousand pupils are distributed across 300 junior-school neighbourhoods. Family wealth partly follows the neighbourhood (`SEG`). A share of pupils lack Guangzhou hukou (`NONHUKOU`), and their families are on average less wealthy (`NH_WEALTH`). Household income follows a lognormal distribution calibrated to Guangzhou's official income statistics (`MED_INCOME`, `INC_SIGMA`). Each pupil receives a starting ability, weakly related to family wealth (`TAL_WEALTH`).

Formally, for pupil *i* in neighbourhood *j*, log wealth is *w_i = s·z_j + √(1−s²)·e_i + h·NL_i*, where *z_j* is the neighbourhood's wealth, *NL_i* marks a non-local pupil, *s* is `SEG` and *h* is `NH_WEALTH`. Income is *y_i = M·exp(σ·w_i)*, with *M* the median and *σ* the spread.

**Step 2: skill at 15 and the zhongkao.** Skill at 15 is starting ability plus four advantages: what the family provides at home (`HOME`); the quality of junior-school teachers, which is somewhat better in richer neighbourhoods (`TEACH_ZONE`) and weaker in the private schools many non-local pupils attend (`MINBAN_PEN`); a premium kindergarten for the wealthiest 8.74% (`KG_EFF`); and any gain from tutoring before the zhongkao (`PRE_EFF`), which richer families buy more often and which the 2021 restriction reduces (`BAN_RED`, `BAN_GRAD`). The zhongkao score is skill plus examination-day luck (`NOISE`):

*zk_i = a_i + H·w_i + t_j(i) + K_i + P_i·b + ε_i*

where *a* is ability, *H·w* the home contribution, *t* the teacher effect, *K* the kindergarten term, *P_i·b* tutoring and *ε* luck.

**Step 3: the first gate.** Pupils are ranked by zhongkao score. Public academic places (`ACAD`) are filled in score order, but non-local pupils can take only a capped share of them (`QUOTA`). Non-local pupils who clear the score line but are shut out by the cap can take a private academic place if their family can afford it. Elite places, defined here as the provincial- and city-run senior highs (`ELITE`, 10% of the cohort), are filled partly by quota places reserved for each junior school (`ZHIBIAO`, with a minimum score `ZB_FLOOR`) and partly by open ranking. In every senior high the top eighth form a top band with better teaching and stronger peers (`TOP_TEACH`, `PEER`).

**Step 4: senior high.** The head start from step 2 changes. The parts that came from teachers, kindergarten and early tutoring fade at one rate (`DECAY`) and the part from home at another (`HOME_FADE_RATIO`). Day pupils go on receiving help from home; boarders receive much less on weekdays (`HOME_HS`, `BOARD_HOME`; 84.6% of academic pupils board, `BOARD_SHARE`). Every pupil keeps learning (`GROW`). In some settings only underlying ability drives that learning; in others the skill a pupil has at 15 drives it too, so early advantages compound (`DYN_COMP`). Growth is *GROW·((1−c)·a_i + c·z15_i)*, where *z15* is standardised skill at 15 and *c* is `DYN_COMP`.

**Step 5: re-sorting and tutoring in senior high.** In the second year, classes are re-sorted on recent performance and entrance rank (`REBAND_PERF`). Families decide on term-time and holiday tutoring (`TERM_SHARE`, `HOL_SHARE`). Richer families buy more; families buy more when their child is slipping below where the family expects to be (`INSURE`) and when classmates buy it (`RHO_DEMAND`). Day pupils tutor three times as often in term as boarders. A small wealthy group, who can pay ¥140,000 a year out of no more than half their income, leaves regular classes for full-time private preparation (`FT_SHARE`, `FT_EFF`).

**Step 6: the second gate.** The gaokao score is skill at 18 plus tutoring gains (`POST_EFF`) plus luck. Some wealthier pupils gain an advantage through the art-examination route or the Hong Kong, Macau and Taiwan joint examination (`ART_SHARE`, `ART_BONUS`, `HK_SHARE`, `HK_BONUS`). The top tenth of the whole cohort win a selective-university place.

That is the whole model. The full equations, with code lines, are in the technical companion (Appendix B).

### 5.2 Measures

"Able" means the top tenth of starting ability. "Richer" and "poorer" mean the top and bottom 40% of local families by wealth. Three measures are reported:

- **The gap:** the share of able poorer pupils reaching a selective place, compared with able richer pupils.
- **The equal-score test (S):** among pupils with the same zhongkao score, how much more likely richer pupils are to reach a selective place than poorer ones. A value of 1 means equal chances.
- **The equal-score, equal-ability test (S\*):** the same comparison among pupils who also had the same starting ability. This is stricter, because the same score can conceal different routes to it.

### 5.3 Many settings, and why most are discarded

The model has some 40 inputs that are unmeasured or only partly measured. I drew 20,480 combinations of them, each simulating 40,000 pupils, so about 820 million synthetic pupils in the main design. Most combinations describe a Guangzhou that does not exist: one with 70% of pupils in tutoring, say, or with family wealth explaining almost none of the variation in zhongkao scores. These are discarded. A setting is kept only if it reproduces three things known about Guangzhou:

1. pre-zhongkao tutoring participation of 15–30%, bracketing 19.75% at a Guangzhou school (Liu et al., 2024) and 20.1% nationally in 2025 (Wei, 2026);
2. senior-high tutoring participation of 20–40%, below the 39.6% pre-2021 ceiling (Wei, 2024);
3. family background explaining 8–17% of the variation in zhongkao scores, bracketing the 12.6% that socio-economic status explains in reading scores in Beijing-Shanghai-Jiangsu-Zhejiang in PISA 2018 (OECD, 2019).

A further screen removes settings in which the hukou cap would be impossible to fill. Of 20,480 settings, 732 (3.6%) pass. All results below come from these 732. Where a range is given, it is the 5th to 95th percentile across them: a description of how much the answer depends on the unknowns, not a confidence interval for Guangzhou.

The filter is honest about its limits. It narrows tutoring demand sharply (the spread of holiday tutoring take-up shrinks by 63%) but leaves the most important structural unknowns almost untouched: how fast early advantages fade, whether early skill compounds, and how much the home adds. Three facts about tutoring participation cannot tell us how learning works.

### 5.4 Checks

| Check | What it guards against | Result |
|---|---|---|
| Each new feature, when off, reproduces the previous version exactly | silently changing old results | passed for every revision, including 2.5 |
| Paired comparisons on the same synthetic pupils | mistaking chance for an effect | used for every reported effect |
| Repeat cohorts (up to 100 fresh cohorts per setting) | one unlucky cohort driving a result | reported where relevant |
| Full cohort size (151,000) | small-sample artefacts | no material difference |
| Guangzhou's 216 real campuses instead of 60 stylised schools | simplified schools driving results | differences under 0.3 points |
| Exact solution of a simplified version, checked in Lean | algebra or coding errors in the core | signs agree in 98% of 864 cases; Lean check passed |
| Regressions on synthetic pupils with a known true effect | over-trusting observational methods | see Section 6.6 |
| Cross-review by different AI systems | coding errors | errors found, corrected and reported |
| Fixed seeds, saved outputs, checksums | irreproducible or hand-typed numbers | all runs reproducible |

---

## 6. Results

All numbers describe the model under its stated assumptions. "Typical" means the median of the 732 settings.

### 6.1 The gap among able pupils

Among local pupils in the top tenth of starting ability, **56.3% of those from poorer families reach a selective university place, against 82.7% of those from richer families** (ranges 43.2–69.0% and 73.4–89.9%). The typical gap is 26 percentage points; richer able pupils are 1.73 times as likely to succeed (range 1.28–2.40). Among all able pupils, 71.7% of local and 60.7% of non-local pupils reach a selective place.

### 6.2 Where able pupils are lost

The obvious place to look for lost talent is the academic–vocational divide. In the model, almost no able local pupil is lost there: the typical share of able local pupils who fail to reach academic senior high is zero (95th percentile 0.5%). Among able non-local pupils it is 1.8% (95th percentile 14%), because of the hukou cap and the cost of private places.

The loss happens one tier higher. Of able local pupils, **54.3% from poorer families enter an elite senior high, against 82.5% from richer families.** That 28-point difference closely matches the 26-point gap at university entry. In the model, the decisive sorting is not whether an able poorer pupil reaches academic senior high, but whether they reach a top one. And it is largely complete by age 15.

Switching off one source of advantage at a time shows where the gap is built. In the Revision 2.3 runs, on which Revision 2.5 changes the gap by less than half a point, removing the home contribution narrows the gap by 14.1 points, removing the neighbourhood difference in junior-teacher quality narrows it by 4.2 points, and removing the effect of pre-zhongkao tutoring narrows it by 1.2 points. The largest single source of the gap in the model is what families provide at home, not what they buy.

### 6.3 Examination-day luck

How much does luck on the day matter? I count an able local academic pupil as "lost to luck" if their gaokao score without the day's random error would have cleared the selective cut-off, holding the cut-off fixed. By that definition, **6.0% of able local pupils miss a selective place through bad luck, and 4.6% win one through good luck.** Luck therefore reshuffles places among able pupils without much changing the total. It explains 31% of the misses among able richer pupils but only 15% among able poorer pupils: when an able poorer pupil misses, the reason usually lies in skill built, or not built, earlier.

Across the cohort, 31% of selective places go to pupils outside the top tenth of starting ability. Some of this is luck, and some is accumulated advantage.

### 6.4 Is the system fair at equal scores?

At the same zhongkao score, richer pupils are typically 4.7% more likely than poorer pupils to reach a selective place (S = 1.047; range 0.84–1.25), and they are ahead in 63% of settings. This average conceals the central finding: **the answer depends on whether early skill compounds.**

| Settings ranked by compounding (`DYN_COMP`) | Typical S | Settings where richer pupils are ahead |
|---|---|---|
| Lowest third | 0.99 | 43% |
| Middle third | 1.06 | 64% |
| Highest third | 1.10 | 80% |

Why would poorer pupils ever do better at the same score? Because the same score means different things. A poorer pupil who reached it did so with less help and so, on average, has more underlying ability than a richer pupil with the same score. If the richer pupil's extra help fades in senior high, the poorer pupil's ability shows through. If it compounds, it does not.

The literature on fade-out offers one anchor. In the United States, three-quarters or more of teacher-induced learning fades within a year (Jacob, Lefgren & Sims, 2010). If I keep only settings with that much fade (`DECAY` of at least 0.67; 190 settings), able poorer pupils reach a selective place at 60.0% against 83.0% for richer pupils, and the equal-score measure falls to 0.96. With little fade (`DECAY` below 0.33; 282 settings), the figures are 52.3%, 82.3% and 1.10. Strong fade-out narrows the gap but does not close it. No public Chinese dataset measures fade-out between the zhongkao and the gaokao, so the system neither clearly passes nor clearly fails the equal-score test.

### 6.5 At equal scores and equal ability, richer pupils are always ahead

Among pupils with the same zhongkao score **and** the same starting ability, richer pupils are typically **36% more likely** to reach a selective place (S\* = 1.36; range 1.15–1.66). They are ahead in **all 732 settings**, and the smallest advantage in any setting is 3%. This is the most robust result in the study: it holds whatever the unknowns are. In the Revision 2.4 analysis of what drives this measure, the home contribution alone accounts for about 47% of its variation across settings.

The second gate is not neutral either. In the Revision 2.3 runs, removing senior-high tutoring, full-time preparation and the art and Hong Kong routes together cut the richer pupils' advantage at equal score and ability from 37% to 23%.

### 6.6 Tutoring

Switching off tutoring's learning effect, so that families still buy tutoring but it teaches nothing, typically narrows the gap by 2.4 points in the Revision 2.3 runs, about 9% of it (range −1.3 to +6.0). If richer families also buy more effective tutoring per hour, the share rises to about 16%. Because selective places are fixed, a richer pupil's tutoring gain displaces another pupil: the typical able poorer pupil loses 1.3 points of chance to other pupils' tutoring.

The model also suggests why Chinese observational studies often find no effect. In the synthetic data the true effect of senior-high tutoring is always positive, typically +0.064 SD. Yet a standard regression of gaokao scores on tutoring, controlling for zhongkao scores, typically estimates −0.010 and is zero or negative in 58% of settings. The reason is selection: in senior high, families buy tutoring partly because a child is slipping, and the regression mistakes "pupils who were slipping" for "pupils whom tutoring harmed."

### 6.7 Boarding, full-time preparation and one-to-one tutoring

Boarding narrows the gap slightly. If every academic pupil were a day pupil, the gap would typically be 2.1 points wider (Revision 2.3 runs). Among able local academic pupils in Revision 2.5, boarders and day pupils reach selective places at similar rates (71.7% and 72.4%), and the gap between poorer and richer boarders (56.6% against 82.4%) mirrors the overall gap.

Full-time private preparation, what Bray (2024) describes as time poached from school, involves 2.6% of the cohort in the model (4.3% of academic pupils). These pupils come overwhelmingly from the top: their mean wealth rank is the 93rd percentile, and 71% come from the wealthiest tenth of families. These figures largely reflect the model's assumptions about who can take this route.

Full-time one-to-one tutoring at about ¥100,000 a month, or ¥1.2 million a year, is affordable from income for essentially no family in the model: none of the 732 settings has a measurable share of families for whom it costs less than half their income. With household income calibrated to Guangzhou's official statistics, this is not surprising. It suggests that families who buy at that level are paying from wealth, not income, which the model does not represent. Guangdong had about 298,000 households with assets above ¥10 million in 2024 (Hurun Research Institute, 2025).

### 6.8 Kindergarten and other mechanisms from the literature

Revision 2.5 added a premium-kindergarten advantage for the wealthiest 8.74% of families and an access gap for the poorest 10%, with sizes bounded by Rao et al. (2025) and Wang et al. (2024). The effect on the results is small: able poorer pupils reach selective places at 56.2% with the kindergarten terms against 55.9% without, and the equal-score measures barely move. This follows from the evidence: the lasting effect of preschool quality at 15 is bounded between zero and 0.10 SD, and whatever survives then fades with other early advantages.

The model does not test the possibility that fee-charging kindergartens matter less through measured skill than through habits, confidence, language and networks, the cultural and social capital of Bourdieu's account (Bray, 2024, pp. 898–899). That is a hypothesis for further research, not a result.

Revision 2.4 tested four mechanisms suggested by published studies. A quality floor below which cheap tutoring teaches nothing (Loyalka & Zakharov, 2016) widened the gap slightly when defined by wealth. Defined by ability it had no effect at all, because in the model the zhongkao has already removed low achievers from the academic track before senior-high tutoring begins. Allowing boarding to benefit able poorer pupils only after a delay, as found in a French boarding-school lottery (Behaghel, de Chaisemartin & Gurgand, 2017), was the clearest effect: richer pupils' advantage at equal scores shrank by about 2 percentage points, in the same direction in 99.6% of settings. Adding non-cognitive skills, or letting skill at 15 make later teaching more productive (Cunha & Heckman, 2007; Heckman et al., 2026), produced effects too small to distinguish from cohort-to-cohort variation.

### 6.9 The 2021 tutoring restriction

The restriction on pre-zhongkao tutoring produces no effect that the model can distinguish from chance. Its typical effect on the gap is −0.24 points (range −3.0 to +2.3; Revision 2.3 runs). When 64 settings were each repeated on nine fresh cohorts, the sign of the effect changed between cohorts in 63 of them. This is a statement about the model: because pre-zhongkao tutoring is a small part of the gap, even a large cut in it changes little.

### 6.10 What drives the answers

A variance-based sensitivity analysis (Revision 2.4, 4,096 combinations) apportions the variation in each result across inputs. For the equal-score measure, the largest shares belong to how fast early advantages fade (about 23%), whether early skill compounds (17%), the home contribution (16%), examination-day luck (15%) and the neighbourhood gap in junior-teacher quality (13%). Policy levers such as the tutoring restriction rank well below these. The answer depends far more on how learning works between 15 and 18 than on any single policy.

### 6.11 Revision 2.5 against Revision 2.4

Calibrating income to official statistics and adding the kindergarten terms changed little. Settings kept rose from 708 to 732. Able poorer pupils' typical rate moved from 55.9% to 56.3%; richer pupils' from 82.6% to 82.7%. The equal-score measure moved from 1.054 to 1.047 and the equal-ability measure from 1.366 to 1.361. The results are stable to the two changes most likely to matter for affordability.

---

## 7. Discussion

### 7.1 Does the machinery find the signal?

Partly. At the gate where most attention falls, the academic–vocational divide, the model's machinery finds able local pupils almost without loss. The losses are higher up and earlier: at the elite tier of the zhongkao, and in the years before it. By the time an able poorer pupil sits the zhongkao, they are on average behind an equally able richer pupil, and the selective quota and score rules then translate that difference into a different school.

Whether the gaokao then corrects or compounds the difference depends on the unmeasured question of fade-out. Here the two poles of the literature meet a concrete test. If early advantages fade, as the US evidence on teacher effects suggests, the second gate partly undoes the first, which is broadly the signalling view's expectation. If early advantages lock in, it does not. Either way, among pupils with the same score and the same ability, the richer pupil is ahead in every setting. The model cannot make that disappear by choosing different values for its unknowns.

### 7.2 Tutoring is not the main story

The model gives tutoring a modest role in the gap: about a tenth of it, or more if richer families buy better tutoring. The larger sources are the home and the neighbourhood school. This is consistent with the small and contested effects in the Chinese tutoring literature, and it means that policies directed only at the tutoring market, like the 2021 restriction, have limited power to change who reaches selective universities. Tutoring may matter more for other reasons the model does not measure: the time it takes, the stress it brings and what families give up to pay for it.

### 7.3 Boundaries of the model

Three boundaries deserve emphasis. First, the model stops at university admission; it says nothing about wages or about what university adds. It therefore tests the sorting half of the signalling argument, not the productivity half. Second, the wealthiest families can leave the system altogether. Private international schools in Guangzhou offer AP, A-level and other foreign curricula leading outside the gaokao. The model has no exit route of this kind, so it understates how far the most advantaged families can buy their way around the gates. Third, in the stylised model only non-local pupils shut out by the cap may take private academic places, whereas in reality private schools hold about 22% of general senior-high places. A check in which any family able to pay may take a private place, using Guangzhou's 216 real campuses, changes the main results by less than 0.3 points.

### 7.4 What the model adds to the standard equations

The model was built from standard equations of the economics of education, taken from an inventory of 183 (Appendix B). Building it showed where several of them do not fit a selective, fixed-seat system. Where places are fixed and allocated by rank, a tutoring gain is partly a transfer from another pupil, so the usual achievement equation overstates its social value. Where families go on teaching at home while school advantages fade, a single depreciation rate understates how long family advantage lasts. Where schools sort pupils into ranked bands, peer effects attach to rank position rather than the class average. And where seats are capped by residence status and reserved for feeder schools, a simple capacity constraint misses who may fill them. Each of these is stated in Appendix B as a conditional claim: if the condition holds in Guangzhou, the standard equation misdescribes the system and the alternative should be used. Each condition can be checked with data.

### 7.5 Early sorting beyond skill

The kindergarten results invite a distinction. Premium kindergartens appear to buy little lasting test-score advantage, which matches both the Shanghai–Guizhou evidence and my own initial scepticism about early English instruction. But fee-charging kindergartens may sort children in other ways: by building habits, ease with adults, spoken confidence and the families' networks. In a city where a large share of foreign teachers employed by language-education companies work in kindergartens, this is a large and largely unstudied market. Whether it matters at 15 and 18 is an open question, and one the model could test if a measurement existed.

---

## 8. What the model is waiting for

The model is designed to take data. Five kinds of evidence would change its answers most.

**Longitudinal data on fade-out.** The China Family Panel Studies (CFPS) and the China Education Panel Survey (CEPS) follow children over several years. Access to CFPS has been applied for and is not yet granted. With it, the following inputs could be estimated rather than assumed:

| Input | What CFPS or CEPS could measure | Result it would move |
|---|---|---|
| `DECAY`, `HOME_FADE_RATIO` | how fast advantages from home, school and tutoring fade across adolescence, separately | the equal-score measure (fade is its largest driver) |
| `HOME` | the association of family resources with skill at 15, net of ability proxies | the equal-ability measure (about half its variation) |
| `DYN_COMP` | whether higher skill at one age predicts faster growth later | the equal-score measure |
| `PRE_SHARE`, `TERM_SHARE`, `HOL_SHARE`, `EFF_SLOPE` | tutoring participation and spending by family income | the tutoring share of the gap |
| `TAL_WEALTH`, `SEG` | how strongly ability proxies and neighbourhood follow wealth | the size of the gap before 15 |

Under the project's rules, no CFPS or CEPS microdata will be given to any AI system; estimation will be done by the author.

Neither survey covers the step from zhongkao to gaokao directly, holiday tutoring among boarders after 2021, or full-time preparation. **Linked zhongkao and gaokao records** held by schools or examination authorities would settle the central question directly.

**Examination reliability.** No test-retest study of the zhongkao or gaokao was found. The closest estimate is a person reliability of 0.67–0.73 for the 2014 gaokao mathematics paper (Jiang et al., 2019). A reliability estimate would fix `NOISE`, the fourth-largest driver of the equal-score measure.

**Teacher effects in Guangzhou.** The range used for the spread of teacher quality (0.15–0.45 SD) rests on US studies and Chinese estimates not yet verified against their sources.

**Counts.** Candidate numbers for the art-examination and Hong Kong, Macau and Taiwan routes are not published; only seat numbers are (Appendix A).

**Expert judgment.** Where no data exist, structured expert judgment can narrow a range. The inputs most worth an expert's view are the effectiveness of holiday tutoring by format; whether cheap tutoring has a quality floor; whether home, school and tutoring advantages fade at different rates; and how much boarding reduces weekday family influence.

---

## 9. Conclusion

Guangzhou's examination system is built to be impersonal, and at its most visible divide it largely is: in this model, able local pupils almost always reach academic senior high. But the machinery as a whole does not deliver able pupils from poorer and richer families to the same destinations. Most of the difference is in place by 15, it is expressed at the elite tier of the zhongkao, and among pupils with the same score and the same ability the richer pupil is ahead in every version of the model. Whether the system is fair at equal scores depends on whether early advantages fade or lock in, which no public Chinese data yet measure.

The model's value lies less in any single number than in what it makes visible. It joins evidence that is usually read separately—tutoring studies, school-effect studies, admissions rules, income statistics, early-childhood research—into one account whose every step can be inspected. It shows which conclusions the existing evidence already supports and which wait on particular measurements. And because the code, the inputs and their sources are public, anyone with better data can replace a guess with a measurement and run the model again.

---

## Notes

1. All results are from `run()` in `gz_v5.py` (commit 0b06fd4) under the Revision 2.5 design. Results labelled "Revision 2.3 runs" or "Revision 2.4" come from earlier designs whose headline gap differs from Revision 2.5 by less than half a percentage point.
2. "Lost to luck" uses a first-order definition: the selective cut-off is held at its realised value when the pupil's luck is removed.
3. The ability-based quality floor (Section 6.8) is retained in the code as a switch but does not affect any reported result.

---

## Appendix A. Every input to the model and where it comes from

**How to read this table.** Each row is one input to `run()` in `research/guangzhou-revision-1.6-home-input/gz_v5.py` (commit 0b06fd4, 362 lines; `run()` begins at line 100). Inputs are grouped by the step of the model in which they act.

- **Value** is what the main results use. A range "a–b" means each of the 20,480 settings draws the value uniformly from that range.
- **Source** gives the document and a locator. **Source reports** gives the number the source itself prints, so a reader can see the distance between the evidence and the model's range.
- **Status:**
  - *Rule*: an official Guangzhou, Guangdong or national rule or count;
  - *Official statistic*: a published statistical series, sometimes with stated arithmetic;
  - *Literature*: a published study that measures something close to the input, though rarely in Guangzhou;
  - *Informant*: teachers, tutors or the author's observation;
  - *Open guess*: no measurement exists; the range is wide on purpose;
  - *Design*: a modelling choice.
- **Fit** records whether keeping only the settings that match the three Guangzhou facts (Section 5) narrowed the range: *strong*, *some*, *no*, or — for fixed values.
- **Line** is where the input acts in the code.

"SD" is a standard deviation of skill or score. Rows marked † changed in Revision 2.5.

### A1. Cohort and families

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `n` | simulated pupils per setting | 40,000 (151,000 in checks) | Guangzhou Admissions Office, 2026 zhongkao application notice, gzzk.gz.gov.cn post_10844384, para. 3 | 149,479 candidates | Design (scaled) | — | 100 |
| `NONHUKOU` | share of cohort without Guangzhou hukou | 0.10–0.40 | same notice, para. 3 | 31,652 of 149,479 = 21.2% non-Guangzhou hukou; 29,451 (19.7%) eligible for public senior high | Open guess; official anchor now found | no | 108 |
| `NH_WEALTH` | lower mean log wealth of non-local families | −0.6 to 0 | none for this quantity. Guangzhou Statistical Yearbook 2024, table 8-5: 22.5% of surveyed urban households rent; renters are mostly non-hukou (pack §4.3) | — | Open guess | no | 109, 112 |
| `SEG` | how far family wealth follows the neighbourhood | 0.6 | none | — | Open guess | — | 109 |
| `MED_INCOME` † | median household income | ¥163,000/yr (2.4: ¥200,000) | Guangzhou Statistics Bureau, 2026 Q1–Q3 release; 2025 Statistical Communiqué (gz.gov.cn post_10804075); 7th Census household size | 2025 per-capita disposable income ¥80,591; 2.22 persons per household; household median ≈¥163,000 (author's derivation, `research/guangzhou-income/MODEL_CHECK.md`) | Official statistic + derivation | — | 110 |
| `INC_SIGMA` † | spread of log household income | 0.48–0.58 (2.4: 0.70) | Guangzhou Statistical Yearbook 2022, table 8-4 (2021 urban quintiles); Zhang, Huang & Lü (2012), *Urban Observation* 2012(2):147–153 | 2021 quintile means ¥37,850–¥127,548 (ratio 3.37); grouped-data Gini 0.26 (lower bound), 2011 survey Gini 0.3495; 2026 all-resident Gini ≈0.29, plausible 0.30–0.33 → lognormal σ 0.48–0.58 | Official statistic + derivation | no | 110 |
| `TAL_WEALTH` | link between starting ability and family wealth | 0–0.3 | none | — | Open guess | slight | 111 |
| `NH_TALENT` | whether non-local pupils' lower wealth also lowers ability | no | none | — | Design | — | 112 |
| `N_JUNIOR`, `JR_CLASSES` | junior schools; classes per school | 300; 6 | stylised | — | Design | — | 117–120 |

### A2. Skill at 15 and the zhongkao

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `HOME` | home contribution to skill at 15, SD per SD of wealth | 0–0.3 | none for Guangzhou; PISA 2018 B-S-J-Z (OECD, 2019, vol. II) bounds its effect through the fit | 12.6% of reading-score variance explained by socio-economic status | Open guess (largest driver of the equal-ability result) | barely | 146, 149, 261 |
| `TEACH_SD` | spread of junior-teacher quality | 0.15–0.45 SD | No single study gives this range. Nye, Konstantopoulos & Hedges (2004), *EEPA* 26(2); Rivkin, Hanushek & Kain (2005), *Econometrica* 73(2); Chinese value-added estimates 0.15–0.25 SD (secondary notes, not primary-verified) | US random-assignment and panel estimates, larger in mathematics | Literature-motivated; source for exact range not found | no | 122, 124 |
| `TEACH_ZONE` | better junior teachers in richer neighbourhoods | 0–0.25 | none | — | Open guess | no | 122 |
| `MINBAN_PEN` | weaker teaching in private junior schools attended by non-local pupils | 0–0.3 SD | none | — | Open guess | no | 124 |
| `KG_SHARE` † | share of children in fee-charging (non-inclusive) kindergartens | 0.0874 | Guangzhou Education Bureau, *2025 Statistical Bulletin of Education*, §1 para. 2 (jyj.gz.gov.cn post_10855964) | inclusive kindergartens hold 91.26% of 511,000 children; non-inclusive 8.74% (44,700). By institutions: 316 of 2,161 (14.6%) | Official statistic | — | 155 |
| `KG_EFF` † | premium-kindergarten advantage still present at 15 | 0–0.10 SD | Rao et al. (2025), *Int. J. Early Childhood*, abstract; Wang et al. (2024), *Children and Youth Services Review* 166:107956, abstract | Shanghai/Guizhou, n=697: preschool quality not associated with Grade 2 outcomes. Rural west China, n=1,285: global quality +0.11 SD on cognitive development (age 3–5) | Literature bounds; persistence to 15 is an open guess | no | 153, 155 |
| `KG_ACC_SHARE` † | poorest share without a quality preschool | 0.10 | none | — | Open guess | — | 155 |
| `KG_ACC_GAP` † | skill those families lose by 15 | 0–0.05 SD | Wang et al. (2024) | quality gains larger for disadvantaged children (no separate size reported) | Open guess | no | 153, 155 |
| `PRE_SHARE` | share who would buy pre-zhongkao tutoring with no restriction | 0.2–0.6 | Wei (2024), *ECNU Review of Education* 7(3) (CIEFR household surveys) | national participation 36.1% in 2017 | Literature + informant | some | 127 |
| `BAN_RED` | cut in pre-zhongkao tutoring from the 2021 restriction | 0–0.6 | policy: General Offices (2021). Effect: Wei (2026), CIEFR | national participation 13.5% in 2023 and 20.1% in 2025 | Rule (existence); size open guess | no | 126 |
| `BAN_GRAD` | poorer families comply more | 0–1 | Liu et al. (2024); Liu & Bray (2025); Yang (2026) | evidence on how families kept buying tutoring after 2021; no compliance gradient estimated | Literature-motivated guess | no | 126, 129 |
| `PRE_EFF` | zhongkao gain from tutoring | 0–0.15 SD | Zhang & Xie (2016); Zhang, L. (2024) meta-analysis of 21 Chinese studies; Zhang, An & Chen (2025) | small, null or negative in Chinese observational studies; Nickow et al. (2024): 0.29 SD for structured programmes, 89 RCTs | Literature | no | 151 |
| `TUT_TAL_SLOPE` | tutoring helps abler pupils more | 0–1 | Loyalka & Zakharov (2016), *IJED* 49 | in Russia, gains for high achievers | Literature-motivated guess | no | 115 |
| `EFF_SLOPE` | richer families buy more effective tutoring | 0 (0.5, 0.75 in checks) | Wei (2026) | 3.2× spending gap, top vs bottom income group | Literature-motivated | — | 142 |
| `NOISE` | exam-day luck | 0.25–0.5 SD | Jiang et al. (2019), *J. Applied Educational and Policy Research* 4(1) | gaokao 2014 mathematics, Rasch person reliability 0.67–0.73; no test-retest study found | Open guess | no | 149, 159, 265, 335 |

### A3. First gate: senior-high admission

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `ACAD` | share of cohort given a public academic place | 0.45–0.70 | Guangzhou 2026 plan, *Nanfang Daily* via gz.gov.cn post_10844890; author's school inventory `phase3/schools_2026.csv` | 101,720 general senior-high places, of which public 77,242 (75.9%) and private 22,509 (22.1%); public = 47.4% of the 151,000 cohort, all = 67.4% | Rule (range wider than rule; 216-campus check uses the real plans) | no | 162, 203 |
| `QUOTA` | cap on public places for non-local pupils | 0.08–0.20 | 2026 application-scope table, item 4 (via xkb.com.cn 495176); Guangzhou Education Bureau, 2027–2029 zhongkao reform (gz.gov.cn post_10298282) | 8–18% of each school's plan (2026); 8–20% from 2027 | Rule | no | 163, 173, 199 |
| `PRIVATE_COST` | yearly cost of a private academic place | ¥75,000 | *New Express*, 19 May 2026, p. A16, citing the 2026 guide | ¥19,800–¥26,800 per semester at schools that cut fees; general classes ¥22,000–¥50,000; international ¥49,000–¥164,000 | Informant/secondary; model value high for 2026 | — | 167, 175 |
| `AFFORD` | share of income a family will pay for a private place | 0.40 | none | — | Open guess | — | 167, 175 |
| `ELITE` | share of cohort in elite senior highs | 0.10 | 2026 plan (gz.gov.cn post_10844890) | provincial- and city-run senior highs: 14,260 places = 14.0% of plan, 9.5% of candidates. "Model" (示范性) schools: ≈54% of plan, which is not what the model means | Rule-anchored definition | — | 184, 203 |
| `ZHIBIAO` | share of elite places reserved for junior-school quotas | 0.30–0.60 | Admissions Office notice on 2026 quota allocation (gz.gov.cn post_10788681); lottery results (gzzk.gz.gov.cn post_10809606) | at least 50% of plans at applicable schools; 31,858 quota places = 31.3% of the total plan | Rule | no | 185 |
| `ZB_FLOOR` | minimum score for a quota place | top 20–40% | same notice | a floor is required; its level is set locally | Rule (level guessed) | no | 186 |
| `N_HS`, `HS_CLASS` | public senior highs; class size | 60; 50 | stylised; 216-campus check uses the real plans | — | Design | — | 190–222 |
| `SCHOOL_VA` | value added by a regular senior high (elite: double) | 0–0.5 SD | Park et al. (2015); Dee & Lan (2015) | 0–0.20 SD | Literature (widened) | no | 225 |
| `TOP_BAND` | share of each school in the top class band | 1/8 | none | — | Open guess | — | 233 |
| `TOP_TEACH`, `PEER` | teaching and peer premium of the top band | 0.1–0.35 each | Wu et al. (2019), *China Economic Review* 55 | magnet classes +0.435 SD; about 29% teacher, 71% peer | Literature | no | 247–278 |

### A4. Senior high

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `DECAY` | share of the teacher and tutoring head start that fades by senior high | 0–0.9 | Jacob, Lefgren & Sims (2010), *JHR* 45(4):915–943, abstract; NBER w14065 | three-quarters or more of teacher-induced learning fades within one year; one-year persistence about one-fifth (US) | Literature at one end; no Chinese estimate | no | 145, 262, 335 |
| `HOME_FADE_RATIO` | home advantage fades at this fraction of `DECAY` | 0–1 | none | — | Open guess | no | 145 (via `DECAY_HOME`) |
| `HOME_HS` | continuing home help for day pupils | 0–1 | none | — | Open guess | no | 261 |
| `BOARD_HOME` | boarders' weekday home help relative to day pupils | 0–0.5 | none | — | Open guess | no | 261 |
| `BOARD_SHARE` | share of academic pupils who board | 0.846 | author's inventory from the 2026 guide (`phase3/schools_2026.csv`) | public 62,167 beds / 73,515 places; official totals 90,737 beds / 101,720 places (0.892) | Rule (beds, not occupancy) | — | 252 |
| `GROW` | senior-high learning | 0.25–0.75 | none | — | Open guess | no | 262 |
| `DYN_COMP` | whether skill at 15 drives later growth | 0–1 | Cunha & Heckman (2007); Heckman, Tian, Zhang & Zhou (2026), NBER w34833 | theory of self-productivity and complementarity; no estimate for ages 15–18 in China | Open guess | no | 254, 258 |
| `N_WEIGHT` | learning from non-cognitive habits | 0 (0–0.2 in Revision 2.4 arm) | none | — | Open guess | — | 262 |
| `HS_TEACH_SD` | spread of senior-high teachers | = `TEACH_SD` | — | — | Design | — | 247 |

### A5. Re-sorting and senior-high tutoring

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `REBAND`, `REBAND_PERF` | senior-2 classes re-sorted; weight on recent results | on; 0–0.5 | author and colleagues | classes are re-sorted | Informant | no | 271 |
| `TERM_SHARE` | term-time tutoring among boarders (day pupils ×3) | 0.02–0.15 | author and tutor informant | boarders report little weekday tutoring | Informant | some | 285–291 |
| `HOL_SHARE` | holiday tutoring | 0.05–0.60 | Wei (2024) | 39.6% participation in first-tier-city senior high before 2021 (used as a ceiling) | Literature | strong (spread −63%) | 294, 309 |
| `INSURE` | families buy more when a child slips below the family's position | 0–2 | tutor informant; Liu & Bray (2025) on parental heuristics | — | Informant | no | 293–294 |
| `RHO_DEMAND` | families buy more when classmates do | 0–1 | Bray (2024) "educational arms race", p. 898 (concept) | — | Open guess | some | 307–309 |
| `POST_EFF` | gaokao gain per term or holiday of tutoring | 0–0.10 SD | Zhang, L. (2024); Nickow et al. (2024) | Chinese average near zero; structured programmes 0.29 SD | Literature | no | 338 |
| `FT_SHARE` | share in full-time private preparation | 0–0.05 | practitioner informant | about 5% (denominator unclear) | Informant | no | 314–315 |
| `FT_COST` | yearly cost of full-time preparation | ¥140,000 | informants | ¥60,000–80,000 per semester; one-to-one about ¥100,000 per month | Informant | — | 312 |
| `FT_EFF` | gain or loss from full-time preparation | −0.2 to +0.3 SD | none | — | Open guess | no | 341 |

### A6. Second gate

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `ART_SHARE`, `ART_BONUS` | art-exam route; its score advantage | 0–0.06; 0.3–1.2 SD | 2026 plan (gz.gov.cn mpost_4879108) | 1,222 foreign-language/art places + 1,741 art-specialty places ≈2.9% of plan (seats, not candidates; no candidate count found) | Informant; seat anchor | no | 351–355 |
| `HK_SHARE`, `HK_BONUS` | Hong Kong/Macau/Taiwan joint-exam route; its advantage | 0–0.02; 0.5–1.5 SD | 2026 plan | 720 places in Hong Kong/Macau children's classes; no candidate count found | Informant | no | 347–355 |
| Selective places | the target of the fairness test | top 10% of the cohort | definition | — | Design | — | 357 |

### A7. Switches tested but off in the main results

| Input | Plain meaning | Range tested | Source | Status |
|---|---|---|---|---|
| `QF_CUT`, `QF_BASIS` | cheapest tutoring teaches nothing (by wealth or by ability) | 0–0.4 | Loyalka & Zakharov (2016) | Revision 2.4 arm |
| `BOARD_LAG` | boarding gains appear late, for able poorer pupils | 0–0.15 SD | Behaghel, de Chaisemartin & Gurgand (2017), *AEJ: Applied* 9(1) | Revision 2.4 arm |
| `COMP_INV` | skill at 15 makes senior-high teaching and tutoring more productive | as drawn | Cunha & Heckman (2007); Heckman et al. (2026) | Revision 2.4 arm |
| `BLOCK_ABOVE`, `ELITE_BUY`, `ZONE_ADMIT` | policy levers for other systems | off | — | Design |

### A8. Fit targets (what the 20,480 settings are tested against)

| Target | Window | Source and locator | Source reports |
|---|---|---|---|
| Pre-zhongkao tutoring participation | 15–30% | Liu et al. (2024), *SAGE Open* 14(2); Wei (2026) | 19.75% at one Guangzhou school; 20.1% nationally in 2025 |
| Senior-high tutoring participation | 20–40% | Wei (2024) | 39.6% in first-tier-city senior highs (ceiling) |
| Share of zhongkao-score variance explained by wealth | 8–17% | OECD (2019), PISA 2018 Results vol. II | 12.6% for Beijing-Shanghai-Jiangsu-Zhejiang |

### Summary of status (main-text inputs that are swept or fixed)

- **Rule or official statistic (9):** `n`, `MED_INCOME`, `INC_SIGMA`, `KG_SHARE`, `ACAD`, `QUOTA`, `ELITE`, `ZHIBIAO`, `BOARD_SHARE`.
- **Literature (12):** `TEACH_SD`, `KG_EFF`, `PRE_SHARE`, `PRE_EFF`, `TUT_TAL_SLOPE`, `EFF_SLOPE`, `SCHOOL_VA`, `TOP_TEACH`, `PEER`, `HOL_SHARE`, `POST_EFF`, `DECAY` (one end only).
- **Informant (8):** `PRIVATE_COST`, `REBAND_PERF`, `TERM_SHARE`, `INSURE`, `FT_SHARE`, `FT_COST`, `ART_*`, `HK_*`.
- **Open guess (the rest):** including four of the five that matter most for the results (home advantage, compounding, exam-day luck, the neighbourhood teacher gap). The fifth, fade-out, is now anchored at one end.

---

## Appendix B. The model against the standard equations

### B1. How the inventory was used

To see what the model includes and omits, I mapped it against an inventory of 183 equations from the economics of education, education and development, and shadow education (compiled 24 November 2026; `education-equation-inventory-20261124.txt`). Each equation was put in one of four classes:

- **A:** the model implements the equation or a direct special case of it (26 equations).
- **B:** the equation can be produced or tested on the model's synthetic pupils (68).
- **C:** the equation should describe this system but is not yet in the model (11).
- **D:** the equation does not apply to a model that ends at university admission, mostly because there are no wages, prices or growth (78).

The inventory was used as a parts list. Equations from it were taken into the model where they fit (class A), usually in a simpler form: production is additive and linear, tutoring's gain is constant apart from an ability multiplier, and peer effects are a premium for belonging to the top class band. Table B4 lists all 183.

### B2. Where the standard equation is wrong for this system

The more interesting question is the reverse. Are there places where a standard equation does not fit a system like Guangzhou's, and a different one is needed? Each case below has the same form: *if* a condition holds in the real system, *then* the standard equation misdescribes it, and the model uses the alternative. Each condition can be checked against data. Numbers are from the Revision 2.3 fitted runs (735 settings) unless stated.

**1. Achievement with tutoring (inventory 71, 73, 74) → fixed-seat rank allocation.**
Standard: *A_i = α + βT_i + X_i′γ + ε_i*, with tutoring raising achievement and achievement determining the outcome.
Alternative: *uni_i = 1{gk_i ≥ gk_(k)}*, with *Σ uni_i = k* fixed.
If the number of selective places is fixed and allocated by rank, any score gain, from tutoring or anything else, moves one pupil up and another down. The standard equation then measures a private gain that is partly a transfer. In the model, tutoring accounts for about 9% of the rich–poor gap, and the typical able poorer pupil loses 1.3 points of chance to others' tutoring.
*Check:* whether the number of places at a given tier changes when scores rise (a fixed quota implies it does not).

**2. Human capital with one depreciation rate (inventory 20) → separate fade rates by source.**
Standard: *H_{t+1} = (1−δ)H_t + I_t*.
Alternative: *S^16 = τ + g[(1−ω)τ + ωz^15] + (1−δ)H^o + (1−δ_h)H^h + c_i*, where school and tutoring advantages *H^o* fade at δ and home advantage *H^h* fades at its own rate δ_h.
If families go on teaching at home while school and early-tutoring advantages fade, a single rate understates how long family advantage lasts. In the model, where home advantage fades more slowly, the equal-score ratio rises by a median 0.025 and the gap widens by about 1.2 points (S rises in 94.2% of settings).
*Check:* panel data that separate home, school and tutoring inputs (CFPS, CEPS).

**3. Continuing home input (no standard form) → boarding-limited home input.**
Alternative: *c_i = ψ δ_h H^h_i [d_i β_B + (1−d_i)]*, where *d_i* marks a boarder and β_B is boarders' share of weekday home input.
If most pupils board, family help in senior high is limited by time at home, so it should depend on boarding status.
*Check:* time-use or homework-help data by boarding status.

**4. Linear-in-means peer effects (inventory 36) → a premium for rank position.**
Standard: *A_i = α + βX_i + γĀ_{−i} + ε_i*.
Alternative: a premium *½(Δ_T + Δ_P)·1{i ∈ top band}* applied in each senior-high stage, with bands re-formed in senior 2.
If schools group pupils into ranked bands and re-sort them, the benefit comes from membership of the top band, a rank position, not from the class average.
*Check:* regression discontinuity at band cut-offs within schools (inventory 151).

**5. Seat capacity (inventory 179) → hukou-capped allocation with quota places.**
Standard: *Σ_i x_is ≤ Capacity_s*.
Alternative: a non-local pupil may take a seat only while non-local admissions are below *⌊χN_s⌋*, and quota seats *K_j ∝ |E ∩ j|* are assigned to junior school *j* by its number of eligible pupils.
If eligibility depends on residence status and seats are assigned to feeder schools, who may fill a seat matters as much as how many seats exist.
*Check:* the official cap and quota notices (Appendix A, `QUOTA`, `ZHIBIAO`).

**6. Logit tutoring participation (inventory 58) → demand from position, peers and time.**
Standard: *P(D_i = 1 | X_i) = Λ(X_i′β)*.
Alternative: *p_i = clip[p̃_i(1 + λ_d p̄_c/κ_i)]*, with *p̃_i* rising when the family's wealth rank exceeds the child's skill rank ("fear of falling") and with boarding cutting term-time demand.
If families buy tutoring to protect their child's position in a rank contest, demand depends on the gap between family position and child position and on classmates' purchases, not only on family characteristics.
*Check:* tutoring purchase by the gap between family income rank and the child's class rank.

**7. Socioeconomic achievement gap (inventory 129) → ratios at equal score and equal ability.**
Standard: *Gap = E(A | high) − E(A | low)*.
Alternative: rich-to-poor admission ratios at equal score (S), equal score and ability (S\*), and equal ability (T).
A raw gap mixes differences in ability, earlier advantage and later treatment. The model's three ratios separate them: medians 1.05, 1.37 and 1.73 in Revision 2.3 (1.047, 1.361 and 1.727 in Revision 2.5).
*Check:* the ratios can be computed from any linked zhongkao–gaokao records.

**8. Concentration index (inventory 131) → excess concentration over a merit benchmark.**
Standard: *C = 2 Cov(y_i, R_i) / ȳ*.
Alternative: *C(y) − C(y^merit)*, where *y^merit* allocates places by ability alone.
Because ability and wealth are linked, some concentration of selective places among richer families is expected even in a perfectly meritocratic system. Subtracting the merit benchmark isolates the rest: in the model, the index is 0.32 at the university gate against a benchmark of 0.16, an excess of 0.16, positive in all 735 settings.
*Check:* needs an ability measure independent of the examinations.

**9. A condition for fairness at equal score (derived).**
In the linear, normal version of the model solved exactly (Section 4.4), richer pupils are ahead at equal zhongkao score when
*(1−δ) + γ(1−λ) > (1+g)λ*,
where δ is fade, γ compounding, *g* senior-high growth and λ the reliability of the zhongkao (the share of score variance due to ability), with no link between ability and wealth (`ANALYTIC.md`). One consequence is striking: if the zhongkao measured ability perfectly (λ = 1), the condition could never hold, and poorer pupils would always be level or ahead at equal scores. Unfairness at equal scores therefore needs a noisy examination together with advantages that survive or compound. A positive link between ability and wealth pushes the result towards richer pupils. The condition says which unmeasured inputs decide the sign of the equal-score result, and that at equal score and equal ability richer pupils are ahead whenever any head start survives or compounds. This is the analytic counterpart of Sections 6.4 and 6.5.
*Check:* each term is a target for the panel data in Section 8.

### B3. Equations that should be added (class C)

| Rank | # | Equation | Why it matters |
|---|---|---|---|
| 1 | 178 | Endogenous residential sorting | Neighbourhood wealth is fixed in the model; if families move to zones with good quota yields, quotas equalise less than the model suggests |
| 2 | 81 | Contest-success admission | Would make demand depend on closeness to the cut-off and produce an arms race |
| 3 | 82 | Tutoring choice valued by admission stakes | Would link take-up to the value of an elite place |
| 4 | 31 | Complementarity of tutoring with schooling | Tutoring gains rise with ability in the model but not with school quality |
| 5 | 30 | CES school–tutoring production | Diminishing returns matter where take-up is high |
| 6 | 80 | Tutoring productivity by school quality | Tutoring at a weak school compared with a strong one |
| 7 | 40 | Dynamic complementarity | Revision 2.3 adds a reduced form (`DYN_COMP`); the return to later inputs does not yet depend on early skill |
| 8 | 83 | Tutoring market equilibrium | Prices and supply are fixed; a restriction that changes price changes who can buy |
| 9 | 13 | Lifetime earnings value of admission | Needed to turn admission gaps into welfare losses |
| 10 | 28 | Cobb-Douglas production | Robustness to the additive form |
| 11 | 171 | Endogenous hukou or migration status | Non-local status is fixed in the model |

### B4. The full inventory

Class A and C assignments and the counts per section are from the published mapping (technical paper, Appendix B). That mapping gave only counts for classes B and D; the B/D split within mixed sections below was reconstructed for this appendix to match those counts (`paper/inventory_table.py`). [CHECK: B/D split]

| # | Equation (inventory purpose) | Class |
|---|---|---|
| **1–10** | **Access and measurement** (A 1, B 4, C 0, D 5) | |
| 1 | Gross enrollment ratio | D |
| 2 | Net enrollment rate | D |
| 3 | School attendance rate | D |
| 4 | Cohort completion rate | B |
| 5 | Grade transition rate | B |
| 6 | Dropout rate from promotion and repetition rates | B |
| 7 | Pupil-teacher ratio | B |
| 8 | Public expenditure per student | D |
| 9 | Gender parity index for an indicator | D |
| 10 | Standardized learning achievement | A |
| **11–25** | **Household investment** (A 6, B 2, C 1, D 6) | |
| 11 | Household utility from consumption, human capital, and leisure | D |
| 12 | Household education budget constraint | A |
| 13 | Optimal schooling investment | C |
| 14 | Marginal benefit equals marginal cost | D |
| 15 | Net present value of education | D |
| 16 | Internal rate of return | D |
| 17 | Present value of educational benefits | D |
| 18 | Full economic cost of education | D |
| 19 | Becker-Lewis child quantity-quality model | A |
| 20 | Human capital accumulation | A |
| 21 | Allocation of time across schooling, tutoring, work, leisure | A |
| 22 | Binary schooling participation decision | B |
| 23 | Multinomial school-choice model | A |
| 24 | Household borrowing constraint | A |
| 25 | Optimal private education choice under an interior solution | B |
| **26–41** | **Production** (A 9, B 2, C 4, D 1) | |
| 26 | General education production function | A |
| 27 | Cumulative family and school inputs | A |
| 28 | Cobb-Douglas educational production | C |
| 29 | Marginal productivity of tutoring | A |
| 30 | CES production function | C |
| 31 | Complementarity between schooling and tutoring | C |
| 32 | Achievement value-added specification | B |
| 33 | Lagged achievement model | A |
| 34 | Teacher fixed-effect model | A |
| 35 | School fixed-effect model | A |
| 36 | Peer achievement effects | A |
| 37 | Class-size achievement relationship | D |
| 38 | Dynamic technology of skill formation | A |
| 39 | Self-productivity of accumulated skills | A |
| 40 | Dynamic complementarity of early skills and later investment | C |
| 41 | Empirical school-tutoring interaction | B |
| **42–56** | **Returns and wages** (A 0, B 0, C 0, D 15) | |
| 42 | Classic Mincer earnings function | D |
| 43 | Exact percentage earnings difference for one additional year of schooling in a log-linear model | D |
| 44 | Marginal return to experience | D |
| 45 | Returns by educational qualification | D |
| 46 | Approximate annualized earnings premium between education levels | D |
| 47 | Average observed tertiary wage premium | D |
| 48 | Sheepskin or credential effect | D |
| 49 | Association between tutoring and adult earnings | D |
| 50 | Separate effects of schooling quantity and quality | D |
| 51 | Wage equation with Heckman selection correction | D |
| 52 | Employment probability model | D |
| 53 | Required schooling, overeducation, undereducation | D |
| 54 | Expected present value of lifetime earnings | D |
| 55 | Gender differences in schooling premiums | D |
| 56 | Returns to education across conditional wage quantiles | D |
| **57–86** | **Shadow education** (A 6, B 17, C 4, D 3) | |
| 57 | Whether a student receives tutoring | A |
| 58 | Logit model of tutoring participation | B |
| 59 | Probit tutoring participation model | B |
| 60 | Tutoring intensity among participants | B |
| 61 | Two-part or hurdle model expectation | B |
| 62 | Tobit model for censored tutoring expenditure | B |
| 63 | Double-hurdle participation and spending model | B |
| 64 | Tutoring expenditure share of household income | B |
| 65 | Conditional tutoring Engel curve | B |
| 66 | Income elasticity of tutoring expenditure | B |
| 67 | Own-price elasticity of tutoring demand | D |
| 68 | Cross-price elasticity between tutoring and schooling | B |
| 69 | Tutoring share of household education spending | B |
| 70 | Joint household schooling and tutoring budget constraint | A |
| 71 | Tutoring within the education production function | A |
| 72 | Empirical tutoring-schooling interaction | B |
| 73 | Positive marginal productivity of tutoring | A |
| 74 | Baseline tutoring-achievement regression | B |
| 75 | Nonlinear tutoring dose-response model | A |
| 76 | Heterogeneous tutoring associations by socioeconomic status | B |
| 77 | First stage for instrumented tutoring | B |
| 78 | Second stage for the effect of tutoring | B |
| 79 | Peer effects in private tutoring demand | A |
| 80 | Tutoring productivity conditional on school quality | C |
| 81 | Contest-success model of competitive educational effort | C |
| 82 | Household tutoring choice in an admissions contest | C |
| 83 | Equilibrium in a private tutoring market | C |
| 84 | Private tutoring provider profit | D |
| 85 | Consumer tutoring price under an ad valorem tax | D |
| 86 | Reduced-form association between tutoring regulation and achievement | B |
| **87–105** | **Growth and development** (A 0, B 0, C 0, D 19) | |
| 87 | Basic Solow production function | D |
| 88 | Human-capital-augmented Solow model | D |
| 89 | Output per effective worker | D |
| 90 | Physical capital accumulation | D |
| 91 | Human capital accumulation in the augmented Solow model | D |
| 92 | Augmented Solow steady-state income regression | D |
| 93 | Lucas human capital accumulation, linear case | D |
| 94 | Lucas production with an illustrative human-capital externality | D |
| 95 | Nelson-Phelps-style technological catch-up | D |
| 96 | Relative distance from the technological frontier | D |
| 97 | Schooling quantity and economic growth | D |
| 98 | Cognitive skills and economic growth | D |
| 99 | Conditional convergence regression | D |
| 100 | Mapping schooling into efficiency units of human capital | D |
| 101 | Aggregation of workers' effective human capital | D |
| 102 | Output elasticity of human capital | D |
| 103 | Growth accounting / aggregate production regression | D |
| 104 | Total factor productivity, with \(H\) defined as a labor-efficiency index | D |
| 105 | Panel regression linking changes in education and development | D |
| **106–122** | **Finance and cost-benefit** (A 1, B 5, C 0, D 11) | |
| 106 | Education spending as a percentage of GDP | D |
| 107 | Education share of government expenditure | D |
| 108 | Average public unit cost per student | B |
| 109 | Inflation-adjusted education spending | D |
| 110 | School expenditure by input category | D |
| 111 | Incremental cost-effectiveness ratio | D |
| 112 | Social net present value of education | D |
| 113 | Benefit-cost ratio | D |
| 114 | Total net educational benefits | D |
| 115 | Net present fiscal returns to education | D |
| 116 | Public education benefit incidence by income group | B |
| 117 | Concentration index of educational subsidies | B |
| 118 | Effective tuition price after a voucher | B |
| 119 | Net public subsidy per beneficiary | A |
| 120 | CES aggregation of public and private educational inputs | D |
| 121 | Per-pupil funding formula with weighted student needs | B |
| 122 | Socially efficient education investment | D |
| **123–137** | **Inequality and mobility** (A 0, B 15, C 0, D 0) | |
| 123 | Gini coefficient of an educational resource or outcome | B |
| 124 | Theil inequality index | B |
| 125 | Within-group and between-group Theil decomposition | B |
| 126 | Variance in years of schooling | B |
| 127 | Mean educational attainment | B |
| 128 | 90th-to-10th percentile learning gap | B |
| 129 | Socioeconomic achievement gap | B |
| 130 | Inequality in tutoring participation | B |
| 131 | Income-related concentration of tutoring | B |
| 132 | Intergenerational income elasticity | B |
| 133 | Intergenerational rank-rank mobility | B |
| 134 | Intergenerational mobility transition matrix | B |
| 135 | Twofold Oaxaca-Blinder decomposition | B |
| 136 | Tutoring and socioeconomic achievement gaps | B |
| 137 | Unconditional quantile treatment effect | B |
| **138–167** | **Econometrics** (A 1, B 22, C 0, D 7) | |
| 138 | Ordinary least squares specification | B |
| 139 | Unit fixed effects | B |
| 140 | Two-way fixed effects | B |
| 141 | Two-group, two-period difference-in-differences | B |
| 142 | Conventional event-study regression | D |
| 143 | Group-time average treatment effect | D |
| 144 | Triple-difference estimator | B |
| 145 | Average treatment effect | A |
| 146 | Average treatment effect on treated students | B |
| 147 | Intention-to-treat effect under random assignment | B |
| 148 | Wald instrumental-variables estimand | B |
| 149 | First-stage instrumental-variable regression | B |
| 150 | Second-stage regression | B |
| 151 | Sharp regression discontinuity | B |
| 152 | Fuzzy regression discontinuity | B |
| 153 | Local linear discontinuity specification | B |
| 154 | Randomized treatment assignment estimator | B |
| 155 | Propensity score | B |
| 156 | Inverse-probability weighting | B |
| 157 | Nearest-neighbor matched treatment effect | B |
| 158 | Conditional quantile regression | B |
| 159 | Multilevel student-school model | B |
| 160 | Cluster-robust OLS variance estimator | D |
| 161 | Ordered logit model | D |
| 162 | Poisson conditional mean model | D |
| 163 | NB2 negative-binomial variance specification | D |
| 164 | Synthetic control counterfactual | D |
| 165 | Linear control-function endogeneity correction | B |
| 166 | Mediation first-stage specification | B |
| 167 | Mediation outcome specification | B |
| **168–183** | **Additional** (A 2, B 1, C 2, D 11) | |
| 168 | Learning-adjusted years of schooling, using the World Bank HLS benchmark | D |
| 169 | Learning poverty from schooling and learning deprivation | D |
| 170 | Human-capital gap between populations | B |
| 171 | Education and migration probability | C |
| 172 | Human capital accounting with migration | D |
| 173 | Education and fertility relationship | D |
| 174 | Education and health outcomes | D |
| 175 | Teacher labor supply and attrition | D |
| 176 | Teacher incentive and effort model | D |
| 177 | Optimal teacher effort in the incentive model | D |
| 178 | Household utility from a school-choice option | C |
| 179 | School seat allocation constraint | A |
| 180 | Educational technology and achievement | D |
| 181 | Intergenerational human capital transmission | A |
| 182 | Marginal external productivity spillover from education | D |
| 183 | Social welfare objective with distributional weights | D |

The model's own equations, numbered M1–M24 with the code that runs each, are on the project's math page (treymodels.github.io/atlas-of-education/guangzhou-explorer/math.html). The equation numbers N1–N17 in the technical paper refer to an earlier version of the file; Appendix A gives current code lines for commit 0b06fd4.

---

## Appendix C. Data and code availability

- Repository: github.com/TreyModels/atlas-of-education, branch `claude/guangzhou-2.4-spec-switches`.
- Model: `research/guangzhou-revision-1.6-home-input/gz_v5.py`.
- Revision 2.5 design and run: `research/guangzhou-revision-2.5/` (`rev25_sweep.py`, `run/rev25_results.csv`, `run/summary_rev25.json`, `run/sorting_losses_rev25_summary.json`, `run/RUN_MANIFEST.md`, checksums).
- Numbers in Sections 6.4–6.5 not in those files: `paper/paper_numbers_rev25.json`, produced by `paper/paper_numbers_rev25.py`.
- Earlier results cited: Revision 2.3 (`summary_fit4.json`, `paper_numbers.json`, `naive_vs_true_summary.json`, `identification_stats.json`); Revision 2.4 (`summary_spec.json`, `sobol_summary.json`); real-campus check (`phase3/summary_legacy.json`).
- Income evidence: `research/guangzhou-income/`. Source verification: `research/guangzhou-revision-2.5/part_c/PART_C_SEARCH.md`.
- To rerun: the commands in `research/guangzhou-revision-2.5/README.md`. The full design runs in under seven minutes on 22 processor cores.

---

## References

Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2009). Strategy-proofness versus efficiency in matching with indifferences: Redesigning the NYC high school match. *American Economic Review, 99*(5), 1954–1978.

Behaghel, L., de Chaisemartin, C., & Gurgand, M. (2017). Ready for boarding? The effects of a boarding school for disadvantaged students. *American Economic Journal: Applied Economics, 9*(1), 140–164. https://doi.org/10.1257/app.20150090

Bray, M. (1999). *The shadow education system: Private tutoring and its implications for planners.* UNESCO International Institute for Educational Planning. [CHECK]

Bray, M. (2024). Timescapes of shadow education: Patterns and forces in the temporal features of private supplementary tutoring. *Globalisation, Societies and Education, 22*(5), 890–903. https://doi.org/10.1080/14767724.2022.2143330

Bray, M., Kobakhidze, M. N., Liu, J., & Zhang, W. (2016). The internal dynamics of privatised public education: Fee-charging supplementary tutoring provided by teachers in Cambodia. *International Journal of Educational Development, 49*, 291–299. https://doi.org/10.1016/j.ijedudev.2016.04.003

Brehm, W. C., & Silova, I. (2014). Hidden privatization of public education in Cambodia: Equity implications of private tutoring. *Journal for Educational Research Online, 6*(1), 94–116.

Caplan, B. (2018). *The case against education: Why the education system is a waste of time and money.* Princeton University Press.

Cunha, F., & Heckman, J. J. (2007). The technology of skill formation. *American Economic Review, 97*(2), 31–47. https://doi.org/10.1257/aer.97.2.31

Dee, T., & Lan, X. (2015). The achievement and course-taking effects of magnet schools: Regression-discontinuity evidence from urban China. *Economics of Education Review, 47*, 128–142.

Feenberg, D., & Coutts, E. (1993). An introduction to the TAXSIM model. *Journal of Policy Analysis and Management, 12*(1), 189–194. https://doi.org/10.2307/3325474

General Office of the CPC Central Committee & General Office of the State Council. (2021). *Opinions on further reducing the burden of homework and off-campus training for students in compulsory education* [关于进一步减轻义务教育阶段学生作业负担和校外培训负担的意见].

Guangzhou Admissions Office. (2026a). *2026年广州市中考志愿填报准时结束* [2026 zhongkao applications closed on time]. https://gzzk.gz.gov.cn/gkmlpt/content/10/10844/post_10844384.html

Guangzhou Admissions Office. (2026b). *关于做好2026年普通高中名额分配招生工作的通知* [Notice on 2026 quota allocation]. https://www.gz.gov.cn/xw/tzgg/content/mpost_10788681.html

Guangzhou Admissions Office. (2026c). *2026年广州市高中阶段学校招生考生报考范围一览表* [2026 application scope table], item 4. [CHECK: official URL; currently via xkb.com.cn/articleDetail/495176]

Guangzhou Education Bureau. (2024). *2027年—2029年广州中考新政* [Zhongkao reform 2027–2029]. https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10298282.html

Guangzhou Education Bureau. (2026). *2025年广州市教育事业发展统计公报* [2025 statistical bulletin of education]. https://jyj.gz.gov.cn/gk/sjtj/content/post_10855964.html

Guangzhou Statistics Bureau. (various years). *Guangzhou statistical yearbook* (2022 table 8-4; 2024 table 8-5; 2025 tables 8-1 to 8-9). https://tjj.gz.gov.cn/

Heckman, J. J., Tian, H., Zhang, Z., & Zhou, J. (2026). *Dynamic complementarity* (NBER Working Paper No. 34833). https://doi.org/10.3386/w34833

Hurun Research Institute. (2025). *2024 Hurun wealth report*. https://www.hurun.net/zh-CN/Info/Detail?num=WH4FGWHNVOMT

Jacob, B. A., Lefgren, L., & Sims, D. P. (2010). The persistence of teacher-induced learning. *Journal of Human Resources, 45*(4), 915–943. https://doi.org/10.3368/jhr.45.4.915

Jiang, C., Kim, D.-H., Wang, C., & Wang, J. (2019). Premises and challenges of high-stakes examinations: National Higher Education Entrance Examination mathematics test scores in China. *Journal of Applied Educational and Policy Research, 4*(1). [CHECK: DOI]

Knudsen, A. B., et al. (2021). Colorectal cancer screening: An updated modeling study for the US Preventive Services Task Force. *JAMA, 325*(19), 1998–2011. https://doi.org/10.1001/jama.2021.5746

Liu, D., Morgan, W. J., Zhang, X., & Wu, W. (2024). Private tutoring before and after the "double-reduction" policy in China: Choices and rationale. *SAGE Open, 14*(2). https://doi.org/10.1177/21582440241255864

Liu, J., & Bray, M. (2025). Parental heuristics and demand for private tutoring: Continuities amidst changes brought by China's double-reduction policy. *International Journal of Educational Development, 119*, 103451. https://doi.org/10.1016/j.ijedudev.2025.103451

Loyalka, P., & Zakharov, A. (2016). Does shadow education help students prepare for college? Evidence from Russia. *International Journal of Educational Development, 49*, 22–30. https://doi.org/10.1016/j.ijedudev.2016.01.008

Morris, T. P., White, I. R., & Crowther, M. J. (2019). Using simulation studies to evaluate statistical methods. *Statistics in Medicine, 38*(11), 2074–2102. https://doi.org/10.1002/sim.8086

*Nanfang Daily*. (2026, May 18). Guangzhou 2026 senior-high admissions plan. https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10844890.html

Nickow, A., Oreopoulos, P., & Quan, V. (2024). The promise of tutoring for PreK–12 learning: A systematic review and meta-analysis of the experimental evidence. *American Educational Research Journal, 61*(1), 74–107. [CHECK]

Nye, B., Konstantopoulos, S., & Hedges, L. V. (2004). How large are teacher effects? *Educational Evaluation and Policy Analysis, 26*(3), 237–257. [CHECK: issue]

OECD. (2019). *PISA 2018 results (Volume II): Where all students can succeed.* OECD Publishing.

Park, A., Shi, X., Hsieh, C.-T., & An, X. (2015). Magnet high schools and academic performance in China: A regression discontinuity design. *Journal of Comparative Economics, 43*(4), 825–843.

Rao, N., Yang, Y.-H., Gong, J., Su, Y., Perlman, M., Sun, J., Zhang, L., & Zhou, J. (2025). Regional disparities in family environments, preschool quality and early school attainment in China. *International Journal of Early Childhood.* https://doi.org/10.1007/s13158-025-00418-4

Reardon, S. F., Kasman, M., Klasik, D., & Baker, R. (2016). Agent-based simulation models of the college sorting process. *Journal of Artificial Societies and Social Simulation, 19*(1), 8. https://doi.org/10.18564/jasss.2993

Reardon, S. F., Baker, R., Kasman, M., Klasik, D., & Townsend, J. B. (2018). What levels of racial diversity can be achieved with socioeconomic-based affirmative action? Evidence from a simulation model. *Journal of Policy Analysis and Management, 37*(3), 630–657. https://doi.org/10.1002/pam.22056

Rivkin, S. G., Hanushek, E. A., & Kain, J. F. (2005). Teachers, schools, and academic achievement. *Econometrica, 73*(2), 417–458. https://doi.org/10.1111/j.1468-0262.2005.00584.x

Sieverding, M., Krafft, C., & Elbadawy, A. (2019). An exploration of the drivers of private tutoring in Egypt. *Comparative Education Review, 63*(4), 562–590. https://doi.org/10.1086/705383

Sutherland, H., & Figari, F. (2013). EUROMOD: The European Union tax-benefit microsimulation model. *International Journal of Microsimulation, 6*(1), 4–26.

Wang, L., Jiang, D., Pang, J., Yang, C., Zhang, S., & Rozelle, S. (2024). Preschool quality and developmental outcomes of preschool children in rural China: Evidence from longitudinal and subgroup analyses. *Children and Youth Services Review, 166*, 107956. https://doi.org/10.1016/j.childyouth.2024.107956

Wei, Y. (2024). Household expenditure on education in China: Key findings from the China Institute for Educational Finance Research-Household Surveys. *ECNU Review of Education, 7*(3). https://doi.org/10.1177/20965311241243389

Wei, Y. (2026). *Off-campus tutoring participation, household investment, and structural change among primary and secondary students, 2017–2025.* China Institute for Educational Finance Research, Peking University.

Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances: Regression-discontinuity evidence from China. *China Economic Review, 55*, 143–167. https://doi.org/10.1016/j.chieco.2019.03.004

Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. *Economies, 14*(9), 415. https://doi.org/10.3390/economies14090415

Zhang, L. (2024). Can private tutoring improve academic performance? A meta-analysis based on 21 empirical studies. *Frontiers of Education in China, 19*(3), 335–353.

Zhang, R., Huang, X., & Lü, H. (2012). 基于千户调查的广州城乡居民基尼系数分析 [Gini coefficients of Guangzhou urban and rural residents from a thousand-household survey]. *城市观察 [Urban Observation]*, 2012(2), 147–153.

Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children's educational performance in contemporary China. *Chinese Sociological Review, 48*(1), 64–82.

Zhang, Z., An, N., & Chen, J. (2025). More is worse: The impact of private supplementary tutoring on middle school students' academic achievement. *Applied Economics, 57*(1), 106–119.
