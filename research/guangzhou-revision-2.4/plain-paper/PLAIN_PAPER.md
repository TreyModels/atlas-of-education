# Does Guangzhou's exam system find talented students from poorer families?

## A plain-language account of a simulation built from the rules up, and what it needs next

James W. Menefee III

Draft for discussion · Revision 2.4 · 4 December 2026

> **Draft status (remove before sending).** Items marked **[CONFIRM]** need Trey's confirmation. Items marked **[CHECK]** still need checking against original documents. Citations were checked against publisher records and abstracts, not full texts. Every number in this draft comes from a saved output file in the project repository; the file is named in the notes at the end.

---

## Summary

This paper asks a simple question about China's exam system, using Guangzhou as the case: **if a student genuinely belongs among the top tenth academically, does the system get that student into a top-tenth university, or does family background hold them back?**

The data that would answer this directly do not exist in public. Nobody outside the schools and exam authorities can follow the same pupils from the high-school entrance exam (the zhongkao, at about 15) to the university entrance exam (the gaokao, at about 18). So I built a simulation instead: a small computer model of a Guangzhou cohort that follows each simulated pupil through both exams under Guangzhou's actual admissions rules.

The model is short, under 300 lines of code. Most of the project's bulk is testing. Because many of the model's assumptions cannot yet be measured, I ran it more than twenty thousand times with different assumptions, kept only the runs that reproduce what we do know about Guangzhou, and then checked which conclusions survive across all of them and which depend on unknowns.

What the model says, under its stated assumptions:

1. **Family background matters a great deal before age 15.** Among the most able local pupils, about 56% from poorer families reach a selective university, against about 83% from richer families. Most of that gap is already in place before the zhongkao. In the model, the largest single source is what families provide at home, not private tutoring.
2. **Whether the gaokao is "fair at equal scores" depends on something nobody has measured.** If early advantages fade during senior high, poorer pupils with the same zhongkao score do as well as or slightly better than richer ones. If early advantages build on themselves, richer pupils pull ahead. No public Chinese dataset settles which happens.
3. **At equal scores and equal ability, richer pupils are ahead in every version of the model.** Their advantage is about 37% (typical case), and it never falls to zero.
4. **Tutoring explains a modest share of the gap** (about 9% in the typical case), and the model shows why ordinary statistical studies of tutoring in China often find no effect even where a real effect exists.
5. **Boarding narrows the gap slightly, and the 2021 tutoring restriction leaves no signal the model can detect** above ordinary year-to-year variation.

The model is a tool to plug data into, not a forecast. Its main use now is to show which missing facts matter most, so that expert judgment and new data can go where they will change the answer.

---

## 1. The question

Most of my students at a Guangzhou boarding school seem to believe the system is fair. I wanted to know whether it is fair **on its own terms**.

China's exams are designed to be impersonal: the score decides. A system that is fair on its own terms should pass a simple test. Take a student who genuinely belongs among the top tenth academically, and give that student the resources to compete at their own level. Does the system match them with a university in the top tenth? Or does family background, the socioeconomic baggage a student carries, hold them back?

I use two versions of this test throughout:

- **The same-score test.** Two pupils earn the same zhongkao score, one from a richer family and one from a poorer family. Do they have the same chance of reaching a selective university three years later?
- **The same-score, same-ability test.** As above, but the two pupils also started with the same underlying ability. This is the stricter test, because the same score can hide different paths: one pupil may have reached it with more help.

A "selective university" here means the top tenth of university places, the share of the cohort that a fixed number of top places can take. "Richer" and "poorer" mean the top 40% and bottom 40% of families by wealth. "Able" means the top tenth of starting ability.

---

## 2. Where the idea came from

The starting point was not Guangzhou. It was Cambodia and Egypt.

In the shadow education literature, Cambodia and Egypt are well-known cases. In Cambodia, teachers charge their own pupils for supplementary lessons (Bray, Kobakhidze, Liu & Zhang, 2016), and mastering the curriculum in practice requires both school and paid tutoring (Brehm & Silova, 2014). In Egypt, tutoring is so widespread in general secondary schools that teachers and students both put less into regular classes (Sieverding, Krafft & Elbadawy, 2019). I had known the Cambodian research for years.

My working idea was this. There is a certain amount of work a student must do to be competitive at the exam gates at their own level of ability: call it the exam-preparation burden. That burden has to be carried somewhere: in school, at home, or in paid tutoring. Policy changes where it is carried. In Cambodia, part of it moves out of the classroom and into paid lessons.

Guangzhou looked like the opposite experiment. In July 2021 the state restricted private tutoring for compulsory-stage pupils (the "Double Reduction" policy). Tutoring did not disappear, but it was pushed to the margins. Meanwhile, most senior-high pupils I teach board from Sunday night to Friday evening behind school gates. If the burden cannot go to the tutoring market, where does it go? Into the school, through long days and heavy weekend homework? Or into homes, where better-resourced families can still carry more of it?

I first tried to model that idea generally, as the same burden appearing in Cambodia and Guangzhou. I then narrowed it: rather than model a general theory, model what actually happens in Guangzhou. That meant the actual admissions rules, the actual hukou restrictions, the Double Reduction policy, how common boarding is, and how classes are re-sorted inside schools.

Before reading Mark Bray's "Timescapes" paper (Bray, 2022), I assumed that my boarders did very little tutoring: when I asked about weekends, they said they were not tutoring. When I walked through about fifty of my assumptions with someone who works in private tutoring in Guangzhou, she pointed me to the holidays. Demand had moved into the school breaks. That matched the temporal patterns Timescapes describes, and holiday tutoring became a separate part of the model. The same conversations revealed the top of the market: full-time one-to-one tutoring that can cost around ¥100,000 a month.

---

## 3. How the model was built

The model was built from the ground up, not deduced from a single theory. This section says plainly what was done, in what order, and where AI systems did the work.

**Step 1: The rules.** I collected the official documents that govern who goes where in Guangzhou: the 2026 senior-high admissions guide, the 2026 notice on quota places allocated to junior schools (zhibiao), the results of the 2026 quota lottery, the admissions question-and-answer guide, the rules for non-local (non-hukou) applicants, the national Double Reduction opinions, and the Guangdong university admissions regulations. AI systems searched for and translated these documents and extracted the numbers. **[CONFIRM which systems.]** Appendix B lists every document.

