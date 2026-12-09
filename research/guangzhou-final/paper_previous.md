# Does the Sorting Machine Find Talent? A Transparent Simulation of Guangzhou's Path from Junior Secondary School to Selective University

James W. Menefee III

Working paper, Revision 2.7, 4 December 2026

> **Draft notes (remove before circulation).** Every number in this draft is read from a saved file named in Appendix C. Results are statements about a model, not measurements of Guangzhou. Numbers, sources and footnotes must survive any rewrite unchanged.

---

## Abstract

China's examination system claims to sort students by merit. This article asks whether Guangzhou's sorting machinery, taken as a whole and on its own terms, finds the students it says it is looking for: does a pupil whose ability places them in the top tenth of their cohort reach a top-tenth university place, whatever their family's means? No public dataset follows the same pupils from the senior-high entrance examination (zhongkao) to the university entrance examination (gaokao), so I build a microsimulation of one Guangzhou cohort from the city's 2026 admissions rules, official statistics and published studies of tutoring, schooling and skill formation. Uncertain inputs are drawn from wide ranges across 20,480 settings, and only the 342 settings that reproduce four observed features of Guangzhou are kept. In the model, 57% of able pupils from poorer local families reach a selective place, against 83% from richer families. The loss is concentrated at the elite tier of the zhongkao, not at the academic–vocational divide, and most of it is in place before age 15. Whether the system is fair at equal scores depends on whether early advantages fade or compound between 15 and 18, which no public Chinese data yet measure. At equal scores and equal starting ability, richer pupils are ahead by about a third; the direction of that result follows from the model's assumptions, and the article says so and tests it. The model is a way of joining a scattered literature into one account and of identifying which missing measurements matter most. Its code and inputs are public, so anyone with better data can replace a guess with a value and run it again.

**Keywords:** China; shadow education; examinations; educational inequality; simulation; Guangzhou

---

## 1. Introduction

Many of the students I teach at a Guangzhou boarding school believe the examination system is fair. It is meant to be. The zhongkao at about age 15 and the gaokao at about 18 are impersonal: a score decides, and the score does not know where a pupil lives or what their parents earn. This article takes that claim seriously and asks whether the system is fair on its own terms.

A system that sorts on merit should pass a plain test. Take a pupil who genuinely belongs among the top tenth of the cohort by ability. Does the system place that pupil in a university place among the top tenth? Or does family background, the economic and cultural baggage a pupil carries, hold them back?

The question has two familiar answers in the literature. One, associated with Caplan (2018), treats schooling largely as a signalling device. On that view, what matters is whether the examinations read underlying ability accurately; advantages bought along the way, such as tutoring, may lift scores without lasting much. The other, developed across decades of research on shadow education (Bray, 1999, 2024), stresses how private resources are converted into examination advantage and how that advantage is protected over time. The two views make different predictions about one quantity in particular: whether an early advantage fades or locks in between 15 and 18. That quantity turns out to be the largest single unknown in this study.

This article does not test either view directly. It asks a narrower question: given what the literature reports about each part of Guangzhou's system, where in the sorting machinery are able pupils from poorer families lost, and how much of that loss depends on things nobody has yet measured? The "machinery" here is more than the two examinations. It includes kindergarten, the neighbourhood junior school, the quota rules and hukou caps at the zhongkao, private places, the boarding regime, class re-sorting within senior high, holiday tutoring, full-time private preparation and the special admission routes at the gaokao.

The data that would answer this directly do not exist in public. Nobody outside the schools and the examination authorities can follow the same pupils from one gate to the next. I therefore build a simulation: a computer model of a Guangzhou cohort that applies the city's actual admissions rules to synthetic pupils whose ability, family background and path are all known.

The study makes three contributions. First, it brings a literature that is scattered across economics, sociology, comparative education and official statistics into one account that can be checked step by step. Second, it separates conclusions that hold whatever the unknowns are from those that turn on one or two of them, and it separates both from conclusions that the model's own assumptions put there in advance. Third, the model is released as open code with a complete record of where every input comes from (Appendix A), including every input for which no evidence was found, so that researchers with better data can replace a guess with a measurement.

Section 2 describes Guangzhou's system and the literature on each part of it. Section 3 explains why simulation is a standard tool for questions like this one. Section 4 describes how the model was built, including the role of AI systems. Section 5 sets out the model, how it is tested, and what it can and cannot find. Section 6 reports results. Section 7 discusses them, Section 8 sets out what data would settle the open questions, and Section 9 concludes.

---

## 2. Guangzhou's sorting machinery

### 2.1 From kindergarten to the zhongkao

Sorting in Guangzhou begins well before any examination. Kindergarten attendance is close to universal, but kindergartens differ. In 2025, 91.26% of Guangzhou's 511,000 kindergarten children attended "inclusive" (普惠性) kindergartens with regulated fees; the remaining 8.74%, about 44,700 children, attended fee-charging kindergartens (Guangzhou Education Bureau, 2026).[^kg-share] Many of the latter sell bilingual instruction, often with foreign teachers.[^foreign-teachers]

What such early advantages are worth later is uncertain. A study of 1,285 children in rural western China found that attending preschool at all was associated with 0.47 SD higher cognitive development, and that preschool quality was associated with a further 0.11 SD, with larger gains among disadvantaged children (Wang et al., 2024). But a longitudinal study of 697 children in Shanghai and Guizhou found that, after controlling for baseline ability and family characteristics, preschool quality was not associated with outcomes by Grade 2 (Rao et al., 2025). The first result describes children aged 3 to 5; the second suggests that differences in preschool quality may not survive the first years of primary school. Neither study follows children to 15.[^kg-persistence]

Compulsory schooling in Guangzhou is assigned by residence. Families with Guangzhou hukou attend the public junior school of their neighbourhood. Many families without it attend private (民办) junior schools or purchased places. In 2026, 31,652 of the 149,479 zhongkao candidates (21.2%) did not hold Guangzhou hukou (Guangzhou Admissions Office, 2026a). Because richer families cluster in better-resourced neighbourhoods, residential sorting carries family advantage into the school a child attends.[^xuequfang]

### 2.2 Tutoring before and after 2021

Private supplementary tutoring was widespread in urban China before 2021. National household surveys by the China Institute for Educational Finance Research put academic tutoring participation among primary and secondary pupils at 38.1% in 2017 (Wei, 2026).[^wei-samples] In July 2021 the central authorities restricted for-profit tutoring in core subjects for compulsory-stage pupils, the "Double Reduction" policy (General Office of the CPC Central Committee & General Office of the State Council, 2021). Large parts of the market closed: Bray (2024, p. 899), citing government publicity, reports the abrupt closure of 92% of tutorial institutions nationwide.[^bray-92] Participation nationally fell to a low of 14.4% in 2023 on the survey's effective sample and stood at 20.1% in 2025 on the full sample (Wei, 2026, table 2 and abstract). At one Guangzhou school, Liu et al. (2024) found 19.75% of pupils still tutored after the policy.[^liu-school]

Tutoring did not vanish; it moved. Bray's (2024) analysis of the "timescapes" of shadow education is directly relevant here. Tutoring is organised around school time: it takes "waiting time" before examinations (p. 897), and it can take time from school itself, which Bray calls "poached time" (p. 894), drawing on fieldwork in Egypt by Fadil (2014, as cited in Bray, 2024). Bray also describes how, in China, regulations limited weekday tutoring to before 9 p.m. (p. 895) and how some tutorial centres offered boarding (p. 896). His discussion of an "educational arms race" (p. 898) and of how economic, social and cultural capital shape who tutors and how (pp. 898–899, drawing on Bourdieu) gives the model three of its mechanisms: richer families buy more, families buy more when their peers do, and families with more resources may buy more effective tutoring.

How much tutoring raises scores is contested. A meta-analysis of 89 randomised trials of structured tutoring programmes, mostly outside China, found an average effect of 0.29 SD (Nickow et al., 2024). Chinese observational studies of ordinary commercial tutoring, by contrast, often find small or null effects (Zhang & Xie, 2016; Zhang, L., 2024), and one finds negative effects (Zhang, An & Chen, 2025). In Russia, Loyalka and Zakharov (2016) found that shadow education helped high achievers prepare for university, while lower achievers tended to use lower-quality programmes. Section 6.6 returns to why observational studies in China might find no effect even where one exists.

### 2.3 The first gate: the zhongkao

The zhongkao divides the cohort between academic senior high and vocational education, and within the academic track between more and less selective schools. In 2026 Guangzhou planned 101,720 general senior-high places: 77,242 public (75.9%) and 22,509 private (22.1%) (*Southern Metropolis Daily*, 2026).[^plan-source] At applicable public "model" and first-tier schools, at least half of each school's plan must be allocated as quota places (名额分配) to junior schools, subject to a minimum score; in 2026 these quotas totalled 31,858 places (Guangzhou Admissions Office, 2026b, 2026d; *Nanfang Daily*, 2026).[^quota-floor] Public schools may admit non-local pupils without special eligibility only up to 8–18% of their plan, a range rising to 8–20% from 2027 (Guangzhou Admissions Office, 2026c; Guangzhou Education Bureau, 2025). Non-local pupils who do not meet the conditions for public senior high may apply only to private schools and Sino-foreign programmes.

Most academic pupils board. The 2026 admissions guide lists 62,167 boarding beds for 73,515 public places in my school-by-school extraction, a ratio of 0.846; across all 216 campuses in the extraction there are 92,738 beds for 104,584 planned places.[^beds] Boarding pupils at my school live at school from Sunday evening to Friday evening, hand in their phones on arrival and cannot call home during the week; they go home at weekends and for holidays. That limits weekday tutoring and weekday help from home.[^boarding-observation]

### 2.4 Senior high and the second gate

Inside senior high, pupils are commonly grouped into class bands and re-sorted in the second year on recent performance. A regression-discontinuity study in one Chinese county finds that borderline pupils admitted to magnet classes gain up to 0.435 SD, much of it through peers, while attending an elite school has no significant effect (Wu et al., 2019). Other regression-discontinuity studies of elite and magnet high schools find gains (Park et al., 2015) or little effect for marginal admits (Dee & Lan, 2015).[^school-effects] Holiday tutoring is common: in the 2018–19 national household survey, 39.6% of senior-high pupils in first-tier cities took subject tutoring (Wei, 2024, table 5).[^wei2024-table] A small group of wealthy families withdraw their children from regular classes for full-time private preparation, which informants price at ¥60,000–80,000 per semester, and up to about ¥100,000 per month for full-time one-to-one tutoring.[^informant-prices]

At the gaokao, some pupils reach university through routes other than the general examination, notably the art examination and the joint examination for residents of Hong Kong, Macau and Taiwan. Both routes are open mainly to families with money or the right residence status.[^routes]

### 2.5 What is known and what is not

Each of these pieces is studied somewhere. What is missing is an account of how they combine for the same pupils over the same years. A tutoring study measures tutoring; a school-effect study measures schools; a policy analysis describes rules. None follows an able child from a poorer family through every gate. Several pieces have not been measured at all, in Guangzhou or anywhere in China: how fast advantages fade between 15 and 18, how much help from home survives boarding, and whether anything after 15 works in favour of poorer pupils. That is the gap this study tries to fill, with a method suited to combining evidence of uneven quality and to marking where evidence is missing.

---

## 3. Why a simulation

### 3.1 Simulation as a policy tool

Simulation models of this kind are routine in public policy. They are used when a decision must be made before full data exist, or when the question is what would happen under rules that cannot be tried. Governments simulate how tax and benefit reforms change each household's income before they are passed; EUROMOD does so for the member states of the European Union (Sutherland & Figari, 2013), and the NBER's TAXSIM model has long served the same purpose in the United States (Feenberg & Coutts, 1993). When New York City redesigned its high-school match in the mid-2000s, design choices were evaluated with simulations on real application data (Abdulkadiroğlu, Pathak & Roth, 2009). The US Preventive Services Task Force's 2021 decision to begin colorectal cancer screening at age 45 rather than 50 drew on three independent simulation models of patient cohorts, because no trial can test every starting age (Knudsen et al., 2021). In education, Reardon and colleagues built a simulation of how students sort into US colleges by family resources (Reardon et al., 2016) and used it to estimate what different admissions policies could achieve (Reardon et al., 2018). This study belongs to the last family: a model of who sorts where, and why.

### 3.2 Why simulation fits this question

The fairness test needs three things that ordinary data cannot provide at once. It needs to follow the same pupils through both examinations; public data do not link zhongkao and gaokao records. It needs to hold everything else fixed while one thing changes, for example the same pupils with and without boarding; real pupils cannot be run twice. And it needs to see underlying ability separately from scores, because the test is defined by ability and every examination measures ability with error.

The usual tools of comparative education—surveys, interviews, document analysis and regression on survey data—are indispensable, and this model is built from their findings. But each sees part of the system. A simulation sees all of it at once, because every synthetic pupil's ability, family and path are known. Its weakness is the mirror image: it knows only what it is told, and it will faithfully reproduce whatever its builder assumed. The answer to that weakness is not to trust the model but to test it, and to say plainly which results are assumed (Section 5.5).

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

A general model of that idea soon gave way to a model of what actually happens in Guangzhou: the real admissions rules, the real hukou restrictions, the real share of beds. Several parts of the model came from fieldwork. When I asked my boarders about tutoring, they said they did little during term. A tutor in Guangzhou, reviewing about fifty of the model's assumptions with me, pointed to the holidays: demand had moved into the school breaks. That matched the temporal patterns described by Bray (2024), and holiday tutoring became a separate part of the model. The same conversations described the top of the market, full-time one-to-one preparation. My own observation of the boarding week (Section 2.3) led to the boarding tests in Section 6.5.[^fieldwork]

One hypothesis I brought to the project was that cheap tutoring adds little. Loyalka and Zakharov (2016) had already reported a closely related pattern in Russia, and Revision 2.4 tested it as a "quality floor" (Section 6.8).

### 4.2 Finding the documents and the literature

AI systems did much of the searching. DeepSeek, working through an agent harness, was particularly effective at finding Guangzhou and Guangdong policy documents and statistical releases on the Chinese internet; Gemini and ChatGPT also searched. Where possible, full texts of studies were obtained and read rather than abstracts alone, and several mechanisms in the model changed as a result. Every official number used in the model was then checked against its source, and every citation was checked twice: once for its bibliographic details and once for whether the source says what this article says it says. Appendix A gives each locator. Some numbers could be verified only in secondary copies of a source, and these are marked in footnotes.[^verification]

### 4.3 From assumptions to code

I wrote each assumption in words. AI coding assistants (Claude and ChatGPT/Codex) translated them into Python. The model itself is short: one function of about 260 lines inside a file of 365 (Revision 2.6). I am not trained to audit such code line by line, so the workflow was designed so that correctness did not depend on my reading it. Every new feature is switched off by default and, when off, reproduces the previous version exactly; its effect is measured by running the same synthetic pupils with it on and off. Different AI systems reviewed one another's code, and these reviews caught real errors, including a boarding flag applied to the wrong pupils and two bonuses measured in the wrong units. Each was corrected and its effect reported. Every number in this article is read from a saved output file, never typed by hand.[^audit]

### 4.4 A formal backstop

A simplified version of the model, in which every relationship is linear and every random part is normally distributed, can be solved exactly. That solution was checked against a separate simple simulator (the signs agreed in 98% of 864 test cases), against the full model, and in Lean, a proof assistant used by mathematicians. Lean confirms that the algebra of the simplified version contains no errors. This is a backstop, not a proof: it shows the core logic is internally consistent. It says nothing about whether the full simulation is correct in every detail, or whether its assumptions describe Guangzhou. The exact solution turned out to have a second use: it shows which results the model's assumptions guarantee (Section 5.5).

### 4.5 What the AI systems did not do

The research question, the fairness test, the choice of Guangzhou, the framing that runs from Cambodia to Guangzhou, the decision to model holiday tutoring separately and the judgments about which assumptions are plausible are mine. AI systems searched, translated, coded and reviewed. They did not choose the conclusions, which are read from saved runs. Where results contradicted earlier versions, the earlier versions were corrected openly in the project record.

---

## 5. The model, how it is tested, and what it can find

### 5.1 The model in six steps

The model is one function that runs through six steps. Model names appear in brackets for readers who wish to find them in the code; Appendix A gives each line. At several points the model takes a standard equation from the economics of education and fits it into place, like a gear. Where Guangzhou's institutions suggest the standard form is wrong, an equation note says so and states the condition under which the standard form would be right.

**Step 1: the cohort.** Forty thousand pupils are distributed across 300 junior-school neighbourhoods. Family wealth partly follows the neighbourhood (`SEG`). A share of pupils lack Guangzhou hukou (`NONHUKOU`), and their families are on average less wealthy (`NH_WEALTH`). Household income follows a lognormal distribution calibrated to Guangzhou's official income statistics (`MED_INCOME`, `INC_SIGMA`). Each pupil receives a starting ability, weakly related to family wealth (`TAL_WEALTH`).

Formally, for pupil *i* in neighbourhood *j*, log wealth is *w_i = s·z_j + √(1−s²)·e_i + h·NL_i*, where *z_j* is the neighbourhood's wealth, *NL_i* marks a non-local pupil, *s* is `SEG` and *h* is `NH_WEALTH`. Income is *y_i = M·exp(σ·w_i)*, with *M* the median and *σ* the spread.[^income]

**Step 2: skill at 15 and the zhongkao.** Skill at 15 is starting ability plus four advantages: what the family provides at home (`HOME`); the quality of junior-school teachers, which is somewhat better in richer neighbourhoods (`TEACH_ZONE`) and weaker in the private schools many non-local pupils attend (`MINBAN_PEN`); a premium kindergarten for the wealthiest 8.74% (`KG_EFF`); and any gain from tutoring before the zhongkao (`PRE_EFF`), which richer families buy more often and which the 2021 restriction reduces (`BAN_RED`, `BAN_GRAD`). The zhongkao score is skill plus examination-day luck (`NOISE`):

*zk_i = a_i + H·w_i + t_j(i) + K_i + P_i·b + ε_i*

where *a* is ability, *H·w* the home contribution, *t* the teacher effect, *K* the kindergarten term, *P_i·b* tutoring and *ε* luck.

> *Equation note.* This is the cumulative production function familiar from the economics of education: achievement as ability plus family and school inputs. I use it in its simplest additive form, because the literature gives no Guangzhou-specific reason to prefer another. A multiplicative form, in which tutoring or home input is worth more to abler pupils or in better schools, would be more realistic; the model allows the first (`TUT_TAL_SLOPE`) but not the second (Appendix B3).

**Step 3: the first gate.** Pupils are ranked by zhongkao score. Public academic places (`ACAD`) are filled in score order, but non-local pupils can take only a capped share of them (`QUOTA`). Non-local pupils who clear the score line but are shut out by the cap can take a private academic place if their family can afford it. Elite places, defined here as the provincial- and city-run senior highs (`ELITE`, 10% of the cohort), are filled partly by quota places reserved for each junior school (`ZHIBIAO`, with a minimum score `ZB_FLOOR`) and partly by open ranking.[^elite] In every senior high the top eighth form a top band with better teaching and stronger peers (`TOP_TEACH`, `PEER`).

> *Equation note.* The textbook admission constraint is a capacity limit: a school admits no more pupils than it has seats. That is not enough here. In Guangzhou, who may fill a seat is decided by hukou status and by the junior school a pupil attended, so the model replaces the capacity limit with a capped, quota-based allocation: a non-local pupil may take a public seat only while non-local admissions are below the cap, and quota seats are assigned to each junior school in proportion to its eligible pupils. A plain capacity limit would be right only if the cap and quotas did not bind, which the 2026 rules suggest they do.

**Step 4: senior high.** The head start from step 2 changes. The parts that came from teachers, kindergarten and early tutoring fade at one rate (`DECAY`) and the part from home at another (`HOME_FADE_RATIO`). Day pupils go on receiving help from home; boarders receive much less on weekdays (`HOME_HS`, `BOARD_HOME`; 84.6% of academic pupils board, `BOARD_SHARE`). Every pupil keeps learning (`GROW`). In some settings only underlying ability drives that learning; in others the skill a pupil has at 15 drives it too, so early advantages compound (`DYN_COMP`). Growth is *GROW·((1−c)·a_i + c·z15_i)*, where *z15* is standardised skill at 15 and *c* is `DYN_COMP`.

> *Equation note.* The standard human-capital equation lets all accumulated skill depreciate at one rate. The model departs from it in two ways. First, school and tutoring advantages fade at one rate and the home advantage at its own; a single rate would be correct only if `HOME_FADE_RATIO` were 1. In the main results the home advantage is never allowed to fade faster than school advantages, on the reasoning that families go on teaching at home. For boarders that reasoning is weak, and Section 6.5 tests the alternative.[^home-fade] Second, home input in senior high depends on boarding, because a boarder is home only at weekends; this matters only if `BOARD_HOME` is well below 1. The compounding term is the self-productivity of skill formation theory (Cunha & Heckman, 2007) in reduced form; its strength is left open because no estimate exists for these ages in China.

**Step 5: re-sorting and tutoring in senior high.** In the second year, classes are re-sorted on recent performance and entrance rank (`REBAND_PERF`). Families decide on term-time and holiday tutoring (`TERM_SHARE`, `HOL_SHARE`). Demand is highest at both ends of the academic skill distribution: pupils in the top and bottom fifths buy four times as often as those in the middle, reflecting both pushing ahead and catching up.[^u-shape] Richer families buy more; families buy more when their child is slipping below where the family expects to be (`INSURE`) and when classmates buy it (`RHO_DEMAND`). Day pupils tutor three times as often in term as boarders. A small wealthy group, drawn from the weaker half of academic pupils and able to pay ¥140,000 a year out of no more than half their income, leaves regular classes for full-time private preparation (`FT_SHARE`, `FT_EFF`).

> *Equation note.* Two standard equations are adapted here. Peer effects are usually written as linear in the class average. In a school that ranks pupils into bands and re-sorts them, the benefit comes from belonging to the top band, a rank position, so the model uses a top-band premium instead; the linear form would be right only if bands were not ranked.[^peers] Tutoring demand is usually a logit on family characteristics. Here demand also rises with the gap between the family's wealth rank and the child's skill rank, and with classmates' purchases, as the literature on parental heuristics and educational arms races describes (Liu & Bray, 2025; Bray, 2024, p. 898). It reduces to the standard logit if `INSURE` and `RHO_DEMAND` are zero.

**Step 6: the second gate.** The gaokao score is skill at 18 plus tutoring gains (`POST_EFF`) plus luck. Some wealthier pupils gain an advantage through the art-examination route or the Hong Kong, Macau and Taiwan joint examination (`ART_SHARE`, `ART_BONUS`, `HK_SHARE`, `HK_BONUS`). The top tenth of the whole cohort win a selective-university place.

> *Equation note.* The usual way to model tutoring is an achievement equation in which tutoring raises scores and higher scores mean better outcomes. With a fixed number of places allocated by rank, that equation describes only the private side: one pupil's gain pushes another pupil down. The model therefore allocates places by rank with a fixed total. The standard equation would be adequate only if the number of selective places rose with scores, which it does not.

That is the whole model. Its equations, with code lines, are on the project's mathematics page, and Appendix B collects the departures from standard forms.

### 5.2 Measures

"Able" means the top tenth of starting ability. "Richer" and "poorer" mean the top and bottom 40% of local families by wealth. Four measures are reported:

- **The gap:** the share of able poorer pupils reaching a selective place, compared with able richer pupils.
- **The equal-ability ratio (T):** how much more likely richer than poorer local pupils in the top fifth of starting ability are to reach a selective place, averaged over ten equal bands of ability so that the comparison is at equal ability. It is computed on a wider and finer-matched group than the top-tenth rates in Section 6.1, so it is not their simple quotient.
- **The equal-score test (S):** among pupils with the same zhongkao score, how much more likely richer pupils are to reach a selective place than poorer ones. A value of 1 means equal chances.
- **The equal-score, equal-ability test (S\*):** the same comparison among pupils who also had the same starting ability. This is stricter, because the same score can conceal different routes to it.

> *Equation note.* A raw rich–poor gap, the usual inequality measure, mixes differences in ability, earlier advantage and later treatment. The ratios separate them, and the algebra of the simplified model shows when each must favour richer pupils (Appendix B2).

### 5.3 Many settings, and why most are discarded

The model has some 40 inputs that are unmeasured or only partly measured. I drew 20,480 combinations of them, each simulating 40,000 pupils, so about 820 million synthetic pupils in the main design. Most combinations describe a Guangzhou that does not exist: one with 70% of pupils in tutoring, say, or with family wealth explaining almost none of the variation in zhongkao scores. These are discarded. A setting is kept only if it reproduces four things known about Guangzhou:

1. pre-zhongkao tutoring participation of 15–30%, bracketing 19.75% at a Guangzhou school (Liu et al., 2024) and 20.1% nationally in 2025 (Wei, 2026);
2. senior-high tutoring participation of 20–40%, below the 39.6% pre-2021 ceiling (Wei, 2024, table 5, 2018–19 survey);
3. family background explaining 8–17% of the variation in zhongkao scores, bracketing the 12.6% that socio-economic status explains in reading scores in Beijing-Shanghai-Jiangsu-Zhejiang in PISA 2018 (OECD, 2019, table II.1, p. 17; OECD average 12.0%);[^pisa]
4. pre-zhongkao tutoring 2.5 to 6 times as common in the richest quarter of families as in the poorest, bracketing the national figure for 2025: 36.9% against 9.3%, a ratio of 4.0 (Wei, 2026, figure 3). This target was added in Revision 2.6, after the earlier versions were found to make tutoring far more concentrated among the rich (about 9.5 to 1) than the survey shows; Section 6.11 describes the change.