**Step 2: The numbers in those rules.** Where the rules give a number, the model uses it, for example: at least half of places at applicable public high schools go to junior-school quotas, and the non-local cap ranges from 8% to 18% of public places. Where documents gave counts, such as places and boarding beds at each school, I extracted them school by school. These counts are not perfect. My own school-by-school extraction totals 104,584 places and 92,738 beds, while the official totals are 101,720 places and 90,737 beds. The difference of about 2,000 to 3,000 is unresolved and documented.

**Step 3: The behaviour.** The rules say who is admitted. They do not say how families behave, how much tutoring helps, or whether early advantages fade. For those parts I drew on the economics and sociology of education literature, on my own observation, and on conversations with teachers and tutors. To check coverage, AI systems mapped the model against an inventory of 183 standard equations from that literature (Appendix C). The model implements 26 of them, 68 more can be tested on the simulated data, 11 are missing but relevant, and 78 are outside the model's scope (mostly because it stops at university admission and has no wages). **[CONFIRM which systems did the literature searches and the inventory mapping.]**

**Step 4: From assumptions to code.** I wrote the assumptions down in words. AI coding assistants turned them into Python. **[CONFIRM: Claude, ChatGPT/Codex.]** I do not have the mathematical training to check the code line by line myself, so the workflow was designed so that correctness did not depend on my reading it:

- Every new feature is switched off by default and, when switched off, reproduces the previous version exactly. Its effect is then measured by running the same simulated pupils with it on and off.
- Different AI systems reviewed each other's code. These reviews caught real errors, such as a boarding flag applied to the wrong pupils and some bonuses measured in the wrong units, and each was corrected and its effect measured and reported.
- Every number in the paper is read from a saved output file, never typed by hand.

**Step 5: From code to equations.** The code was written out as equations (Appendix A of the technical paper), so that a specialist can read the model without reading Python.

**Step 6: A formal check.** A simplified version of the model, in which everything is a straight line and every random part follows a bell curve, can be solved exactly with algebra. That solution was checked three ways: against a separate simple simulator (the signs agreed in 98% of 864 test cases), against the full model, and in Lean, a proof-checking program used by mathematicians. Lean confirms that the algebra of the simplified version contains no mistakes.

This step is a backstop, not a proof. It shows that the core logic is internally consistent. It does not show that the full simulation is right, and it says nothing about whether the assumptions are true about Guangzhou. I think more simulation work in education should take this extra step, and I would prefer a fully formalised system in time, but this one is not there.

**What AI did not do.** The research question, the fairness test, the choice of Guangzhou, the Cambodia-to-Guangzhou framing, the decision to model holiday tutoring separately, and the judgment of which assumptions are plausible are mine. AI systems did not choose the conclusions. All of them are read from saved runs, and where results contradicted earlier versions, the earlier versions were corrected in public.

---

## 4. Why a simulation, and why this kind

### 4.1 This is a standard policy tool

Simulation models of this kind are routine in public policy. They are used when a decision has to be made before the full data exist, or when you need to know what would happen under rules that have not been tried. Examples:

- **Taxes and benefits.** Governments and researchers simulate how a tax or benefit reform would change each household's income before it is passed. EUROMOD does this for every EU member state (Sutherland & Figari, 2013); in the United States, the NBER's TAXSIM model has long served the same purpose (Feenberg & Coutts, 1993).
- **School admissions.** When New York City redesigned its high-school match in the mid-2000s, the design choices were tested with simulations on real application data (Abdulkadiroğlu, Pathak & Roth, 2009).
- **Health.** The US Preventive Services Task Force's 2021 decision to start colorectal cancer screening at 45 rather than 50 drew on three independent simulation models of patient cohorts (Knudsen et al., 2021), because no trial can test every starting age.
- **Education sorting.** Reardon, Kasman, Klasik and Baker (2016) built a simulation of how US students sort into colleges by family resources. The same team later used it to ask how much diversity different admissions policies could achieve (Reardon et al., 2018).
- **Chinese admissions rules.** Formal models, though not simulations, have been used to analyse how China's "parallel" gaokao preference system changes who gets in (Chen & Kesten, 2017).

The Guangzhou model belongs to the last family: a model of who sorts where, and why.

### 4.2 Why this tool fits this question

The question needs three things at once:

1. **Following the same pupils through both exams.** Public data do not link zhongkao and gaokao records for the same pupils.
2. **Holding everything else equal while changing one thing.** For example: the same pupils, with and without boarding. Real pupils cannot be run twice.
3. **Seeing ability separately from scores.** The fairness test needs to know a pupil's underlying ability, which no exam measures without error.

The usual tools of comparative education, such as surveys, interviews, document analysis and regressions on survey data, are essential, and this model is built from their findings. But each needs data that do not exist here or cannot see all three things at once. A survey sees a pupil once. An interview cannot run the same pupil twice. A regression on observational data cannot separate a tutoring effect from the reasons families choose tutoring (Section 7.5 shows how badly this can go wrong).

A simulation can do all three, because every simulated pupil's ability, family background and path are known. Its weakness is equally clear: it only knows what it is told. The answer to that weakness is not to trust it, but to test it, which is what Sections 5 and 8 describe.

There are other modelling approaches. Statistical models estimated from administrative data would be better, if Guangzhou's linked records were available. I would use them, and this model is designed to take them (Section 9). Until then, a simulation is the right tool because it shows which missing facts matter and which do not.

### 4.3 Why "Monte Carlo"

"Monte Carlo" just means running a model many times with randomness built in and looking at the spread of results. Two kinds of randomness are involved here:

- **Within a run:** each simulated pupil has a random starting ability, family wealth, teacher quality and exam-day luck, as real pupils do. One run follows 40,000 pupils.
- **Across runs:** the assumptions themselves are uncertain. How much does home background add to a score? How fast do early advantages fade? Instead of guessing one value for each, I draw each unknown from a range, run the model, and repeat many times.

The result is not a single answer but a map: which conclusions hold whatever the unknowns are, and which flip depending on one or two of them.

---

## 5. Why so many simulations, and why most are thrown out

The model has 38 assumptions that are unmeasured or only partly measured (Appendix A lists all of them). I tried 20,480 different combinations, drawing each assumption from a wide range. Each combination simulated a cohort of 40,000 pupils. That is about 820 million simulated pupils in the main set of runs, before any of the checks.