A further screen removes settings in which the hukou cap would be impossible to fill. Of 20,480 settings, 342 (1.7%) pass. All results below come from these 342 unless labelled otherwise. Where a range is given, it is the 5th to 95th percentile across them: a description of how much the answer depends on the unknowns, not a confidence interval for Guangzhou.

The filter is honest about its limits. It narrows tutoring demand sharply (in Revision 2.5, the 5–95% width of holiday tutoring take-up fell to 39% of its starting width) but leaves the most important structural unknowns almost untouched: how fast early advantages fade, whether early skill compounds, and how much the home adds. Four facts about tutoring participation and entrance-score gradients cannot tell us how learning works.

### 5.4 Checks

| Check | What it guards against | Result |
|---|---|---|
| Each new feature, when off, reproduces the previous version exactly | silently changing old results | passed for every revision, including 2.5, 2.6 and 2.7 |
| Paired comparisons on the same synthetic pupils | mistaking chance for an effect | used for every reported effect |
| Repeat cohorts (up to 50 fresh cohorts per setting) | one unlucky cohort driving a result | reported where relevant |
| Full cohort size (151,000) | small-sample artefacts | no material difference (Revision 2.4, ten full-size cohorts per setting) |
| Guangzhou's 216 real campuses instead of 60 stylised schools | simplified schools driving results | typical difference under 0.3 points (Revision 2.3 settings) |
| Exact solution of a simplified version, checked in Lean | algebra or coding errors in the core | signs agree in 98% of 864 cases; Lean check passed |
| Regressions on synthetic pupils with a known true effect | over-trusting observational methods | see Section 6.6 |
| Cross-review by different AI systems | coding errors | errors found, corrected and reported |
| Two independent audits of every number, and two of every citation | numbers or claims that do not match their source | all mismatches corrected (Appendix C) |
| Fixed seeds, saved outputs, checksums | irreproducible or hand-typed numbers | all runs reproducible |

### 5.5 What the model can find and what it assumes

A simulation can only combine what it is given. Some of its results are therefore consequences of its assumptions, and a reader should be able to tell those apart from results the simulation actually computes. This section sorts them before the results are reported.

**Directions fixed by assumption.** The model takes the direction of each mechanism from the literature: a richer home adds to skill, richer families buy more tutoring, wealthier neighbourhoods have somewhat better junior teachers, and only families who can pay take private places or the full-time route. No mechanism in the main model works in favour of poorer pupils after 15.[^no-comp-lit] Three headline directions follow before any setting is drawn. Able poorer pupils trail able richer ones; richer pupils are ahead at equal ability (T > 1); and richer pupils are ahead at equal score and equal ability (S\* > 1). In the saved results each holds in all 20,480 settings, not only the 342 kept. The exact solution of the simplified model shows why for S\*: once score and starting ability are both fixed, a richer pupil is ahead whenever any part of the head start survives or compounds, and the model's ranges never let it fade completely (Appendix B2, result 2). For these three results the model estimates sizes; it does not test whether they exist.

**Directions the model computes.** One headline result is not fixed in advance: the equal-score ratio S. It falls below 1 in about a third of all settings, and Appendix B2 shows exactly which unknowns decide its sign. The location of the loss (the elite tier of the zhongkao rather than the academic–vocational divide), the share of misses due to examination-day luck, the small effect of the kindergarten terms and of the 2021 restriction, and the demonstration that observational tutoring studies can find no effect when there is one are also computed rather than assumed, though each is still conditional on the model's structure.

**Weak identification.** Four aggregate facts about Guangzhou cannot pin down some forty uncertain inputs. The fit narrows tutoring demand but leaves fade-out, compounding, examination noise and the home contribution almost as wide as they started (Section 6.11). Until panel data measure these, the model is a diagnostic tool, an account of what follows if the published mechanisms work as reported, not an empirical estimate for Guangzhou.

**Stylised mechanisms.** Residential sorting into junior-school catchments (the market in school-district housing), which decides who benefits from junior-school quota places, is not modelled; nor is non-random assignment to boarding by school tier and district; and the tutoring market is simplified to take-up, price and a uniform effect. These limit how much weight the exact magnitudes can bear.

Section 6.5 tests the most important of these assumptions directly, by adding channels that work against richer pupils and asking how large they must be to reverse the result.

---

## 6. Results

All numbers describe the model under its stated assumptions. "Typical" means the median of the 342 settings. Results that come from earlier revisions of the model are labelled as such.[^revisions]

### 6.1 The gap among able pupils

Among local pupils in the top tenth of starting ability, **56.7% of those from poorer families reach a selective university place, against 82.8% of those from richer families** (ranges 44.1–68.9% and 73.8–89.9%). The typical gap is 26 percentage points; richer able pupils are 1.72 times as likely to succeed (range 1.27–2.34). Among all able pupils, 72.3% of local and 61.3% of non-local pupils reach a selective place. The direction of this gap is fixed by the model's assumptions (Section 5.5); its size is what the model estimates.

### 6.2 Where able pupils are lost

The obvious place to look for lost talent is the academic–vocational divide. In the model, almost no able local pupil is lost there: the typical share of able local pupils who fail to reach academic senior high is zero (95th percentile 0.4%). Among able non-local pupils it is 1.9% (95th percentile 16%), because of the hukou cap and the cost of private places.

The loss happens one tier higher. Of able local pupils, **55.1% from poorer families enter an elite senior high, against 82.8% from richer families.** That 28-point difference closely matches the 26-point gap at university entry. In the model, the decisive sorting is not whether an able poorer pupil reaches academic senior high, but whether they reach a top one. And it is largely complete by age 15.

Switching off one source of advantage at a time shows where the gap is built. In the Revision 2.3 runs, on which later revisions change the gap by less than half a point, removing the home contribution narrows the gap by 14.1 points, removing the neighbourhood difference in junior-teacher quality narrows it by 4.2 points, and removing the effect of pre-zhongkao tutoring narrows it by 1.2 points. The largest single source of the gap in the model is what families provide at home, not what they buy.[^home-size]

### 6.3 Examination-day luck

How much does luck on the day matter? I count an able local academic pupil as "lost to luck" if their gaokao score without the day's random error would have cleared the selective cut-off, holding the cut-off fixed.[^luck-def] By that definition, **6.1% of able local pupils miss a selective place through bad luck, and 4.6% win one through good luck.** Luck therefore reshuffles places among able pupils without much changing the total. It explains 31% of the misses among able richer pupils but only 15% among able poorer pupils: when an able poorer pupil misses, the reason usually lies in skill built, or not built, earlier.

Across the cohort, 31% of selective places go to pupils outside the top tenth of starting ability. Some of this is luck, and some is accumulated advantage.

### 6.4 Is the system fair at equal scores?

At the same zhongkao score, richer pupils are typically 4.8% more likely than poorer pupils to reach a selective place (S = 1.048; range 0.85–1.24), and they are ahead in 63% of settings. This is the one headline result whose direction the model does not fix in advance, and the average conceals the central finding: **the answer depends on whether early skill compounds.**

| Settings ranked by compounding (`DYN_COMP`) | Typical S | Settings where richer pupils are ahead |
|---|---|---|
| Lowest third | 0.98 | 44% |
| Middle third | 1.04 | 63% |
| Highest third | 1.11 | 82% |

Why would poorer pupils ever do better at the same score? Because the same score means different things. A poorer pupil who reached it did so with less help and so, on average, has more underlying ability than a richer pupil with the same score. If the richer pupil's extra help fades in senior high, the poorer pupil's ability shows through. If it compounds, it does not.

The literature on fade-out offers one anchor. In North Carolina, three-quarters or more of teacher-induced learning fades within a year; the one-year persistence of teacher effects is near one-fourth in mathematics and one-fifth in reading (Jacob, Lefgren & Sims, 2010, pp. 915–916). If I keep only settings with that much fade (`DECAY` of at least 0.67; 94 settings), able poorer pupils reach a selective place at 61.4% against 83.2% for richer pupils, and the equal-score measure falls to 0.96. With little fade (`DECAY` below 0.33; 120 settings), the figures are 53.0%, 82.7% and 1.10. Strong fade-out narrows the gap but does not close it.[^decay-threshold] No public Chinese dataset measures fade-out between the zhongkao and the gaokao, and I found no Chinese study that estimates it for these ages, so the system neither clearly passes nor clearly fails the equal-score test.

### 6.5 At equal scores and equal ability: an assumed direction, an estimated size

Among pupils with the same zhongkao score **and** the same starting ability, richer pupils are typically **36% more likely** to reach a selective place (S\* = 1.36; range 1.15–1.69). They are ahead in all 342 settings, and the smallest advantage in any setting is 4.7%.

As Section 5.5 explains, this direction is not a discovery of the simulation. Every channel that operates after 15 in the main model—the continuing home input, tutoring bought in senior high, the teacher and school a pupil is placed with, private places and the full-time route—either favours richer pupils or is neutral. S\* is above 1 in all 20,480 settings, and it stays above 1 even where the home contribution is close to zero and nearly all of the head start fades (212 settings with home contribution ≤ 0.05, fade ≥ 0.7 and compounding ≤ 0.3: median 1.16, minimum 1.02).

What the simulation adds is the size, and the size does depend on the unknowns: S\* rises from a median of 1.22 in the fifth of settings with the smallest home contribution to 1.48 in the fifth with the largest. In the Revision 2.4 sensitivity analysis the home contribution alone accounts for about 47% of its variation across settings. The second gate adds to it: in the Revision 2.3 runs, removing senior-high tutoring, full-time preparation and the art and Hong Kong routes together cut the richer pupils' advantage at equal score and ability from 37% to 23%.

**Testing the assumed direction.** Because the direction is assumed, I tested it with three switches, each off in the main results, run on the same 342 settings and the same synthetic pupils (Revision 2.7).

| Change (Revision 2.7 test) | S\* (typical) | S\* above 1 | S (typical) | Able poorer / richer reaching a selective place |
|---|---|---|---|---|
| Main results | 1.36 | 100% | 1.05 | 56.7% / 82.8% |
| Boarders' home head start fades as fast as school gains | 1.30 | 100% | 1.01 | 58.6% / 82.3% |
| Boarders' peer premium doubled | 1.36 | 100% | 1.05 | 56.8% / 82.4% |
| Compensating gain for poorer pupils, 0.1 SD | 1.31 | 100% | 1.01 | 58.1% / 82.4% |
| Compensating gain, 0.2 SD | 1.25 | 99% | 0.96 | 59.9% / 81.7% |
| Compensating gain, 0.3 SD | 1.20 | 95% | 0.92 | 61.4% / 81.1% |
| Compensating gain, 0.5 SD | 1.11 | 79% | 0.85 | 64.6% / 79.8% |
| Boarding fade, peers doubled and compensating gain 0.2 SD together | 1.20 | 97% | 0.93 | 61.3% / 80.5% |

The first switch follows from the boarding week described in Section 2.3. A boarder who sees their family only at weekends, without a phone during the week, has little reason to keep a home advantage longer than a school advantage, so the switch makes a boarder's home head start fade at least as fast as gains from teachers and early tutoring. S\* falls from 1.36 to 1.30, still above 1 in every setting, and the equal-score ratio falls to 1.01, which is a coin flip.[^board-fade]

The second switch doubles the peer premium for boarders, rich and poor alike, on the reasoning that pupils who live together are more exposed to one another. It changes nothing, because in the model the peer premium goes to pupils in the top band, and band membership is set by score, not wealth. A peer effect that depended on who one's classmates were, rather than on one's own band, would need a different equation (Appendix B3).

The third switch adds what the main model lacks: a gain after 15 that is largest for the poorest pupils and zero for the richest, standing in for greater effort or motivation among poorer pupils who reach the same score, or for compensating support from teachers and schools. I found no study that measures such a channel in China, so its size is an open guess, tested from 0.05 to 0.5 SD.[^comp-size] It lowers S\* steadily, to 1.25 at 0.2 SD and 1.11 at 0.5 SD, where S\* falls below 1 in about a fifth of settings. For comparison, the best-documented educational intervention in this literature, structured tutoring, averages 0.29 SD across 89 randomised trials (Nickow et al., 2024).

The test supports a qualified reading. The direction of S\* survives any compensating channel smaller than the best-documented interventions; it is not guaranteed against a channel of half a standard deviation. Its size is sensitive to how fast home advantages fade for boarders. S\* should be read as an estimate of how large the advantage is if the published channels work as reported, not as independent proof that it exists.

### 6.6 Tutoring

Switching off tutoring's learning effect, so that families still buy tutoring but it teaches nothing, typically narrows the gap by 2.4 points in the Revision 2.3 runs, about 9% of it (range −1.3 to +6.0). If richer families also buy more effective tutoring per hour, the share rises to about 16%. Because selective places are fixed, a richer pupil's tutoring gain displaces another pupil: the typical able poorer pupil loses 1.3 points of chance to other pupils' tutoring.

The model also suggests why Chinese observational studies often find no effect. In the synthetic data the true effect of senior-high tutoring is always positive, typically +0.064 SD. Yet a standard regression of gaokao scores on tutoring, controlling for zhongkao scores, typically estimates −0.010 and is zero or negative in 58% of settings. The reason is selection: in senior high, families buy tutoring partly because a child is slipping, and the regression mistakes "pupils who were slipping" for "pupils whom tutoring harmed."[^selection]

### 6.7 Boarding, full-time preparation and one-to-one tutoring

Boarding narrows the gap slightly. If every academic pupil were a day pupil, the gap would typically be 2.1 points wider (Revision 2.3 runs). Among able local academic pupils, boarders and day pupils reach selective places at similar rates (72.2% and 72.7%), and the gap between poorer and richer boarders (57.1% against 82.6%) mirrors the overall gap.

Full-time private preparation, what Bray (2024) describes as time poached from school, involves 2.7% of the cohort in the model (4.2% of academic pupils). These pupils come overwhelmingly from the top: their mean wealth rank is the 93rd percentile, and 71% come from the wealthiest tenth of families. These figures largely reflect the model's assumptions about who can take this route.[^ft]

Full-time one-to-one tutoring at about ¥100,000 a month, or ¥1.2 million a year, is affordable from income for essentially no family in the model: none of the 342 settings has a measurable share of families for whom it costs less than half their income. With household income calibrated to Guangzhou's official statistics, this is not surprising. It suggests that families who buy at that level are paying from wealth, not income, which the model does not represent. Guangdong had about 298,000 households with investable assets of ¥10 million or more in 2024 (Hurun Research Institute, 2025).[^hurun]

### 6.8 Kindergarten and other mechanisms from the literature

Revision 2.5 (732 settings, three fit targets) added a premium-kindergarten advantage for the wealthiest 8.74% of families and an access gap for the poorest 10%, with sizes guided by Rao et al. (2025), who find no association between preschool quality and early attainment, and Wang et al. (2024), who find short-run gains. The effect on the results is small: able poorer pupils reach selective places at 56.3%, against 55.9% in Revision 2.4 without them, and the equal-score measures barely move. This follows from the evidence as the model reads it: the lasting effect of preschool quality at 15 is set between zero and 0.10 SD, and whatever survives then fades with other early advantages.

The model does not test the possibility that fee-charging kindergartens matter less through measured skill than through habits, confidence, language and networks, the cultural and social capital of Bourdieu's account as discussed by Bray (2024, pp. 898–899). That is a hypothesis for further research, not a result.

Revision 2.4 tested four mechanisms suggested by published studies. A quality floor below which cheap tutoring teaches nothing (Loyalka & Zakharov, 2016) widened the gap slightly when defined by wealth. Defined by ability it had no effect at all, because in the model the zhongkao has already removed low achievers from the academic track before senior-high tutoring begins. Allowing boarding to benefit able poorer pupils only after a delay, as in a French boarding-school lottery where gains in mathematics appeared after two years and came mostly from stronger students (Behaghel, de Chaisemartin & Gurgand, 2017), was the clearest effect: richer pupils' advantage at equal scores shrank by about 2 percentage points, and the change exceeded twice its standard error in 99.6% of settings when each was rerun on ten full-size cohorts.[^behaghel] Adding non-cognitive skills, or letting skill at 15 make later teaching more productive (Cunha & Heckman, 2007; Heckman et al., 2026), produced effects too small to distinguish from cohort-to-cohort variation.

### 6.9 The 2021 tutoring restriction

The restriction on pre-zhongkao tutoring produces no effect that the model can distinguish from chance. Its typical effect on the gap is −0.24 points (range −3.0 to +2.3; Revision 2.3 runs). When 64 settings were each repeated on nine fresh cohorts, the sign of the effect changed between cohorts in 63 of them. This is a statement about the model: because pre-zhongkao tutoring is a small part of the gap, even a large cut in it changes little. It is not a finding about the policy's other aims, such as reducing pupils' workload or families' spending.

### 6.10 What drives the answers

A variance-based sensitivity analysis (Revision 2.4, 4,096 base combinations, 180,224 runs) apportions the variation in each result across inputs. Shares are total-effect indices, which include each input's interactions and so need not sum to 100%. For the equal-score measure, the largest belong to how fast early advantages fade (about 23%), whether early skill compounds (17%), the home contribution (16%), examination-day luck (15%) and the neighbourhood gap in junior-teacher quality (13%). Policy levers such as the tutoring restriction rank well below these. The answer depends far more on how learning works between 15 and 18 than on any single policy, and four of those five drivers rest on no measurement at all (Appendix A).

### 6.11 How the results changed as evidence was added

Each revision replaced a guess with evidence where evidence could be found, and the headline results have been stable across them.

*Income and kindergarten (Revision 2.5).* Calibrating income to official statistics and adding the kindergarten terms changed little. Settings kept rose from 708 to 732. Able poorer pupils' typical rate moved from 55.9% to 56.3%; richer pupils' from 82.6% to 82.7%. The equal-score measure moved from 1.054 to 1.047 and the equal-ability measure from 1.366 to 1.361.

*Does the new evidence narrow the ranges?* Only partly. In the Revision 2.5 settings (732, three fit targets), the fit narrows tutoring demand sharply (the 5th-to-95th-percentile spread of holiday tutoring take-up is 39% of its starting width) but leaves the inputs that matter most untouched: the kept settings span 102% of the starting spread for fade-out, 100% for compounding and for examination-day luck, and 94% for the home contribution. The verification search for this article found anchors for three more inputs: the non-local share (21.2% of 2026 candidates), the definition of elite schools, and one end of the fade-out range. Applying those anchors to the saved results, without a new run, shows which results they move. Restricting the non-local share to 16–26% changes nothing material (258 settings: 55.9% against 82.4%; equal-score ratio 1.058; equal-ability ratio 1.362, above 1 in every setting). Adding the US fade-out evidence on top of that filter (`DECAY` of at least 0.67 and non-local share 16–26%; 62 settings) raises able poorer pupils to 58.8% and reverses the equal-score result: the ratio falls to 0.96, and richer pupils are ahead in only 37% of settings. The equal-ability ratio stays at 1.33 and above 1 in all 62. The literature therefore narrows the answer to the equal-score question only if US evidence on fade-out applies to Guangzhou senior high.

*Who buys tutoring (Revision 2.6).* Earlier versions matched how many pupils take tutoring but not who. In the model, pre-zhongkao demand rose in proportion to family wealth rank, so even before the 2021 restriction the richest quarter of families bought tutoring about seven times as often as the poorest, and about 9.5 times as often after it. The national household survey for 2025 reports academic tutoring among 36.9% of children in the top quarter of families by consumption and 9.3% in the bottom quarter, a ratio of 4.0 (Wei, 2026, figure 3, p. 8). No setting of Revision 2.5 came closer than 6.2. Revision 2.6 therefore adds one input, the steepness of the wealth gradient in pre-zhongkao demand (`PRE_SLOPE`, drawn from 0.2 to 1.0, where 1.0 reproduces Revision 2.5 exactly), and the fourth fit target. In the 342 settings that pass, pre-zhongkao take-up is 9.3% in the poorest quarter and 37.4% in the richest (ratio 3.9), matching the survey closely. Senior-high take-up among academic pupils is 17.6% and 45.8% (ratio 2.5); the survey reports no breakdown by school stage, so this is not a target. The correction changes almost nothing else: able poorer pupils' typical rate moves from 56.3% to 56.7%, richer pupils' from 82.7% to 82.8%, the equal-score ratio from 1.047 to 1.048 and the equal-ability ratio from 1.361 to 1.364. The episode is nonetheless a useful warning. A model can match every overall rate while placing behaviour in the wrong families, and only data broken down by group can catch that.

---

## 7. Discussion

### 7.1 Does the machinery find the signal?

Partly. At the gate where most attention falls, the academic–vocational divide, the model's machinery finds able local pupils almost without loss. The losses are higher up and earlier: at the elite tier of the zhongkao, and in the years before it. By the time an able poorer pupil sits the zhongkao, they are on average behind an equally able richer pupil, and the selective quota and score rules then translate that difference into a different school.

Whether the gaokao then corrects or compounds the difference depends on the unmeasured question of fade-out. Here the two poles of the literature meet a concrete test. If early advantages fade, as the US evidence on teacher effects suggests, the second gate partly undoes the first, which is broadly the signalling view's expectation. If early advantages lock in, it does not. Boarding pushes in the signalling direction: if home advantages fade for boarders as fast as school advantages, the equal-score result becomes a coin flip. Among pupils with the same score and the same ability, the richer pupil stays ahead unless something after 15 works for poorer pupils with a strength no study has yet documented.

### 7.2 Tutoring is not the main story

The model gives tutoring a modest role in the gap: about a tenth of it, or more if richer families buy better tutoring. The larger sources are the home and the neighbourhood school. This is consistent with the small and contested effects in the Chinese tutoring literature, and it means that policies directed only at the tutoring market, like the 2021 restriction, have limited power to change who reaches selective universities. Tutoring may matter more for other reasons the model does not measure: the time it takes, the stress it brings and what families give up to pay for it.

### 7.3 Boundaries of the model

Four boundaries deserve emphasis. First, the model stops at university admission; it says nothing about wages or about what university adds. It therefore tests the sorting half of the signalling argument, not the productivity half. Second, the wealthiest families can leave the system altogether. Private international schools in Guangzhou offer AP, A-level and other foreign curricula leading outside the gaokao. The model has no exit route of this kind, so it understates how far the most advantaged families can buy their way around the gates. Third, in the stylised model only non-local pupils shut out by the cap may take private academic places, whereas in reality private schools hold about 22% of general senior-high places. A check in which any family able to pay may take a private place, using Guangzhou's 216 real campuses, changes the main results by less than 0.3 points. Fourth, families choose where to live partly to reach good junior schools and their quota places, and the model holds neighbourhoods fixed (Section 5.5).

### 7.4 Where the standard equations need changing

Building the model meant taking standard equations from the economics of education and fitting them into place, step by step. Most fitted as they were, in simple form. Six did not (Appendix B1, items 1–6; items 7–8 change how results are measured), and in each case the reason is a feature of a selective, fixed-seat system: places are fixed and ranked, seats are capped by residence status, schools rank pupils into bands, most pupils board, and families buy tutoring to defend a position. Section 5.1 notes each change where it occurs and states the condition under which the standard form would be right. These are not claims that the standard equations are wrong in general. They are claims that, if the conditions hold in Guangzhou, the standard forms misdescribe this system, and they say what to measure to find out.

### 7.5 Early sorting beyond skill

The kindergarten results invite a distinction. Premium kindergartens appear to buy little lasting test-score advantage, which matches both the Shanghai–Guizhou evidence and my own initial scepticism about early English instruction. But fee-charging kindergartens may sort children in other ways: by building habits, ease with adults, spoken confidence and the families' networks. In a city where many foreign teachers employed by language-education companies work in kindergartens, this is a large and largely unstudied market. Whether it matters at 15 and 18 is an open question, and one the model could test if a measurement existed.

### 7.6 What a reader should and should not take from the model

The model's strongest claims are about location and structure: where in the sequence of gates able poorer pupils are lost, which unknowns decide whether the system is fair at equal scores, and why observational studies of tutoring can mislead. Its weakest claims are about exact magnitudes, which rest on inputs that no study has measured. Its claims about direction at equal ability are assumptions, tested but not established. The model is most useful as a way of seeing what a scattered literature implies when its pieces are put together, and of locating the measurements that would change the answer.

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
| `COMP_EFF` | whether poorer pupils at the same score gain faster after 15 than richer ones | the direction of the equal-ability measure |

Under the project's rules, no CFPS or CEPS microdata will be given to any AI system; estimation will be done by the author.

Neither survey covers the step from zhongkao to gaokao directly, holiday tutoring among boarders after 2021, or full-time preparation. **Linked zhongkao and gaokao records** held by schools or examination authorities would settle the central question directly.

**Examination reliability.** No test-retest study of the zhongkao or gaokao was found. The closest estimate is a person reliability of 0.67–0.73 for the 2014 gaokao mathematics paper (Jiang et al., 2019).[^jiang] A reliability estimate would fix `NOISE`, the fourth-largest driver of the equal-score measure.

**Teacher effects in Guangzhou.** The range used for the spread of teacher quality (0.15–0.45 SD) rests on US studies and Chinese estimates not yet verified against their sources.[^teach-sd]

**Counts.** Candidate numbers for the art-examination and Hong Kong, Macau and Taiwan routes are not published; only seat numbers are (Appendix A).

**Expert judgment and time use.** Where no data exist, structured expert judgment can narrow a range. The inputs most worth an expert's view are the effectiveness of holiday tutoring by format; whether cheap tutoring has a quality floor; whether home, school and tutoring advantages fade at different rates; and how much boarding reduces weekday family influence. A time-use study of boarders' weekends and holidays would measure the last directly.

---

## 9. Conclusion