Most of those combinations produce a Guangzhou that does not exist. A combination might have 70% of pupils buying tutoring, or family wealth explaining almost none of the variation in zhongkao scores. Such runs are thrown out. I kept only combinations that reproduce three things we know, at least roughly, about Guangzhou:

1. **Tutoring before the zhongkao:** 15% to 30% of pupils take part.
2. **Tutoring during senior high:** 20% to 40% of academic-track pupils take part.
3. **How much family wealth shows up in zhongkao scores:** between 8% and 17% of the variation in scores.

Only 735 of the 20,480 combinations (3.6%) pass all three. Everything reported as a result in this paper comes from those 735 (the "fitted" set). When I give a range, such as "1.15 to 1.68", it is the spread across those 735, from the 5th to the 95th percentile, not a statistical confidence interval for Guangzhou.

This filtering is honest about its limits. I measured how much each assumption was narrowed by it. The filter narrows tutoring demand a lot: the spread of holiday tutoring take-up shrinks by 63%. But it leaves the most important structural unknowns almost untouched, including how fast early advantages fade, whether early skill compounds, and how much the home adds. In other words, **three facts about tutoring rates cannot tell us how learning works.** That is why the main result in Section 7.2 is conditional, and why expert judgment and panel data matter more than more runs.

All the extra mathematics in the project exists to test assumptions: the sweeps, the paired comparisons, the repeat cohorts and the formal check. It is not extra theory. When real data narrow an assumption, the corresponding sweep shrinks or disappears.

---

## 6. What the model does, step by step

The whole model is one function that runs straight through six steps. Model names are given in brackets for readers who want to find them in the code (Appendix A gives the exact lines).

**Step 1. Build the cohort.** Create 40,000 pupils. Each lives in one of 300 junior-school neighbourhoods. Family wealth partly follows the neighbourhood, because richer families cluster (SEG). A share of pupils lack Guangzhou hukou (NONHUKOU); their families are on average less wealthy (NH_WEALTH). Each pupil gets a starting ability, weakly related to family wealth (TAL_WEALTH).

**Step 2. Build skill by age 15 and sit the zhongkao.** Skill at 15 is starting ability plus three advantages:
- what the family provides at home (HOME);
- the quality of junior-school teachers, which is somewhat better in richer neighbourhoods (TEACH_ZONE) and worse in the private (minban) schools that many non-local pupils attend (MINBAN_PEN);
- any gain from tutoring before the zhongkao (PRE_EFF), which richer families buy more often and which the 2021 restriction reduces (BAN_RED, BAN_GRAD).

The zhongkao score is that skill plus exam-day luck (NOISE).

**Step 3. The first gate.** Pupils are ranked by zhongkao score. Public academic high-school places (ACAD) go in score order, but non-local pupils can fill only a capped share of them (QUOTA). Non-local pupils who clear the score line but are shut out by the cap can take a private academic place if their family can afford it. Elite high-school places are filled partly through quota places reserved for each junior school (ZHIBIAO, with a minimum score, ZB_FLOOR) and partly by open ranking. In each high school the top eighth form a top-band class with better teaching and stronger peers (TOP_TEACH, PEER).

**Step 4. Senior high.** Three things happen to the head start from step 2. The parts that came from junior-school teachers and early tutoring fade at one rate (DECAY), and the part from home fades at another (HOME_FADE_RATIO). Day pupils keep receiving help from home, while boarders receive much less on weekdays (HOME_HS, BOARD_HOME; 84.6% of places have beds, BOARD_SHARE). Every pupil keeps learning (GROW). In some versions only underlying ability drives that growth; in others the skill a pupil already has at 15 also drives it, so early advantages compound (DYN_COMP).

**Step 5. Re-sorting and tutoring in senior high.** In senior 2, classes are re-sorted using recent performance and entrance rank (REBAND_PERF). Families decide on term-time and holiday tutoring (TERM_SHARE, HOL_SHARE). Richer families buy more. Families also buy more when their child is slipping below where the family "should" be, the fear of falling (INSURE), and when classmates are buying it (RHO_DEMAND). Day pupils tutor three times as often in term as boarders. A small wealthy group leaves regular classes for full-time private preparation (FT_SHARE, FT_EFF).

**Step 6. The second gate.** The gaokao score is skill at 18 plus tutoring gains (POST_EFF) plus exam-day luck. Some wealthier pupils gain an advantage through the art-exam route or the joint exam for Hong Kong, Macau and Taiwan residents (ART_SHARE, ART_BONUS, HK_SHARE, HK_BONUS). The top tenth of the whole cohort win a selective-university place.

That is the whole model.

---

## 7. What the model found

All numbers are from the 735 fitted runs and describe the model, not measured facts about Guangzhou. Where I say "typical", I mean the median run.

### 7.1 The gap among able pupils

Among local pupils in the top tenth of starting ability, **56.3% of those from poorer families reach a selective university, against 82.7% from richer families**, a typical gap of 26.3 percentage points.

### 7.2 Fair at equal scores? It depends on something unmeasured

At the same zhongkao score, richer pupils are typically about 5% more likely than poorer pupils to reach a selective university, and they are ahead in 64% of runs. That average hides the key finding, which is that **the answer depends on whether early advantages fade or compound during senior high**:

- Where early skill barely compounds (lowest third of runs), poorer pupils with the same entrance score do slightly *better*: the richer pupils' chance is 0.98 times theirs, and richer pupils are ahead in only 43% of runs.
- Where early skill compounds strongly (highest third), richer pupils pull ahead: 1.11 times the poorer pupils' chance, ahead in 83% of runs.

Why would poorer pupils ever do better at the same score? Because the same score means different things. A poorer pupil who reached a given score did it with less help, so on average they have more underlying ability than a richer pupil with the same score. If the richer pupil's extra help fades in senior high, the poorer pupil's greater ability shows through. If it compounds, it does not.

No public Chinese dataset currently measures which of these happens between the zhongkao and the gaokao. So the system neither clearly passes nor clearly fails the same-score test.

### 7.3 At equal scores and equal ability, richer pupils are always ahead

Take two pupils with the same zhongkao score **and** the same starting ability. Richer pupils are typically **37% more likely** to reach a selective university (range 15% to 68% across runs), and they are ahead in **all 735 runs**. The smallest advantage in any run is about 4%. This result does not depend on the unmeasured assumptions.