Guangzhou's examination system is built to be impersonal, and at its most visible divide it largely is: in this model, able local pupils almost always reach academic senior high. But the machinery as a whole does not deliver able pupils from poorer and richer families to the same destinations. Most of the difference is in place by 15, and it is expressed at the elite tier of the zhongkao. Whether the system is fair at equal scores depends on whether early advantages fade or lock in, which no public Chinese data yet measure; if boarding makes home advantages fade as fast as school ones, the answer is close to even. Among pupils with the same score and the same ability the richer pupil is ahead by about a third, a direction the model assumes and has tested, and a size it estimates.

The model's value lies less in any single number than in what it makes visible. It joins evidence that is usually read separately—tutoring studies, school-effect studies, admissions rules, income statistics, early-childhood research—into one account whose every step can be inspected. It shows which conclusions the existing evidence already supports, which wait on particular measurements, and which are put there by the model's own assumptions. And because the code, the inputs and their sources are public, anyone with better data can replace a guess with a measurement and run the model again.

---

## Notes

[^kg-share]: By institutions rather than children, 316 of Guangzhou's 2,161 kindergartens (14.6%) were non-inclusive in 2025 (same source). The model uses the share of children. A figure of 23% for fee-charging kindergartens circulated in earlier project notes; no source for it was found, and it is not used.

[^foreign-teachers]: This rests on an informant estimate, not a published count: of the roughly fifty foreign teachers employed by the language-education company I work with, an estimated 80–90% teach in kindergartens. I found no published figure for Guangzhou.

[^kg-persistence]: The model's range for a kindergarten advantage still present at 15 (0–0.10 SD) is therefore an open guess bounded by these two studies, not an estimate. I found no study that follows Chinese preschool cohorts to age 15.

[^xuequfang]: Families also buy homes in particular catchments to reach particular junior schools, and through them particular quota places. The model holds neighbourhoods fixed and does not represent this market; I found no Guangzhou estimate of how much of the quota system's benefit residential sorting captures.

[^wei-samples]: Wei (2026) reports two series that should not be mixed. The abstract, on the full analysis sample, gives academic tutoring participation of 38.1% in 2017 and 20.1% in 2025; table 2, on an effective sample, gives 37.0% and 17.9%, with a low of 14.4% in 2023. This article quotes the abstract for 2017 and 2025 and table 2 for 2023, the only year the abstract does not report. Wei (2024, table 8, read from a secondary copy) gives 38.0% for 2017 on its full sample, consistent with the first series. Wei (2026) is a research brief without a DOI; the copy used is held by the author.

[^bray-92]: Bray attributes the figure to government publicity (*China Education News*, 2022). I have not verified it independently.

[^liu-school]: Liu et al. (2024, table 3, p. 8) report academic tutoring falling from 44.03% before the policy to 19.75% after it, at one Guangzhou school, in a self-selected sample of parents (mostly mothers) surveyed in February–March 2022. It is not a city-wide estimate, and the article uses it only as one end of a fit window.

[^plan-source]: The plan totals are taken from a newspaper report of the official plan. An earlier draft cited a government web page (gz.gov.cn post_10844890) for them; on checking, that page is a different article, about the number of applicants, and the citation has been replaced. School-level plans are on the municipal government's page listed in the references.

[^quota-floor]: The official floor for a quota place is a formula: the school's three-year average first-batch cut-off for local-hukou pupils minus 40 points, and not below the city's public senior-high control line (*Nanfang Daily*, 2026). The model approximates the floor as a top share of the cohort (`ZB_FLOOR`, 20–40%); it is not calibrated to the formula.

[^beds]: Beds are capacity, not occupancy; I found no official occupancy figure. The model uses the public ratio, 0.846. The extraction's total of 104,584 places differs from the official plan total of 101,720; the difference has not been reconciled, and the model's academic share is drawn from a range wide enough to cover both.

[^boarding-observation]: This describes the school where I teach. It is an observation, not a survey; practices vary by school, and no study of boarders' contact with their families in Guangzhou was found.

[^school-effects]: The model's range for school value added (0–0.5 SD) is wider than any of these studies supports, on purpose. The split of the magnet-class gain into a teacher part and a peer part (about 29% and 71%) is my reading of Wu et al.'s decomposition, not a figure they print as such. Effect sizes for Park et al. (2015) and Dee and Lan (2015) were checked against abstracts only.

[^wei2024-table]: The 39.6% is a cell of Wei (2024, table 5: subject tutoring, senior high, first-tier cities, 2019 survey covering 2018–19). The running text of the article quotes only the figure for first-tier cities across all stages (46.2%). The publisher's page blocks automated access, so the cell was confirmed from a secondary reading of the table rather than from the published PDF.

[^informant-prices]: These prices come from informants. I found no published price survey for full-time preparation in Guangzhou.

[^routes]: Only seat numbers are published: 1,222 foreign-language and art places and 1,741 art-specialty places in the 2026 plan (about 2.9% of it), and 720 places in Hong Kong and Macau children's classes. No candidate counts were found, so the size of each route in the model is an informant-based guess anchored to seats.

[^fieldwork]: My students and the tutor are not a sample. Their reports shaped which mechanisms the model contains; they set the size of an input only where Appendix A marks it as "Informant".

[^verification]: In December 2026 every number in the draft was checked against the saved output files by two independent reviewers, and every reference was checked for its bibliographic details and for whether the cited passage supports the sentence that cites it. Corrections are recorded in the project's audit file (Appendix C). Items confirmed only from secondary copies are marked in these notes.

[^audit]: "Never typed by hand" describes the workflow. The audits found transcription and labelling errors in earlier drafts, which have been corrected; the audit file lists them.

[^income]: The median household income of ¥163,000 is my derivation, not a published figure: an estimated 2026 per-capita mean of about ¥84,356 (from the 2025 communiqué and official growth for the first three quarters of 2026), a lognormal spread of about 0.53, and 2.22 persons per household. Two caveats apply. Families with a 15-year-old are not the average household, and non-hukou families are probably poorer than the survey suggests because many rent. Income enters the model only through affordability rules (private places, full-time preparation, one-to-one tutoring).

[^elite]: "Elite" here means the provincial- and city-run senior highs, which held 14,260 places in 2026, 14.0% of the plan and 9.5% of candidates. The broader category of "model" (示范性) schools holds about 54% of the plan and is not what the model means.

[^home-fade]: `HOME_FADE_RATIO` is drawn from 0 to 1, so in the main results the home advantage fades at most as fast as school advantages. I found no study that measures separately how fast home and school advantages fade in Chinese adolescence.

[^u-shape]: The four-to-one ratio between the tails and the middle is a design choice based on informant reports of tutoring for both pushing ahead and catching up. I found no Chinese study that measures senior-high tutoring demand by a pupil's rank within their school.

[^peers]: The share of each school in the top band (one-eighth) is an open guess. The model has no peer effect that depends on the average ability of classmates.

[^pisa]: Read from the full text of OECD (2019, table II.1, p. 17). The figure is for reading, for Beijing-Shanghai-Jiangsu-Zhejiang rather than Guangzhou, and for the PISA index of economic, social and cultural status rather than wealth; the fit window (8–17%) is wide for these reasons.

[^no-comp-lit]: I searched for evidence that something after 15 works in favour of poorer pupils in China—greater effort or motivation among low-income pupils who reach the same score, or targeted support from teachers and schools—and found no study that gives a size. The only such channel with an estimate is the delayed boarding gain from a French lottery (Behaghel et al., 2017), tested in Section 6.8.

[^revisions]: The main results come from `run()` in `gz_v5.py` under the Revision 2.6 design (four fit targets, 342 settings). Some arms were run only in earlier designs and are labelled "Revision 2.3" or "Revision 2.4"; the headline gap in those designs differs from Revision 2.6 by less than half a percentage point. Revision 2.7 is a test of three switches on the Revision 2.6 settings, not a new design.

[^home-size]: The home contribution (`HOME`, 0–0.3 SD per SD of wealth) has no Guangzhou source. It is constrained only indirectly, through the fit to the PISA figure, and the fit barely narrows it. It is the largest single open guess in the model.

[^luck-def]: This is a first-order definition: the selective cut-off is held at its realised value when one pupil's luck is removed.

[^decay-threshold]: The filter uses a fade of at least two-thirds, slightly looser than Jacob et al.'s "three-quarters or more". Their estimates are for teacher effects in US elementary schools over one year, not for all advantages over three years of Chinese senior high; applying them here is an assumption.

[^board-fade]: The switch sets a boarder's home fade to the larger of the home fade and the school fade. It rests on my observation of the boarding week, not on a measurement; the true rate is unknown. With the switch off, the model reproduces Revision 2.6 exactly (checked on 100 settings).

[^comp-size]: The functional form, a gain that falls linearly from its full size for the poorest family to zero for the richest, was chosen for simplicity; there is no evidence on its form either.

[^selection]: These figures are from the Revision 2.3 runs. A "true effect" can be known only in synthetic data; that is the point of the exercise.

[^ft]: The share in full-time preparation rests on one practitioner's estimate of "about 5%", with an unclear denominator; the model draws it from 0 to 5%. The rule that a family can pay ¥140,000 a year only if it is no more than half its income is a design choice.

[^hurun]: Hurun's count is its own estimate, not an official statistic, and it covers Guangdong, not Guangzhou.

[^behaghel]: The French study's gains came mostly from stronger students and appeared after two years; the model's version applies the delayed gain to able poorer boarders, and transferring it to Guangzhou is an assumption. A related switch, an ability-based quality floor, is retained in the code but does not affect any reported result.

[^jiang]: A Rasch person reliability measures internal consistency within one sitting, not agreement between two sittings, so it is only a rough guide to examination-day luck. The model's range for luck (0.25–0.5 SD) is an open guess informed by it.

[^teach-sd]: No single study gives this range. US studies (Nye, Konstantopoulos & Hedges, 2004; Rivkin, Hanushek & Kain, 2005) motivate it; Chinese value-added estimates of 0.15–0.25 SD appear in secondary notes that I have not traced to primary sources.

---

## Appendix A. Every input to the model and where it comes from

**How to read this table.** Each row is one input to `run()` in `research/guangzhou-revision-1.6-home-input/gz_v5.py` as of Revision 2.6 (commit 15bb774, 365 lines; `run()` begins at line 102). Line numbers refer to that commit; Revision 2.7 adds three switches, all off in the main results, which shift later lines. Inputs are grouped by the step of the model in which they act.

- **Value** is what the main results use. A range "a–b" means each of the 20,480 settings draws the value uniformly from that range.
- **Source** gives the document and a locator. **Source reports** gives the number the source itself prints, so a reader can see the distance between the evidence and the model's range.
- **Status** (where no evidence was found, the Source column says "none"; that is a finding of the search, not an omission):
  - *Rule*: an official Guangzhou, Guangdong or national rule or count;
  - *Official statistic*: a published statistical series, sometimes with stated arithmetic;
  - *Literature*: a published study that measures something close to the input, though rarely in Guangzhou;
  - *Informant*: teachers, tutors or the author's observation;
  - *Open guess*: no measurement exists; the range is wide on purpose;
  - *Design*: a modelling choice.
- **Fit** records whether keeping only the settings that match the four Guangzhou facts (Section 5.3) narrowed the range: *strong*, *some*, *no*, or — for fixed values.
- **Line** is where the input acts in the code.

"SD" is a standard deviation of skill or score. Rows marked † changed in Revision 2.5 or 2.6.