### 7.4 Where the gap forms

Most of the gap is in place before the first exam. Switching off one source at a time, on the same simulated pupils:

| Source switched off | Change in the 26.3-point gap |
|---|---|
| Home advantage (HOME) | narrows by 14.1 points; poorer able pupils gain 10.0 points |
| Better junior teachers in richer neighbourhoods (TEACH_ZONE) | narrows by 4.2 points |
| Tutoring before the zhongkao (PRE_EFF) | narrows by 1.2 points |

The second gate is not neutral either. Removing senior-high tutoring, full-time private preparation and the art and Hong Kong routes together cuts the richer pupils' advantage at equal score and ability from 37% to 23%.

### 7.5 Tutoring: a modest share, and why studies often miss it

Switching off tutoring's learning effect, so that families still buy it but it teaches nothing, typically narrows the gap by 2.4 points, about 9% of it (range −1.3 to +6.0 points). If richer families also buy much better tutoring per hour, that share rises to about 16%. Because university places are fixed, a richer pupil's tutoring gain displaces someone else: the typical poorer able pupil loses 1.3 points of chance to it. (A note on this comparison: switching off tutoring's effect can also shift some later choices in the model, so it is approximate. It is not exactly "the same purchases with no effect". A fuller check is under way.)

The model also explains a puzzle in the literature. Chinese observational studies often find that tutoring has no effect or a negative one (Zhang & Xie, 2016; Zhang, L., 2024; Zhang, Z., An & Chen, 2025). In the simulated data, the true benefit of senior-high tutoring is always positive (typically +0.064 of a standard deviation, a common unit meaning roughly how far a typical pupil's score sits from the average). Yet a standard regression of gaokao scores on tutoring, controlling for zhongkao scores, typically finds −0.010 and comes out zero or negative in 58% of runs. The reason is selection: in senior high, families buy tutoring partly because their child is slipping. The regression mistakes "pupils who were slipping" for "pupils whom tutoring hurt".

### 7.6 Boarding

If every academic pupil were a day pupil, the gap would typically be 2.1 points wider (range 0.05 to 8.9). In the model, boarding narrows inequality slightly because it limits how much extra help richer homes can add on weekdays.

### 7.7 The 2021 tutoring restriction

The restriction on tutoring before the zhongkao produces no effect the model can distinguish from chance. Its typical effect on the gap is −0.24 points (range −3.0 to +2.3). When 64 runs were each repeated on nine fresh cohorts, the sign of the effect flipped between cohorts in 63 of the 64. The effect is smaller than the ordinary variation between one year's cohort and the next. This is a statement about the model: because tutoring before the zhongkao is a small part of the gap (Section 7.4), even a large cut in it changes little.

### 7.8 Non-local pupils

In the typical run, non-local pupils are a quarter of the cohort and have the same starting ability as local pupils, but less family wealth, weaker junior schools and the cap on public places. Of the most able pupils, **72% of local pupils reach a selective university against 61% of non-local pupils.** The poorer half of able non-local pupils reach one at 48%, against 81% for the richer half of able local pupils. Across all non-local pupils, typical destinations are: 32% public academic high school, 11% private academic, 15% shut out by the cap despite clearing the score line, and 40% below the line.

This connects to something I see in class. The 5% to 10% of my students who come from outside Guangzhou often seem exceptionally strong. In the model's terms, they are the survivors of several filters: staying in Guangzhou through junior high, overcoming weaker junior schools, and clearing a capped gate. That is a hypothesis the model can test directly, but I have not yet reported it **[possible addition: ability distribution of admitted non-local pupils]**.

### 7.9 Class re-sorting in senior 2

Re-sorting classes in senior 2 by recent performance, holding teachers fixed, typically helps able poorer pupils slightly (+0.8 points) and narrows the gap by 0.4 points. An earlier figure that bundled re-sorting with a change in how teachers are assigned now shows both groups gaining (poorer +3.3, richer +4.1 points), so that bundled change slightly widens the gap. In both versions the range across runs includes zero, and most of the bundled effect comes from the teacher change, not the re-sorting.

### 7.10 Do the stylised schools matter?

The model normally uses 60 stylised public high schools. Replacing them with Guangzhou's 216 real campuses (plans and boarding beds from the 2026 admissions guide, at full cohort size of 151,000) changes almost nothing. Able poorer pupils reach a selective university at 56.7% against 56.4%, and able richer pupils at 82.6% in both.

---

## 8. What changed in Revision 2.4, and the new mechanisms from the literature

Revision 2.4 tested four mechanisms suggested by published studies. Each was added as a switch that is off by default, and each was tested on the same simulated pupils with the switch on and off, across all 20,480 combinations, with repeat cohorts to separate real effects from chance. Results are for the 708 runs that pass the fit and a new check that the hukou cap is feasible.

| Mechanism added | Basis | Effect in the model |
|---|---|---|
| **Non-cognitive habits** affect learning, and senior-high tutoring is allowed to *hurt* (fatigue, school time wasted) | assumption; literature on mixed tutoring effects | Same-score result moves by +0.003, smaller than the variation between cohorts (0.016). No meaningful change. |
| **A quality floor:** the cheapest tutoring, bought by poorer families, teaches nothing | Loyalka and Zakharov (2016): in Russia, shadow education helped high achievers, and low achievers tended to use lower-quality programmes | Gap widens slightly; able poorer pupils lose about 0.25 points. Consistent in 91% of runs. |
| The same floor, but by **ability** (weak pupils gain nothing) | same | No effect at all: in the model, almost no low-ability pupils are on the academic track, so the rule never applies. **[Decision needed: drop or redefine.]** |
| **Boarding pays off late, for able poorer pupils** | Behaghel, de Chaisemartin and Gurgand (2017): in a French boarding-school lottery, maths gains appeared only after two years, mainly among stronger pupils | The clearest effect. Richer pupils' advantage at equal scores shrinks by about 2 percentage points; able poorer pupils gain about 1 point. Same direction in 99.6% of runs, and holds at full cohort size. |
| **Dynamic complementarity:** higher skill at 15 makes later schooling and tutoring more productive | Cunha and Heckman (2007); Heckman, Tian, Zhang and Zhou (2026) | Tiny and inconsistent. |
| All four together | | Richer pupils' advantage at equal scores shrinks by about 1 point; poorer able pupils gain 0.3 points, richer lose 0.8. The direction varies across runs. |

**Which unknowns matter most?** A separate analysis varied every input at once across 4,096 combinations and measured how much of the variation in each result each input explains. For the same-score result, the largest were:
- how fast early advantages fade (about 23%);
- whether early skill compounds (17%);
- home advantage (16%);
- exam-day luck (15%);
- the junior-teacher gap between richer and poorer neighbourhoods (13%).

For the same-score, same-ability result, home advantage alone accounts for about 47%. The policy mechanisms rank well below these. These shares are approximate.

The lesson is that the answer depends far more on how learning works between 15 and 18 than on any single policy. That is where expert judgment and panel data would do the most good.

---

## 9. How I checked I wasn't fooling myself

| Check | What it guards against | Result |
|---|---|---|
| Each new feature off by default reproduces the previous version exactly | silently changing old results | passed for every revision; Revision 2.4 reproduces 2.3 exactly (difference 0.0) |
| Paired comparisons: same simulated pupils, one switch changed | mistaking chance for an effect | used for every reported effect |
| Repeat cohorts (5, 9, 10, 50 and 100 fresh cohorts per run) | one unlucky cohort driving a result | the 2.4 effects hold; the tutoring restriction does not |
| Full cohort size (151,000 pupils) vs 40,000 | small samples distorting results | no material difference |
| Real campuses (216) vs stylised schools (60) | simplified schools driving results | differences under 0.3 points |
| Simplified version solved exactly, compared with simulation | code not doing what the maths says | signs agree in 98% of 864 test cases |
| Lean proof check of the simplified algebra | algebra mistakes | passed (covers the simplified version only) |
| Regressions run on simulated pupils with a known true effect | trusting observational methods blindly | standard regressions often get the sign wrong (Section 7.5) |
| Cross-review by different AI systems | coding errors | caught a misapplied boarding flag and mis-scaled bonuses; corrected and their effects reported |
| Fixed random seeds, saved outputs, checksums | irreproducible or hand-typed numbers | all runs reproducible; every number read from saved files |
| Screening threshold varied (0.80 to 0.95, and none) | the feasibility filter driving results | answers unchanged |

---

## 10. What would settle it

The model is designed to take data and expert judgment. Three kinds would change its answers most.

**Data that follow the same pupils over time.** The China Family Panel Studies and the China Education Panel Survey (access approved or pending) can show whether early advantages fade or compound across adolescence, the largest unknown. Neither covers the zhongkao-to-gaokao step itself, holiday tutoring among boarders after 2021, or full-time one-to-one preparation. Linked zhongkao and gaokao records held by schools would settle the central question directly.

**Expert judgment on the open guesses.** Appendix A marks each assumption as a rule, a literature-based range, an informant estimate or an open guess. The open guesses most worth an expert's view are:
- how effective holiday tutoring is, and whether it differs by format (large class, small group, one-to-one, full-time);
- whether cheap tutoring has a quality floor;
- whether early advantages from home, teaching and tutoring fade at different rates;
- how much boarding changes weekday family influence;
- how much exam-day luck moves a pupil's rank.

**A note on what the model leaves out.** It stops at university admission. It does not model vocational education except as an exit from the academic track, wages, retaking the gaokao (which wealthier families can more easily afford, so the model may understate inequality), or how families change where they live in response to quota rules.

---

## 11. Limits

Every result in this paper is a statement about a model under stated assumptions. The model is stylised. Its schools, pupils and behaviour are simplified, even where its admissions rules follow official documents. The fitted ranges are not confidence intervals for Guangzhou. The fit narrows tutoring demand but not how learning works. Some institutional counts in my own extraction differ from official totals by about 2,000 to 3,000 places and beds, and this is unresolved. The formal proof covers only a simplified version. Several citations and the AI-use details in this draft are still being confirmed.

---

## Appendix A. Complete inventory of assumptions

**How to read this table.** Each row is one input to the model.
- **Status** says what the value rests on:
  - **Rule:** taken from an official Guangzhou or Guangdong document.
  - **Literature:** range set from published studies, though the studies do not measure this exact quantity in Guangzhou.
  - **Informant:** from teachers, tutors or my own observation.
  - **Open guess:** unmeasured, awaiting expert review or data.
  - **Design:** a modelling choice.
- **Fit** says whether the three-target filter narrowed it.
- **Code** gives the line in `gz_v5.py` (repository commit cfed86f) where it acts.
- **Eq.** gives the equation number in the technical paper's Appendix A. That appendix cites line numbers from an earlier version of the file; the lines below are current.

"SD" is a standard deviation of skill or score: roughly, how far a typical pupil sits from the average.

### A1. The cohort and families (step 1)

| Input (code name) | Plain meaning | Value or range | Basis | Status | Fit | Code | Eq. |
|---|---|---|---|---|---|---|---|
| Cohort size (`n`) | simulated pupils per run | 40,000 (151,000 in checks) | real 2026 cohort ≈151,000 candidates | Design | — | L92 | — |
| Neighbourhood sorting (`SEG`) | how strongly family wealth follows the neighbourhood | 0.6 | assumption | Open guess | — | L100 | N1 |
| Ability–wealth link (`TAL_WEALTH`) | how strongly starting ability is related to family wealth | 0–0.3 | assumption | Open guess | slight | L102–104 | N1 |
| Junior schools (`N_JUNIOR`) | number of neighbourhood junior schools | 300 | stylised | Design | — | L96–98 | N1 |
| Non-local share (`NONHUKOU`) | share of cohort without Guangzhou hukou | 10%–40% | author saw 10–20% in one elite school; range widened | Informant / open guess | no | L99 | N1 |
| Non-local wealth (`NH_WEALTH`) | how much less wealthy non-local families are on average | 0 to −0.6 | assumption | Open guess | no | L100 | N1 |
| Non-local ability (`NH_TALENT`) | whether lower wealth also lowers non-local pupils' starting ability | no (same ability) | assumption | Design | — | L103 | N1 |
| Income scale (`MED_INCOME`) | typical family income | ¥200,000/yr | assumption | Open guess | — | L101 | N1 |

### A2. Skill by age 15 and the zhongkao (step 2)

| Input (code name) | Plain meaning | Value or range | Basis | Status | Fit | Code | Eq. |
|---|---|---|---|---|---|---|---|
| Home advantage (`HOME`) | how much family resources add to skill at 15 | 0–0.3 SD per SD of wealth | assumption; **a key driver** | Open guess | barely | L137 | N4 |
| Junior teacher spread (`TEACH_SD`) | how much teacher quality varies | 0.15–0.45 SD | teacher-effect literature 0.17–0.50 SD | Literature | no | L113 | N2 |
| Neighbourhood teacher gap (`TEACH_ZONE`) | how much better junior teachers are in richer areas | 0–0.25 | assumption | Open guess | no | L113 | N2 |
| Minban penalty (`MINBAN_PEN`) | weaker teaching in private schools attended by non-local pupils | 0–0.3 SD | assumption | Open guess | no | L115 | N2 |
| Pre-zhongkao tutoring take-up (`PRE_SHARE`) | share of families who would buy tutoring with no restriction | 20%–60% | national survey (CIEFR 2017: 36%); informants | Literature / informant | yes, partly | L118 | N3 |
| Restriction strength (`BAN_RED`) | how much the 2021 Double Reduction policy cut pre-zhongkao tutoring | 0%–60% | policy is official; its effect is unmeasured | Open guess | no | L117 | N3 |
| Who complies (`BAN_GRAD`) | whether poorer families comply more | 0–1 | motivated by Liu et al. (2024), Liu & Bray (2025), Yang (2026); not estimated | Literature-motivated guess | no | L117 | N3 |
| Pre-zhongkao tutoring gain (`PRE_EFF`) | how much tutoring raises the zhongkao score | 0–0.15 SD | Chinese estimates mostly small, null or negative | Literature | no | L142 | N4 |
| Tutoring helps abler pupils more (`TUT_TAL_SLOPE`) | whether tutoring gains rise with ability | 0–1 | assumption | Open guess | no | L106, L133 | N4 |
| Richer families get better tutoring (`EFF_SLOPE`) | whether gains per hour rise with wealth | 0 (0.5, 0.75 in checks) | 0.5 gives a 3:1 ratio, close to a 3.2× spending gap in Wei (2026) | Literature-motivated | — | L133 | N4 |
| Exam-day luck (`NOISE`) | how much a score differs from true skill on the day | 0.25–0.5 SD | assumption | Open guess | no | L146, L252, L329 | N4 |

### A3. The first gate: high-school admission (step 3)

| Input (code name) | Plain meaning | Value or range | Basis | Status | Fit | Code | Eq. |
|---|---|---|---|---|---|---|---|
| Academic places (`ACAD`) | share of cohort given a public academic place | 45%–70% | informant ≈50%; earlier reports 60–70%; official 2026: 101,720 places for ≈151,000 candidates | Rule / informant | no | L149–151 | N5 |
| Non-local cap (`QUOTA`) | maximum share of public places open to non-local pupils | 8%–20% | 2026 rules: 8–15% core districts, 8–18% outer; up to 20% from 2027 | Rule | no | L150 | N5 |
| Private place cost (`PRIVATE_COST`) | yearly cost of a private academic place | ¥75,000 | assumption | Open guess | — | L154 | N6 |
| Affordability (`AFFORD`) | share of income a family will pay for a private place | 40% | assumption | Open guess | — | L154 | N6 |
| Elite places (`ELITE`) | share of cohort in elite high schools | 10% | assumption | Design | — | L171 | N7 |
| Quota places (`ZHIBIAO`) | share of elite places reserved for each junior school's local pupils | 30%–60% | 2026 rule: at least 50%; range straddles it | Rule | no | L172–180 | N7 |
| Quota minimum score (`ZB_FLOOR`) | score floor for quota places | top 20%–40% | rule requires a floor; level assumed | Rule (level guessed) | no | L173 | N7 |
| High schools (`N_HS`, `HS_CLASS`) | number of public high schools; class size | 60; 50 | stylised (216 real campuses in check) | Design | — | L190–197, L222 | N9–N10 |
| School quality (`SCHOOL_VA`) | value added by a regular school (elite: double) | 0–0.5 SD | Chinese studies 0–0.20 SD (Park et al. 2015; Dee & Lan 2015), widened | Literature | no | L212 | N9 |
| Top-band class (`TOP_BAND`) | share of each school in the top class band | one-eighth | assumption | Open guess | — | L220 | N10 |
| Top-band teaching (`TOP_TEACH`) | extra teaching quality in the top band | 0.1–0.35 | Wu et al. (2019): magnet classes +0.435 SD | Literature | no | L234, L260 | N10 |
| Top-band peers (`PEER`) | peer advantage in the top band | 0.1–0.35 | Wu et al. (2019) | Literature | no | L235, L265 | N10 |

### A4. Senior high (step 4)

| Input (code name) | Plain meaning | Value or range | Basis | Status | Fit | Code | Eq. |
|---|---|---|---|---|---|---|---|
| Fade of early advantages (`DECAY`) | how much of the teacher and early-tutoring head start fades by senior high | 0%–90% | unmeasured; **the most influential unknown** | Open guess | no | L249 | N11 |
| Fade of home advantage (`HOME_FADE_RATIO`) | home advantage fades at this fraction of the rate above | 0–1 | assumption | Open guess | no | L136, L249 | N11 |
| Continuing home help (`HOME_HS`) | how much home help in senior high offsets fading, for day pupils | 0–1 | assumption | Open guess | no | L248 | N11 |
| Boarders' home help (`BOARD_HOME`) | boarders' weekday home help as a share of day pupils' | 0–0.5 | assumption | Open guess | no | L248 | N11 |
| Boarding share (`BOARD_SHARE`) | share of academic pupils who board | 84.6% | 2026 official inventory: beds per planned place (capacity, not occupancy) | Rule | — | L239 | N11 |
| Senior-high learning (`GROW`) | how much pupils learn in senior high | 0.25–0.75 | assumption | Open guess | no | L249 | N11 |
| Compounding (`DYN_COMP`) | whether skill at 15 itself drives later growth | 0–1 | assumption; what Cunha and Heckman (2007) call self-productivity | Open guess | no | L240–245 | N11 |
| Senior teacher spread (`HS_TEACH_SD`) | variation in senior-high teachers | same as junior | tied by design | Design | — | L227 | N10 |
| Non-cognitive habits (`N_WEIGHT`) | learning gain from study habits and persistence | 0 (0–0.2 in Revision 2.4) | illustrative guess | Open guess | — | L249 | — |

### A5. Re-sorting and senior-high tutoring (step 5)

| Input (code name) | Plain meaning | Value or range | Basis | Status | Fit | Code | Eq. |
|---|---|---|---|---|---|---|---|
| Senior-2 re-sorting (`REBAND`, `REBAND_PERF`) | classes re-sorted on recent performance (weight) vs entrance rank | on; weight 0–0.5 | informant: classes are re-sorted | Informant | no | L253–264 | N12 |
| Term tutoring (`TERM_SHARE`) | term-time tutoring take-up for boarders (day pupils ×3) | 2%–15% | informant and observation | Informant | slightly | L271–272 | N13 |
| Holiday tutoring (`HOL_SHARE`) | holiday tutoring take-up | 5%–60% | Wei (2024): 39.6% in first-tier senior highs before 2021, as a ceiling | Literature | **yes, strongly** (spread cut 63%) | L281 | N13 |
| Fear of falling (`INSURE`) | families buy more when the child slips below the family's position | 0–2 | informant mechanism | Informant / open guess | no | L279–281 | N13 |
| Classmate effect (`RHO_DEMAND`) | families buy more when classmates do | 0–1 | assumption | Open guess | slightly | L283–296 | N14 |
| Senior-high tutoring gain (`POST_EFF`) | gaokao gain per term or holiday of tutoring | 0–0.1 SD (−0.05 to 0.1 in Revision 2.4) | literature mixed, near zero | Literature | no | L325 | N15 |
| Full-time prep share (`FT_SHARE`) | share of cohort leaving regular class for full-time private preparation | 0%–5% | practitioner estimate ≈5% | Informant | no | L299–302 | N15 |
| Full-time prep cost (`FT_COST`) | yearly cost | ¥140,000 | informants: ¥60–80k per semester | Informant | — | L299 | N15 |
| Full-time prep effect (`FT_EFF`) | gain or loss vs staying in class | −0.2 to +0.3 SD | sign unknown | Open guess | no | L305, L328 | N15 |

### A6. The second gate (step 6)

| Input (code name) | Plain meaning | Value or range | Basis | Status | Fit | Code | Eq. |
|---|---|---|---|---|---|---|---|
| Art route (`ART_SHARE`, `ART_BONUS`) | share on the art-exam route; score advantage it gives | 0%–6%; 0.3–1.2 SD | informants | Informant / open guess | no | L336–342 | N16 |
| Hong Kong/Macau/Taiwan route (`HK_SHARE`, `HK_BONUS`) | share eligible (top 30% wealth); advantage | 0%–2%; 0.5–1.5 SD | informants | Informant / open guess | no | L332–342 | N16 |
| Selective places | top tenth of cohort | 10% | definition of the test | Design | — | L344 | N17 |

### A7. Revision 2.4 switches (off in the main results)

| Input (code name) | Plain meaning | Range tested | Basis | Code |
|---|---|---|---|---|
| Quality floor (`QF_CUT`, `QF_BASIS`) | below a wealth (or ability) cut-off, senior-high tutoring teaches nothing | 0–0.4 | Loyalka & Zakharov (2016) | L317–319, L326–327 |
| Late boarding gain (`BOARD_LAG`) | able, poorer boarders gain by the gaokao; nothing in senior 1 | 0–0.15 SD | Behaghel et al. (2017) | L313–314, L328 |
| Dynamic complementarity (`COMP_INV`) | higher skill at 15 makes senior-high teaching and tutoring more productive | as drawn | Cunha & Heckman (2007); Heckman et al. (2026) | L306–311 |

**Counts.**
- **Rule:** academic places, non-local cap, quota share and floor, boarding share.
- **Literature:** teacher spread, school quality, top-band teaching and peers, tutoring effects, holiday tutoring ceiling, pre-zhongkao take-up.
- **Informant:** class re-sorting, term tutoring, full-time preparation, alternative routes, fear of falling.
- **Open guesses:** everything else, including the four that matter most: fade, compounding, home advantage and exam-day luck.

---

## Appendix B. Official documents used

| Document | Issuer and date | What the model takes from it |
|---|---|---|
| Opinions on further reducing the burden of homework and off-campus training for students in compulsory education [关于进一步减轻义务教育阶段学生作业负担和校外培训负担的意见] | General Office of the CPC Central Committee and General Office of the State Council, July 2021 | the existence and scope of the tutoring restriction before the zhongkao (BAN_RED) |
| Notice on quota allocation for ordinary senior high schools in 2026 | Guangzhou Admissions Office, 2026 (jyj.gz.gov.cn/gk/zfxxgkml/ywgz/zsks/content/post_10788402.html) | at least 50% of applicable public high-school plans allocated to junior schools (ZHIBIAO); eligibility rules |
| Results of the 2026 quota allocation lottery | Guangzhou Admissions Office, 12 May 2026 (gzzk.gz.gov.cn/zkzz/zkxx/zkzx/content/post_10809606.html) | 31,858 allocated places; 115,739 eligible pupils; 491 receiving junior schools |
| 2026 guide to senior secondary school applications | Guangzhou Admissions Office, 18 May 2026 (gzzk.gz.gov.cn/zkzz/zkxx/zkzx/content/post_10816550.html) | school-by-school plans, boarding beds and cutoffs (216 campuses); boarding share 84.6% |
| 2026 senior-high application and admission Q&A | Guangzhou Admissions Office, 14 May 2026 (gzzk.gz.gov.cn/zwgk/tzwj/content/post_10811630.html) | batch order, eligibility details |
| Non-local admission cap notice | Guangzhou zhongkao authority, 2026 (gzzk.gz.gov.cn/gkmlpt/content/10/10910/post_10910997.html) | non-local cap of 8% to 18% of public places by district (QUOTA) |
| 2026 regulations for admission to ordinary universities in Guangdong | Guangdong Education Examination Authority, 2026 | the second gate's structure; simplified to a fixed top-tenth proxy |
| China Institute for Educational Finance Research household surveys, 2017–2023 | Peking University (CIEFR) | national tutoring participation: 36.1% (2017) falling to 13.5% (2023), used to bound pre-zhongkao take-up |

**[CHECK: confirm all URLs resolve and that the non-local cap figures match the 2026 notice; add the rules on non-local eligibility for the zhongkao and gaokao once verified.]**

---

## Appendix C. Where to find everything

- **Model:** `research/guangzhou-revision-1.6-home-input/gz_v5.py`. One function, `run()`, lines 91–349.
- **Every input, its range and its basis:** `research/guangzhou-revision-2.4/PARAMETER_PROVENANCE.md`.
- **Evidence audit (what each cited study does and does not show):** `research/guangzhou-revision-2.4/EVIDENCE_AUDIT.md`.
- **Technical paper, with all equations and the 183-equation inventory:** treymodels.github.io/atlas-of-education/guangzhou-explorer/paper.html.
- **Interactive dashboard:** treymodels.github.io/atlas-of-education/guangzhou-explorer/.
- **Revision 2.4 runs:** `research/guangzhou-revision-2.4/spec/` (summaries, checksums, logs).
- **Number sources for this paper:** `summary_fit4.json`, `paper_numbers.json`, `naive_vs_true_summary.json`, `identification_stats.json` (Revision 2.3 fitted results); `summary_spec.json` and `sobol_summary.json` (Revision 2.4); `summary_legacy.json` (Section 7.9–7.10).

---

## References

Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2009). Strategy-proofness versus efficiency in matching with indifferences: Redesigning the NYC high school match. *American Economic Review*, 99(5), 1954–1978.

Behaghel, L., de Chaisemartin, C., & Gurgand, M. (2017). Ready for boarding? The effects of a boarding school for disadvantaged students. *American Economic Journal: Applied Economics*, 9(1), 140–164. doi:10.1257/app.20150090

Bray, M. (2022). Timescapes of shadow education: Patterns and forces in the temporal features of private supplementary tutoring. *Globalisation, Societies and Education*. doi:10.1080/14767724.2022.2143330

Bray, M., Kobakhidze, M. N., Liu, J., & Zhang, W. (2016). The internal dynamics of privatised public education: Fee-charging supplementary tutoring provided by teachers in Cambodia. *International Journal of Educational Development*, 49, 291–299. doi:10.1016/j.ijedudev.2016.04.003

Brehm, W. C., & Silova, I. (2014). Hidden privatization of public education in Cambodia: Equity implications of private tutoring. *Journal for Educational Research Online*, 6(1), 94–116.

Chen, Y., & Kesten, O. (2017). Chinese college admissions and school choice reforms: A theoretical analysis. *Journal of Political Economy*, 125(1), 99–139. doi:10.1086/689773

Cunha, F., & Heckman, J. J. (2007). The technology of skill formation. *American Economic Review*, 97(2), 31–47. doi:10.1257/aer.97.2.31

Dee, T., & Lan, X. (2015). The achievement and course-taking effects of magnet schools: Regression-discontinuity evidence from urban China. *Economics of Education Review*, 47, 128–142.

Feenberg, D., & Coutts, E. (1993). An introduction to the TAXSIM model. *Journal of Policy Analysis and Management*, 12(1), 189–194. doi:10.2307/3325474

Heckman, J. J., Tian, Y., Zhang, Z., & Zhou, J. (2026). *Dynamic complementarity* (NBER Working Paper 34833). doi:10.3386/w34833

Knudsen, A. B., et al. (2021). Colorectal cancer screening: An updated modeling study for the US Preventive Services Task Force. *JAMA*, 325(19), 1998–2011. doi:10.1001/jama.2021.5746

Liu, D., Morgan, W. J., Zhang, X., & Wu, W. (2024). Private tutoring before and after the "double-reduction" policy in China: Choices and rationale. *SAGE Open*, 14(2). doi:10.1177/21582440241255864

Liu, J., & Bray, M. (2025). Parental heuristics and demand for private tutoring: Continuities amidst changes brought by China's double-reduction policy. *International Journal of Educational Development*, 119, 103451. doi:10.1016/j.ijedudev.2025.103451

Loyalka, P., & Zakharov, A. (2016). Does shadow education help students prepare for college? Evidence from Russia. *International Journal of Educational Development*, 49, 22–30. doi:10.1016/j.ijedudev.2016.01.008

Morris, T. P., White, I. R., & Crowther, M. J. (2019). Using simulation studies to evaluate statistical methods. *Statistics in Medicine*, 38(11), 2074–2102. doi:10.1002/sim.8086

Park, A., Shi, X., Hsieh, C.-T., & An, X. (2015). Magnet high schools and academic performance in China: A regression discontinuity design. *Journal of Comparative Economics*, 43(4), 825–843.

Reardon, S. F., Kasman, M., Klasik, D., & Baker, R. (2016). Agent-based simulation models of the college sorting process. *Journal of Artificial Societies and Social Simulation*, 19(1), 8. doi:10.18564/jasss.2993

Reardon, S. F., Baker, R., Kasman, M., Klasik, D., & Townsend, J. B. (2018). What levels of racial diversity can be achieved with socioeconomic-based affirmative action? Evidence from a simulation model. *Journal of Policy Analysis and Management*, 37(3), 630–657. doi:10.1002/pam.22056

Sieverding, M., Krafft, C., & Elbadawy, A. (2019). An exploration of the drivers of private tutoring in Egypt. *Comparative Education Review*, 63(4), 562–590. doi:10.1086/705383

Sutherland, H., & Figari, F. (2013). EUROMOD: The European Union tax-benefit microsimulation model. *International Journal of Microsimulation*, 6(1), 4–26.

Wei, Y. (2024). Household expenditure on education in China: Key findings from the China Institute for Educational Finance Research-Household Surveys. *ECNU Review of Education*, 7(3). doi:10.1177/20965311241243389

Wei, Y. (2026). *Off-campus tutoring participation, household investment, and structural change among primary and secondary students, 2017–2025.* China Institute for Educational Finance Research, Peking University.

Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances: Regression-discontinuity evidence from China. *China Economic Review*, 55, 143–167. doi:10.1016/j.chieco.2019.03.004

Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. *Economies*, 14(9), 415. doi:10.3390/economies14090415

Zhang, L. (2024). Can private tutoring improve academic performance? A meta-analysis based on 21 empirical studies. *Frontiers of Education in China*, 19(3), 335–353.

Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children's educational performance in contemporary China. *Chinese Sociological Review*, 48(1), 64–82.

Zhang, Z., An, N., & Chen, J. (2025). More is worse: The impact of private supplementary tutoring on middle school students' academic achievement. *Applied Economics*, 57(1), 106–119.

Official documents are listed in Appendix B.