### A1. Cohort and families

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `n` | simulated pupils per setting | 40,000 (151,000 in checks) | Guangzhou Admissions Office, 2026 zhongkao application notice, gzzk.gz.gov.cn post_10844384, para. 3 | 149,479 candidates | Design (scaled) | — | 103 |
| `NONHUKOU` | share of cohort without Guangzhou hukou | 0.10–0.40 | same notice, para. 3 | 31,652 of 149,479 = 21.2% non-Guangzhou hukou; 29,451 (19.7%) eligible for public senior high | Open guess; official anchor now found | no | 110 |
| `NH_WEALTH` | lower mean log wealth of non-local families | −0.6 to 0 | none for this quantity. Guangzhou Statistical Yearbook 2024, table 8-5: 22.5% of surveyed urban households rent; renters are mostly non-hukou (pack §4.3) | — | Open guess | no | 111, 114 |
| `SEG` | how far family wealth follows the neighbourhood | 0.6 | none | — | Open guess | — | 111 |
| `MED_INCOME` † | median household income | ¥163,000/yr (2.4: ¥200,000) | Guangzhou Statistics Bureau, 2026 Q1–Q3 release; 2025 Statistical Communiqué (gz.gov.cn post_10804075); 7th Census household size | 2025 per-capita disposable income ¥80,591; 2026 mean ≈¥84,356 (estimated from Q1–Q3 official growth), log spread ≈0.53, 2.22 persons per household, giving household median ≈¥163,000 (author's derivation, `research/guangzhou-income/MODEL_CHECK.md`) | Official statistic + derivation | — | 112 |
| `INC_SIGMA` † | spread of log household income | 0.48–0.58 (2.4: 0.70) | Guangzhou Statistical Yearbook 2022, table 8-4 (2021 urban quintiles); Zhang, Huang & Lü (2012), *Urban Observation* 2012(2):147–153 | 2021 quintile means ¥37,850–¥127,548 (ratio 3.37); grouped-data Gini 0.26 (lower bound), 2011 survey Gini 0.3495; 2026 all-resident Gini ≈0.29, plausible 0.30–0.33 → lognormal σ 0.48–0.58 | Official statistic + derivation | no | 112 |
| `TAL_WEALTH` | link between starting ability and family wealth | 0–0.3 | none | — | Open guess | slight | 113 |
| `NH_TALENT` | whether non-local pupils' lower wealth also lowers ability | no | none | — | Design | — | 114 |
| `N_JUNIOR`, `JR_CLASSES` | junior schools; classes per school | 300; 6 | stylised | — | Design | — | 107, 124–126 |

### A2. Skill at 15 and the zhongkao

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `HOME` | home contribution to skill at 15, SD per SD of wealth | 0–0.3 | none for Guangzhou; PISA 2018 B-S-J-Z (OECD, 2019, vol. II, table II.1, p. 17) bounds its effect through the fit | 12.6% of reading-score variance explained by socio-economic status | Open guess (largest driver of the equal-ability result) | barely | 149, 152, 264 |
| `TEACH_SD` | spread of junior-teacher quality | 0.15–0.45 SD | No single study gives this range. Nye, Konstantopoulos & Hedges (2004), *EEPA* 26(3); Rivkin, Hanushek & Kain (2005), *Econometrica* 73(2); Chinese value-added estimates 0.15–0.25 SD (secondary notes, not primary-verified) | US estimates: random assignment, larger in mathematics (Nye et al.); panel data (Rivkin et al.) | Literature-motivated; source for exact range not found | no | 124, 126 |
| `TEACH_ZONE` | better junior teachers in richer neighbourhoods | 0–0.25 | none | — | Open guess | no | 124 |
| `MINBAN_PEN` | weaker teaching in private junior schools attended by non-local pupils | 0–0.3 SD | none | — | Open guess | no | 126 |
| `KG_SHARE` † | share of children in fee-charging (non-inclusive) kindergartens | 0.0874 | Guangzhou Education Bureau, *2025 Statistical Bulletin of Education*, §1 para. 2 (jyj.gz.gov.cn post_10855964) | inclusive kindergartens hold 91.26% of 511,000 children; non-inclusive 8.74% (44,700). By institutions: 316 of 2,161 (14.6%) | Official statistic | — | 158 |
| `KG_EFF` † | premium-kindergarten advantage still present at 15 | 0–0.10 SD | Rao et al. (2025), *Int. J. Early Childhood*, abstract; Wang et al. (2024), *Children and Youth Services Review* 166:107956, abstract | Shanghai/Guizhou, n=697: preschool quality not associated with Grade 2 outcomes. Rural west China, n=1,285: global quality +0.11 SD on cognitive development (age 3–5) | Literature bounds; persistence to 15 is an open guess | no | 156, 158 |
| `KG_ACC_SHARE` † | poorest share without a quality preschool | 0.10 | none | — | Open guess | — | 158 |
| `KG_ACC_GAP` † | skill those families lose by 15 | 0–0.05 SD | Wang et al. (2024) | quality gains larger for disadvantaged children (no separate size reported) | Open guess | no | 156, 158 |
| `PRE_SHARE` | share who would buy pre-zhongkao tutoring with no restriction | 0.2–0.6 | Wei (2026), CIEFR household surveys 2017–2025 | national academic participation 38.1% in 2017 (Wei 2026, abstract) | Literature + informant | some | 130 |
| `PRE_SLOPE` † | how steeply pre-zhongkao demand rises with family wealth | 0.2–1.0 (Revision 2.5: 1.0) | Wei (2026), CIEFR working paper, figure 3, p. 8 | 2025 academic tutoring: 36.9% in the top consumption quartile, 9.3% in the bottom (ratio 4.0) | Literature (fit target) | some (median 0.62, 90% range 0.25–0.88) | 130 |
| `BAN_RED` | cut in pre-zhongkao tutoring from the 2021 restriction | 0–0.6 | policy: General Offices (2021). Effect: Wei (2026), CIEFR | national participation 14.4% in 2023 (table 2) and 20.1% in 2025 (abstract) | Rule (existence); size open guess | no | 128 |
| `BAN_GRAD` | poorer families comply more | 0–1 | Liu et al. (2024); Liu & Bray (2025); Yang (2026) | survey and interview evidence on how families kept buying tutoring after 2021 (Liu et al.; Liu & Bray) and a calibrated model of the restriction (Yang); none estimates a compliance gradient by income | Literature-motivated guess | no | 128, 132 |
| `PRE_EFF` | zhongkao gain from tutoring | 0–0.15 SD | Zhang & Xie (2016); Zhang, L. (2024) meta-analysis of 21 Chinese studies; Zhang, An & Chen (2025) | small, null or negative in Chinese observational studies; Nickow et al. (2024): 0.29 SD for structured programmes, 89 RCTs | Literature | no | 154 |
| `TUT_TAL_SLOPE` | tutoring helps abler pupils more | 0–1 | Loyalka & Zakharov (2016), *IJED* 49 | in Russia, gains for high achievers | Literature-motivated guess | no | 117 |
| `EFF_SLOPE` | richer families buy more effective tutoring | 0 (0.5, 0.75 in checks) | Wei (2026) | 3.2× spending gap, top vs bottom income group | Literature-motivated | — | 145 |
| `NOISE` | exam-day luck | 0.25–0.5 SD | Jiang et al. (2019), *J. Applied Educational and Policy Research* 4(1) | gaokao 2014 mathematics, Rasch person reliability 0.67–0.73; no test-retest study found | Open guess | no | 152, 162, 268, 338 |

### A3. First gate: senior-high admission

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `ACAD` | share of cohort given a public academic place | 0.45–0.70 | Guangzhou 2026 plan, *Southern Metropolis Daily*, 18 May 2026 (163.com/dy/article/KT7NKBD405129QAF); author's school inventory `phase3/schools_2026.csv` | 101,720 general senior-high places, of which public 77,242 (75.9%) and private 22,509 (22.1%); public = 51.2% and all = 67.4% of the 151,000 cohort estimate used in earlier revisions (51.7% and 68.0% of the 149,479 candidates counted in 2026) | Rule (range wider than rule; 216-campus check uses the real plans) | no | 165, 206 |
| `QUOTA` | cap on public places for non-local pupils | 0.08–0.20 | 2026 application-scope table, item 4 (via xkb.com.cn 495176); Guangzhou Education Bureau, 2027–2029 zhongkao reform (gz.gov.cn post_10298282) | 8–18% of each school's plan (2026); 8–20% from 2027 | Rule | no | 166, 176, 202 |
| `PRIVATE_COST` | yearly cost of a private academic place | ¥75,000 | *New Express*, 19 May 2026, p. A16, citing the 2026 guide | ¥19,800–¥26,800 per semester at schools that cut fees; general classes ¥22,000–¥50,000; international ¥49,000–¥164,000 | Informant/secondary; model value high for 2026 | — | 170, 178 |
| `AFFORD` | share of income a family will pay for a private place | 0.40 | none | — | Open guess | — | 170, 178 |
| `ELITE` | share of cohort in elite senior highs | 0.10 | 2026 plan, *Southern Metropolis Daily*, 18 May 2026 | provincial- and city-run senior highs: 14,260 places = 14.0% of plan, 9.5% of candidates. "Model" (示范性) schools: ≈54% of plan, which is not what the model means | Rule-anchored definition | — | 187, 206 |
| `ZHIBIAO` | share of elite places reserved for junior-school quotas | 0.30–0.60 | Admissions Office notice on 2026 quota allocation (gz.gov.cn post_10788681); lottery results (gzzk.gz.gov.cn post_10809606) | at least 50% of plans at applicable schools; 31,858 quota places = 31.3% of the total plan | Rule | no | 188 |
| `ZB_FLOOR` | minimum score for a quota place | top 20–40% | same notice | floor = the school's three-year average first-batch cut-off for local-hukou pupils minus 40 points, and not below the city's public senior-high control line (*Nanfang Daily*, 13 May 2026) | Rule (formula official; the model approximates it as a top share of the cohort) | no | 189 |
| `N_HS`, `HS_CLASS` | public senior highs; class size | 60; 50 | stylised; 216-campus check uses the real plans | — | Design | — | 193–238 |
| `SCHOOL_VA` | value added by a regular senior high (elite: double) | 0–0.5 SD | Park et al. (2015); Dee & Lan (2015) | gains (Park et al.) to little effect for marginal admits (Dee & Lan); no single estimate gives the range | Literature-motivated (widened) | no | 228 |
| `TOP_BAND` | share of each school in the top class band | 1/8 | none | — | Open guess | — | 236 |
| `TOP_TEACH`, `PEER` | teaching and peer premium of the top band | 0.1–0.35 each | Wu et al. (2019), *China Economic Review* 55 | magnet classes +0.435 SD for borderline pupils (one county); peers the larger channel; the 29%/71% split is the author's reading of the paper's decomposition | Literature | no | 250–281 |

### A4. Senior high

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `DECAY` | share of the teacher and tutoring head start that fades by senior high | 0–0.9 | Jacob, Lefgren & Sims (2010), *JHR* 45(4):915–943, pp. 915–916 | three-quarters or more of teacher-induced learning fades within one year; one-year persistence near one-fourth (mathematics) and one-fifth (reading), North Carolina (pp. 915–916) | Literature at one end; no Chinese estimate | no | 148, 265, 338 |
| `HOME_FADE_RATIO` | home advantage fades at this fraction of `DECAY` | 0–1 | none | — | Open guess | no | 148 (via `DECAY_HOME`) |
| `HOME_HS` | continuing home help for day pupils | 0–1 | none | — | Open guess | no | 264 |
| `BOARD_HOME` | boarders' weekday home help relative to day pupils | 0–0.5 | none | — | Open guess | no | 264 |
| `BOARD_SHARE` | share of academic pupils who board | 0.846 | author's inventory from the 2026 guide (`phase3/schools_2026.csv`) | public 62,167 beds / 73,515 places; all 216 campuses in the extraction 92,738 beds / 104,584 places | Rule (beds, not occupancy) | — | 255 |
| `GROW` | senior-high learning | 0.25–0.75 | none | — | Open guess | no | 265 |
| `DYN_COMP` | whether skill at 15 drives later growth | 0–1 | Cunha & Heckman (2007); Heckman, Tian, Zhang & Zhou (2026), NBER w34833 | theory of self-productivity and complementarity; no estimate for ages 15–18 in China | Open guess | no | 257, 261 |
| `N_WEIGHT` | learning from non-cognitive habits | 0 (0–0.2 in Revision 2.4 arm) | none | — | Open guess | — | 265 |
| `HS_TEACH_SD` | spread of senior-high teachers | = `TEACH_SD` | — | — | Design | — | 243 |

### A5. Re-sorting and senior-high tutoring

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `REBAND`, `REBAND_PERF` | senior-2 classes re-sorted; weight on recent results | on; 0–0.5 | author and colleagues | classes are re-sorted | Informant | no | 269–274 |
| `TERM_SHARE` | term-time tutoring among boarders (day pupils ×3) | 0.02–0.15 | author and tutor informant | boarders report little weekday tutoring | Informant | some | 288–294 |
| `HOL_SHARE` | holiday tutoring | 0.05–0.60 | Wei (2024) | 39.6% subject-tutoring participation, first-tier-city senior high, 2018–19 survey (table 5; used as a ceiling) | Literature | strong (Rev. 2.5: 5–95% width 39% of start) | 297, 312 |
| `INSURE` | families buy more when a child slips below the family's position | 0–2 | tutor informant; Liu & Bray (2025) on parental heuristics | — | Informant | no | 296–297 |
| `RHO_DEMAND` | families buy more when classmates do | 0–1 | Bray (2024) "educational arms race", p. 898 (concept) | — | Open guess | some | 310–312 |
| `POST_EFF` | gaokao gain per term or holiday of tutoring | 0–0.10 SD | Zhang, L. (2024); Nickow et al. (2024) | Chinese average near zero; structured programmes 0.29 SD | Literature | no | 341 |
| `FT_SHARE` | share in full-time private preparation | 0–0.05 | practitioner informant | about 5% (denominator unclear) | Informant | no | 317–318 |
| `FT_COST` | yearly cost of full-time preparation | ¥140,000 | informants | ¥60,000–80,000 per semester; one-to-one about ¥100,000 per month | Informant | — | 315 |
| `FT_EFF` | gain or loss from full-time preparation | −0.2 to +0.3 SD | none | — | Open guess | no | 344 |

### A6. Second gate

| Input | Plain meaning | Value | Source and locator | Source reports | Status | Fit | Line |
|---|---|---|---|---|---|---|---|
| `ART_SHARE`, `ART_BONUS` | art-exam route; its score advantage | 0–0.06; 0.3–1.2 SD | 2026 plan (gz.gov.cn mpost_4879108) | 1,222 foreign-language/art places + 1,741 art-specialty places ≈2.9% of plan (seats, not candidates; no candidate count found) | Informant; seat anchor | no | 354–358 |
| `HK_SHARE`, `HK_BONUS` | Hong Kong/Macau/Taiwan joint-exam route; its advantage | 0–0.02; 0.5–1.5 SD | 2026 plan | 720 places in Hong Kong/Macau children's classes; no candidate count found | Informant | no | 350–358 |
| Selective places | the target of the fairness test | top 10% of the cohort | definition | — | Design | — | 360 |

### A7. Switches tested but off in the main results

| Input | Plain meaning | Range tested | Source | Status |
|---|---|---|---|---|
| `QF_CUT`, `QF_BASIS` | cheapest tutoring teaches nothing (by wealth or by ability) | 0–0.4 | Loyalka & Zakharov (2016) | Revision 2.4 arm |
| `BOARD_LAG` | boarding gains appear late, for able poorer pupils | 0–0.15 SD | Behaghel, de Chaisemartin & Gurgand (2017), *AEJ: Applied* 9(1) | Revision 2.4 arm |
| `COMP_INV` | skill at 15 makes senior-high teaching and tutoring more productive | as drawn | Cunha & Heckman (2007); Heckman et al. (2026) | Revision 2.4 arm |
| `BOARD_FADE` | a boarder's home head start fades at least as fast as school and tutoring gains | on/off | author's fieldwork (boarders at school Sunday evening to Friday, phones handed in) | Revision 2.7 arm |
| `BOARD_PEER` | boarders' top-band peer premium multiplied by 1 + value | 0.5, 1.0 | author's fieldwork | Revision 2.7 arm |
| `COMP_EFF` | compensating gain after 15 for poorer pupils (effort, motivation, school support): value × (1 − wealth rank) SD | 0.05–0.5 SD | none; compared with 0.29 SD for structured tutoring (Nickow et al., 2024) | Revision 2.7 arm; Open guess |
| `BLOCK_ABOVE`, `ELITE_BUY`, `ZONE_ADMIT` | policy levers for other systems | off | — | Design |

### A8. Fit targets (what the 20,480 settings are tested against)

| Target | Window | Source and locator | Source reports |
|---|---|---|---|
| Pre-zhongkao tutoring participation | 15–30% | Liu et al. (2024), *SAGE Open* 14(2); Wei (2026) | 19.75% at one Guangzhou school; 20.1% nationally in 2025 |
| Senior-high tutoring participation | 20–40% | Wei (2024), table 5 | 39.6% subject tutoring in first-tier-city senior highs, 2018–19 (ceiling; secondary reading of the table) |
| Share of zhongkao-score variance explained by wealth | 8–17% | OECD (2019), PISA 2018 Results vol. II, table II.1, p. 17 | 12.6% for Beijing-Shanghai-Jiangsu-Zhejiang (OECD average 12.0%) |
| Pre-zhongkao tutoring, top / bottom wealth quartile (Revision 2.6) | 2.5–6.0 | Wei (2026), figure 3, p. 8 (CIEFR-HS 2025, national, primary to senior high) | 36.9% vs 9.3% academic tutoring by household-consumption quartile (ratio 4.0) |

### Summary of status (main-text inputs that are swept or fixed)

- **Rule or official statistic (9):** `n`, `MED_INCOME`, `INC_SIGMA`, `KG_SHARE`, `ACAD`, `QUOTA`, `ELITE`, `ZHIBIAO`, `BOARD_SHARE`.
- **Literature (13):** `TEACH_SD`, `KG_EFF`, `PRE_SHARE`, `PRE_SLOPE` (fit target), `PRE_EFF`, `TUT_TAL_SLOPE`, `EFF_SLOPE`, `SCHOOL_VA`, `TOP_TEACH`, `PEER`, `HOL_SHARE`, `POST_EFF`, `DECAY` (one end only).
- **Informant (8):** `PRIVATE_COST`, `REBAND_PERF`, `TERM_SHARE`, `INSURE`, `FT_SHARE`, `FT_COST`, `ART_*`, `HK_*`.
- **Open guess (the rest):** including four of the five that matter most for the results (home advantage, compounding, exam-day luck, the neighbourhood teacher gap). The fifth, fade-out, is now anchored at one end.

---

## Appendix B. Standard equations: where they are used and where the model departs

The model's equations, numbered M1–M24 with the code that runs each, are on the project's math page (treymodels.github.io/atlas-of-education/guangzhou-explorer/math.html). This appendix collects the departures noted in Section 5.1, adds two derived results, and lists equations that should be added.

### B1. Departures from the standard forms

Each case has the same form: *if* a condition holds in the real system, *then* the standard equation misdescribes it, and the model uses the alternative. Each condition can be checked against data. Numbers are from the Revision 2.3 fitted runs (735 settings) unless stated.

**1. Achievement with tutoring → fixed-seat rank allocation.**
Standard: *A_i = α + βT_i + X_i′γ + ε_i*, with tutoring raising achievement and achievement determining the outcome.
Alternative: *uni_i = 1{gk_i ≥ gk_(k)}*, with *Σ uni_i = k* fixed.
If the number of selective places is fixed and allocated by rank, any score gain, from tutoring or anything else, moves one pupil up and another down. The standard equation then measures a private gain that is partly a transfer. In the model, tutoring accounts for about 9% of the rich–poor gap, and the typical able poorer pupil loses 1.3 points of chance to others' tutoring.
*Check:* whether the number of places at a given tier changes when scores rise (a fixed quota implies it does not).

**2. Human capital with one depreciation rate → separate fade rates by source.**
Standard: *H_{t+1} = (1−δ)H_t + I_t*.
Alternative: *S^16 = τ + g[(1−ω)τ + ωz^15] + (1−δ)H^o + (1−δ_h)H^h + c_i*, where school and tutoring advantages *H^o* fade at δ and home advantage *H^h* fades at its own rate δ_h.
If families go on teaching at home while school and early-tutoring advantages fade, a single rate understates how long family advantage lasts. In the model, where home advantage fades more slowly, the equal-score ratio rises by a median 0.025 and the gap widens by about 1.2 points (S rises in 94.2% of settings).
*Check:* panel data that separate home, school and tutoring inputs (CFPS, CEPS).

**3. Continuing home input (no standard form) → boarding-limited home input.**
Alternative: *c_i = ψ δ_h H^h_i [d_i β_B + (1−d_i)]*, where *d_i* marks a boarder and β_B is boarders' share of weekday home input.
If most pupils board, family help in senior high is limited by time at home, so it should depend on boarding status.
*Check:* time-use or homework-help data by boarding status.

**4. Linear-in-means peer effects → a premium for rank position.**
Standard: *A_i = α + βX_i + γĀ_{−i} + ε_i*.
Alternative: a premium *½(Δ_T + Δ_P)·1{i ∈ top band}* applied in each senior-high stage, with bands re-formed in senior 2.
If schools group pupils into ranked bands and re-sort them, the benefit comes from membership of the top band, a rank position, not from the class average.
*Check:* regression discontinuity at band cut-offs within schools.

**5. Seat capacity → hukou-capped allocation with quota places.**
Standard: *Σ_i x_is ≤ Capacity_s*.
Alternative: a non-local pupil may take a seat only while non-local admissions are below *⌊χN_s⌋*, and quota seats *K_j ∝ |E ∩ j|* are assigned to junior school *j* by its number of eligible pupils.
If eligibility depends on residence status and seats are assigned to feeder schools, who may fill a seat matters as much as how many seats exist.
*Check:* the official cap and quota notices (Appendix A, `QUOTA`, `ZHIBIAO`).

**6. Logit tutoring participation → demand from position, peers and time.**
Standard: *P(D_i = 1 | X_i) = Λ(X_i′β)*.
Alternative: *p_i = clip[p̃_i(1 + λ_d p̄_c/κ_i)]*, with *p̃_i* rising when the family's wealth rank exceeds the child's skill rank ("fear of falling") and with boarding cutting term-time demand.
If families buy tutoring to protect their child's position in a rank contest, demand depends on the gap between family position and child position and on classmates' purchases, not only on family characteristics.
*Check:* tutoring purchase by the gap between family income rank and the child's class rank.

**7. Socioeconomic achievement gap → ratios at equal score and equal ability.**
Standard: *Gap = E(A | high) − E(A | low)*.
Alternative: rich-to-poor admission ratios at equal score (S), equal score and ability (S\*), and equal ability (T).
A raw gap mixes differences in ability, earlier advantage and later treatment. The model's three ratios separate them: medians 1.05, 1.37 and 1.73 in Revision 2.3 (1.047, 1.361 and 1.727 in Revision 2.5).
*Check:* the ratios can be computed from any linked zhongkao–gaokao records.

**8. Concentration index → excess concentration over a merit benchmark.**
Standard: *C = 2 Cov(y_i, R_i) / ȳ*.
Alternative: *C(y) − C(y^merit)*, where *y^merit* allocates places by ability alone.
Because ability and wealth are linked, some concentration of selective places among richer families is expected even in a perfectly meritocratic system. Subtracting the merit benchmark isolates the rest: in the model, the index for local pupils is 0.28 at the university gate against a merit benchmark of 0.16, an excess of 0.12, positive in all 877 settings of the Revision 2.3 inequality run (`summary_inequality.json`).
*Check:* needs an ability measure independent of the examinations.

### B2. A condition for fairness at equal score

**9. A condition for fairness at equal score (derived).**
In the linear, normal version of the model solved exactly (Section 4.4), richer pupils are ahead at equal zhongkao score when
*(1−δ) + γ(1−λ) > (1+g)λ*,
where δ is fade, γ compounding, *g* senior-high growth and λ the reliability of the zhongkao (the share of score variance due to ability), with no link between ability and wealth (`ANALYTIC.md`). One consequence is striking: if the zhongkao measured ability perfectly (λ = 1), the condition could never hold, and poorer pupils would always be level or ahead at equal scores. Unfairness at equal scores therefore needs a noisy examination together with advantages that survive or compound. A positive link between ability and wealth pushes the result towards richer pupils. The condition says which unmeasured inputs decide the sign of the equal-score result, and that at equal score and equal ability richer pupils are ahead whenever any head start survives or compounds. This is the analytic counterpart of Sections 6.4 and 6.5. It also shows that the direction of S\* is a property of the model's assumptions, not an empirical result: with δ < 1 or γ > 0, as in every setting, it cannot be reversed (Section 7.6).
*Check:* each term is a target for the panel data in Section 8.

### B3. Equations that should be added

| Rank | Equation | Why it matters |
|---|---|---|
| 1 | Endogenous residential sorting | Neighbourhood wealth is fixed in the model; if families move to zones with good quota yields, quotas equalise less than the model suggests |
| 2 | Contest-success admission | Would make demand depend on closeness to the cut-off and produce an arms race |
| 3 | Tutoring choice valued by admission stakes | Would link take-up to the value of an elite place |
| 4 | Complementarity of tutoring with schooling | Tutoring gains rise with ability in the model but not with school quality |
| 5 | CES school–tutoring production | Diminishing returns matter where take-up is high |
| 6 | Tutoring productivity by school quality | Tutoring at a weak school compared with a strong one |
| 7 | Dynamic complementarity | Revision 2.3 adds a reduced form (`DYN_COMP`); the return to later inputs does not yet depend on early skill |
| 8 | Tutoring market equilibrium | Prices and supply are fixed; a restriction that changes price changes who can buy |
| 9 | Lifetime earnings value of admission | Needed to turn admission gaps into welfare losses |
| 10 | Cobb-Douglas production | Robustness to the additive form |
| 11 | Endogenous hukou or migration status | Non-local status is fixed in the model |
| 12 | Compensating channels after 15 (effort, school or teacher support that favours poorer pupils at equal score) | Every post-15 channel in the model favours richer pupils, so S\* > 1 is built in (Section 7.6); this is the test of whether it survives |


---

## Appendix C. Data and code availability

- Repository: github.com/TreyModels/atlas-of-education, branch `claude/guangzhou-2.4-spec-switches`.
- Model: `research/guangzhou-revision-1.6-home-input/gz_v5.py`.
- Revision 2.6 design and run: `research/guangzhou-revision-2.6/` (`rev26_common.py`, `rev26_sweep.py`, `test_rev26_switch.py`, `rev26_results_0_20480.csv`, `summary_rev26.json`, `sorting_losses_rev26_summary.json`, and `baked_in_check.py` / `baked_in_check.json` for which directions are fixed by assumption); Revision 2.7 stress test in `research/guangzhou-revision-2.7/` (`rev27_test.py`, `rev27_summary.json`). The 2.6 sweep ran in 865 seconds on an 8-core laptop.
- Revision 2.5 design and run: `research/guangzhou-revision-2.5/` (`rev25_sweep.py`, `run/rev25_results.csv`, `run/summary_rev25.json`, `run/sorting_losses_rev25_summary.json`, `run/RUN_MANIFEST.md`, checksums).
- Headline numbers (Sections 6.1–6.5, 6.7, 6.13): `research/guangzhou-revision-2.6/summary_rev26.json` and `sorting_losses_rev26_summary.json`. Section 6.12 (Revision 2.5): `paper/paper_numbers_rev25.json`.
- Earlier results cited: Revision 2.3 (`summary_fit4.json`, `paper_numbers.json`, `naive_vs_true_summary.json`, `identification_stats.json`); Revision 2.4 (`spec/phase2/summary_spec.json`, `spec/phase1/sobol_summary.json`); real-campus check (`phase3/summary_legacy.json`).
- Income evidence: `research/guangzhou-income/`. Source verification: `research/guangzhou-revision-2.5/part_c/PART_C_SEARCH.md`.
- Revision 2.7 stress test: `research/guangzhou-revision-2.7/` (`rev27_test.py`, `rev27_results.csv`, `rev27_summary.json`, `README.md`); defaults reproduce Revision 2.6 (`rev27_gate.txt`).
- Number and citation audits (December 2026): `PAPER_AUDIT_2026-12-04.md` on the project's message board, with corrections in the branch history.
- To rerun: `python3 test_rev26_switch.py 100` then `python3 rev26_sweep.py 0 20480 8`, `python3 summarize_rev26.py` and `python3 sorting_losses_rev26.py` in `research/guangzhou-revision-2.6/`.

---

## References

Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2009). Strategy-proofness versus efficiency in matching with indifferences: Redesigning the NYC high school match. *American Economic Review, 99*(5), 1954–1978.

Behaghel, L., de Chaisemartin, C., & Gurgand, M. (2017). Ready for boarding? The effects of a boarding school for disadvantaged students. *American Economic Journal: Applied Economics, 9*(1), 140–164. https://doi.org/10.1257/app.20150090

Bray, M. (1999). *The shadow education system: Private tutoring and its implications for planners.* Fundamentals of Educational Planning No. 61. UNESCO International Institute for Educational Planning.

Bray, M. (2024). Timescapes of shadow education: Patterns and forces in the temporal features of private supplementary tutoring. *Globalisation, Societies and Education, 22*(5), 890–903. https://doi.org/10.1080/14767724.2022.2143330

Bray, M., Kobakhidze, M. N., Liu, J., & Zhang, W. (2016). The internal dynamics of privatised public education: Fee-charging supplementary tutoring provided by teachers in Cambodia. *International Journal of Educational Development, 49*, 291–299. https://doi.org/10.1016/j.ijedudev.2016.04.003

Brehm, W. C., & Silova, I. (2014). Hidden privatization of public education in Cambodia: Equity implications of private tutoring. *Journal for Educational Research Online, 6*(1), 94–116.

Caplan, B. (2018). *The case against education: Why the education system is a waste of time and money.* Princeton University Press.

Cunha, F., & Heckman, J. J. (2007). The technology of skill formation. *American Economic Review, 97*(2), 31–47. https://doi.org/10.1257/aer.97.2.31

Dee, T., & Lan, X. (2015). The achievement and course-taking effects of magnet schools: Regression-discontinuity evidence from urban China. *Economics of Education Review, 47*, 128–142. https://doi.org/10.1016/j.econedurev.2015.05.007

Feenberg, D., & Coutts, E. (1993). An introduction to the TAXSIM model. *Journal of Policy Analysis and Management, 12*(1), 189–194. https://doi.org/10.2307/3325474

General Office of the CPC Central Committee & General Office of the State Council. (2021). *Opinions on further reducing the burden of homework and off-campus training for students in compulsory education* [关于进一步减轻义务教育阶段学生作业负担和校外培训负担的意见]. Issued 24 July 2021. https://www.gov.cn/zhengce/2021-07/24/content_5627132.htm

Guangzhou Admissions Office. (2026a). *2026年广州市中考志愿填报准时结束* [2026 zhongkao applications closed on time]. https://gzzk.gz.gov.cn/gkmlpt/content/10/10844/post_10844384.html

Guangzhou Admissions Office. (2026b). *关于做好2026年普通高中名额分配招生工作的通知* [Notice on 2026 quota allocation]. https://www.gz.gov.cn/xw/tzgg/content/mpost_10788681.html

Guangzhou Admissions Office. (2026c). *2026年广州市高中阶段学校招生考生报考范围一览表* [2026 application scope table], item 4. Reproduced in *New Express*: https://www.xkb.com.cn/articleDetail/495176

Guangzhou Admissions Office. (2026d). *2026年广州市普通高中名额分配电脑派位仪式顺利举行* [2026 quota-allocation lottery held]. https://gzzk.gz.gov.cn/gkmlpt/content/10/10809/post_10809606.html

Guangzhou Education Bureau. (2025, June 6). *2027年—2029年广州中考新政* [Zhongkao reform 2027–2029] (press release). https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10298282.html

Guangzhou Education Bureau. (2026). *2025年广州市教育事业发展统计公报* [2025 statistical bulletin of education]. https://jyj.gz.gov.cn/gk/sjtj/content/post_10855964.html

Guangzhou Municipal Government. (2026). *2026年广州市普通高中招生计划* [2026 general senior-high admissions plan]. http://www.gz.gov.cn/zwgk/zdlyxxgkzl/jy/content/mpost_4879108.html

Guangzhou Statistics Bureau. (2026, May 10). *2025年广州市国民经济和社会发展统计公报* [2025 statistical communiqué]. https://www.gz.gov.cn/zwgk/sjfb/tjgb/content/post_10804075.html

Guangzhou Statistics Bureau. (2026). Quarterly economic releases, Q1–Q3 2026 (per-capita disposable income). https://tjj.gz.gov.cn/

Guangzhou Statistics Bureau. (various years). *Guangzhou statistical yearbook* (2022 table 8-4; 2024 table 8-5; 2025 tables 8-1 to 8-9). https://tjj.gz.gov.cn/

Heckman, J. J., Tian, H., Zhang, Z., & Zhou, J. (2026). *Dynamic complementarity* (NBER Working Paper No. 34833). https://doi.org/10.3386/w34833

Hurun Research Institute. (2025). *2024 Hurun wealth report*. https://www.hurun.net/zh-CN/Info/Detail?num=WH4FGWHNVOMT

Jacob, B. A., Lefgren, L., & Sims, D. P. (2010). The persistence of teacher-induced learning. *Journal of Human Resources, 45*(4), 915–943. https://doi.org/10.3368/jhr.45.4.915

Jiang, C., Kim, D.-H., Wang, C., & Wang, J. (2019). Premises and challenges of high-stakes examinations: National Higher Education Entrance Examination mathematics test scores in China. *Journal of Applied Educational and Policy Research, 4*(1). https://doi.org/10.55370/jaepr.v4i1.768

Knudsen, A. B., et al. (2021). Colorectal cancer screening: An updated modeling study for the US Preventive Services Task Force. *JAMA, 325*(19), 1998–2011. https://doi.org/10.1001/jama.2021.5746

Liu, D., Morgan, W. J., Zhang, X., & Wu, W. (2024). Private tutoring before and after the "double-reduction" policy in China: Choices and rationale. *SAGE Open, 14*(2). https://doi.org/10.1177/21582440241255864

Liu, J., & Bray, M. (2025). Parental heuristics and demand for private tutoring: Continuities amidst changes brought by China's double-reduction policy. *International Journal of Educational Development, 119*, 103451. https://doi.org/10.1016/j.ijedudev.2025.103451

Loyalka, P., & Zakharov, A. (2016). Does shadow education help students prepare for college? Evidence from Russia. *International Journal of Educational Development, 49*, 22–30. https://doi.org/10.1016/j.ijedudev.2016.01.008

Morris, T. P., White, I. R., & Crowther, M. J. (2019). Using simulation studies to evaluate statistical methods. *Statistics in Medicine, 38*(11), 2074–2102. https://doi.org/10.1002/sim.8086

*Nanfang Daily* [南方日报]. (2026, May 13). *2026年广州普高名额分配计划31858个* [Guangzhou's 2026 senior-high quota allocation totals 31,858 places]. https://www.gd.gov.cn/gdywdt/dsdt/content/mpost_4896219.html

*New Express* [新快报]. (2026, May 19). Report on 2026 private senior-high fees, p. A16.

Nickow, A., Oreopoulos, P., & Quan, V. (2024). The promise of tutoring for PreK–12 learning: A systematic review and meta-analysis of the experimental evidence. *American Educational Research Journal, 61*(1), 74–107. https://doi.org/10.3102/00028312231208687

Nye, B., Konstantopoulos, S., & Hedges, L. V. (2004). How large are teacher effects? *Educational Evaluation and Policy Analysis, 26*(3), 237–257. https://doi.org/10.3102/01623737026003237

OECD. (2019). *PISA 2018 results (Volume II): Where all students can succeed.* OECD Publishing. https://doi.org/10.1787/b5fd1b8f-en

Park, A., Shi, X., Hsieh, C.-T., & An, X. (2015). Magnet high schools and academic performance in China: A regression discontinuity design. *Journal of Comparative Economics, 43*(4), 825–843. https://doi.org/10.1016/j.jce.2015.10.013

Rao, N., Yang, Y.-H., Gong, J., Su, Y., Perlman, M., Sun, J., Zhang, L., & Zhou, J. (2025). Regional disparities in family environments, preschool quality and early school attainment in China. *International Journal of Early Childhood, 57*(3), 731–754. https://doi.org/10.1007/s13158-025-00418-4

Reardon, S. F., Kasman, M., Klasik, D., & Baker, R. (2016). Agent-based simulation models of the college sorting process. *Journal of Artificial Societies and Social Simulation, 19*(1), 8. https://doi.org/10.18564/jasss.2993

Reardon, S. F., Baker, R., Kasman, M., Klasik, D., & Townsend, J. B. (2018). What levels of racial diversity can be achieved with socioeconomic-based affirmative action? Evidence from a simulation model. *Journal of Policy Analysis and Management, 37*(3), 630–657. https://doi.org/10.1002/pam.22056

Rivkin, S. G., Hanushek, E. A., & Kain, J. F. (2005). Teachers, schools, and academic achievement. *Econometrica, 73*(2), 417–458. https://doi.org/10.1111/j.1468-0262.2005.00584.x

Sieverding, M., Krafft, C., & Elbadawy, A. (2019). An exploration of the drivers of private tutoring in Egypt. *Comparative Education Review, 63*(4), 562–590. https://doi.org/10.1086/705383

*Southern Metropolis Daily* [南方都市报]. (2026, May 18). *2026年广州普高招生计划共101720个* [Guangzhou's 2026 general senior-high plan totals 101,720 places]. https://www.163.com/dy/article/KT7NKBD405129QAF.html

Sutherland, H., & Figari, F. (2013). EUROMOD: The European Union tax-benefit microsimulation model. *International Journal of Microsimulation, 6*(1), 4–26. https://doi.org/10.34196/ijm.00075

Wang, L., Jiang, D., Pang, J., Yang, C., Zhang, S., & Rozelle, S. (2024). Preschool quality and developmental outcomes of preschool children in rural China: Evidence from longitudinal and subgroup analyses. *Children and Youth Services Review, 166*, 107956. https://doi.org/10.1016/j.childyouth.2024.107956

Wei, Y. (2024). Household expenditure on education in China: Key findings from the China Institute for Educational Finance Research-Household Surveys. *ECNU Review of Education, 7*(3), 738–761. https://doi.org/10.1177/20965311241243389

Wei, Y. (2026). *2017～2025年中小学生校外培训参与、家庭投入与结构变化* [Off-campus tutoring participation, household investment, and structural change among primary and secondary students, 2017–2025]. Research Brief 2026 No. 16 (No. 320), 15 October 2026. China Institute for Educational Finance Research, Peking University.

Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances: Regression-discontinuity evidence from China. *China Economic Review, 55*, 143–167. https://doi.org/10.1016/j.chieco.2019.03.004

Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. *Economies, 14*(9), 415. https://doi.org/10.3390/economies14090415

Zhang, L. (2024). Can private tutoring improve academic performance? A meta-analysis based on 21 empirical studies. *Frontiers of Education in China, 19*(3), 335–353. https://doi.org/10.3868/s110-010-024-0018-8

Zhang, R., Huang, X., & Lü, H. (2012). 基于千户调查的广州城乡居民基尼系数分析 [Gini coefficients of Guangzhou urban and rural residents from a thousand-household survey]. *城市观察 [Urban Observation]*, 2012(2), 147–153. https://www.cnki.com.cn/Article/CJFDTotal-csgc201202019.htm

Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children's educational performance in contemporary China. *Chinese Sociological Review, 48*(1), 64–82. https://doi.org/10.1080/21620555.2015.1096193

Zhang, Z., An, N., & Chen, J. (2025). More is worse: The impact of private supplementary tutoring on middle school students' academic achievement. *Applied Economics, 57*(1), 106–119. https://doi.org/10.1080/00036846.2024.2386843
