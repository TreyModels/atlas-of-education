# Other questions this model can answer (9 December 2026)

The paper asks one question: does a pupil in the top tenth of starting ability reach a selective university seat,
whatever their family's wealth? The model can answer many more. Each of the 342 retained settings simulates
40,000 pupils, and for every pupil it records about 50 quantities. A researcher can clone the repository, point an
AI assistant at `research/guangzhou-revision-1.6-home-input/gz_v5.py` and ask.

Everything below uses the frozen model. Questions in **A** need only a read-out like `decile_destinations.py`
(about 10 seconds on a laptop). Those in **B** need a parameter change. Those in **C** need a new mechanism.
Every answer inherits the model's assumptions and its wide ranges: read answers as directions, not measurements.

## What the model records for each pupil

- **Background:** family wealth and income, hukou status, junior-school zone and its wealth, starting ability, a
  non-cognitive trait (extension).
- **Junior school:** which school and class, teacher quality, kindergarten access, pre-zhongkao tutoring (and
  whether the 2021 restriction blocked it).
- **Zhongkao (age 15):** skill, score, academic or vocational track, elite or ordinary senior high, quota (zhibiao)
  place, public or private school, fees and subsidy, non-locals who leave.
- **Senior high:** boarder or day pupil, class band in year 1 and year 2 (re-banding), teacher quality, peers,
  term-time and holiday tutoring, full-time preparation ("ghost seats"), art and Hong Kong routes.
- **Gaokao (age 18):** skill, score, exam-day luck, rank in the whole cohort, selective seat.

## Not in the model

- **Sex or gender.** There is no sex variable. Girls outscore boys on average in both examinations in China, so a
  gender question would need a new mechanism and evidence, not a read-out. The paper's question (wealth and
  ability) does not depend on it, but gender gaps in tracking and in family investment are a real research
  question.
- Siblings and family size, ethnicity (minority bonus points), disability, health, sleep and wellbeing, anything
  after university entry, house prices.

## D. Plug in a dataset, get a new question

The decile results in the paper were not the original question. Once Guangzhou's household income distribution
was in the model, splitting families into tenths or fifths took seconds. Each new dataset works the same way:
it replaces an assumption with a measurement and opens questions nobody had to plan for.

| Plug in | Then you can ask |
|---|---|
| Linked zhongkao–gaokao scores for one cohort (an examination authority or a school group) | How fast early advantages actually fade; most of the 342 settings would be ruled out, and the ranges would narrow sharply |
| School budgets and per-pupil spending (education bureau budget documents) | What it costs the government to find one more able poor pupil, by route: quota places, boarding, fee aid, teacher rotation. A cost-effectiveness ranking of policies |
| Fee schedules, subsidies and the municipal aid budget | Who receives public money at each stage, by income decile; whether a budget-neutral reallocation would find more able pupils |
| Household spending surveys (e.g. CIEFR-HS) | The share of family budgets going to tutoring and fees, by decile; the price per point of score gained |
| Teacher rosters, salaries and rotation rules | The effect and cost of teacher rotation between rich and poor zones |
| House prices by school zone | The housing premium families pay for a school zone, and its price per selective seat gained |
| Birth registrations and cohort projections | What happens when the cohort shrinks by a third in the 2030s and seats do not: does competition ease for the poor first or the rich first? |
| Announced expansion of academic senior-high places | Who gains from relaxing the academic–vocational split |
| Hukou points-system rules and migrant counts | How changes in points-based school entry move non-local pupils |
| Kindergarten places and fees (public, inclusive private, private) | Whether early-years expansion narrows the gap at 15 |
| Time-use diaries and boarding timetables | Whether boarding replaces tutoring, moves it to weekends, or turns into supervised study (the question for Mark Bray) |
| Exam scores by sex | Gender gaps at each gate, and whether they interact with wealth |
| Provincial university quotas | The same question for the whole country: how much depends on which province a pupil sits the gaokao in |
| Earnings by university tier (CFPS, CHIP) | The lifetime value of a selective seat, and the wealth gap expressed in yuan |
| Another city's admission rules (Shanghai, Shenzhen) or another country's (Cambodia) | Comparative questions with the same model and different rules |

## A. Answerable now, with no change to the model

Five were run on 9 December (median, 5th–95th percentile across the 342 settings; local pupils):

| Question | Answer |
|---|---|
| Who holds the selective seats? Share held by pupils in the top tenth of starting ability | 67% (59–76) |
| …held by pupils from the richer 40% who are *not* in the top tenth | 24% (18–32) |
| …held by pupils from the poorer 40% who are not in the top tenth | 4% (2–7) |
| How well does the gaokao rank reproduce the starting-ability rank? (rank correlation) | 0.85 (0.76–0.91) |
| Junior-school lottery: share of a school's able pupils reaching a seat, 10th vs 90th percentile school | 50% vs 92% |
| Teacher lottery: able poorer-40% pupils with a top-quarter vs bottom-quarter junior teacher* | 74% vs 40% |
| Boarding: able poorer-40% academic pupils, boarders vs day pupils | 57% vs 57% |
| Senior-high term tutoring: share buying, poorer vs richer 40% (academic pupils) | 9% vs 20% |

\*Junior teacher quality includes the neighbourhood gradient, so this mixes the teacher lottery with zone wealth;
separating them takes one more line of code. Script: `teasers.py` in this folder.

Further questions in this group:

1. **Displacement.** Which seats would able poor pupils take if they were "found"? Who holds them now, by
   ability and wealth?
2. **Mobility tables.** Full wealth-decile by gaokao-decile transition matrix; a rank-rank slope comparable with
   intergenerational mobility studies elsewhere.
3. **Exam-day luck.** How many selective seats change hands because of one-day noise, and who wins those
   lotteries? How would two sittings (averaging) change that?
4. **Elite senior highs.** What would a regression-discontinuity study at the elite cut-off recover, compared
   with the school effect the model actually contains? (A test bench for estimators, like the paper's
   tutoring-regression result.)
5. **Quota places (zhibiao).** Who gets them, by zone wealth and ability? Do they move able pupils from poor
   zones into elite schools?
6. **Re-banding.** How often do able poor pupils move up a class band in year 2? Does banding widen the gap?
7. **Routes.** How many selective seats go to art and Hong Kong-route pupils, and whom do they displace?
8. **Ghost seats.** Who uses full-time preparation, and what does it buy?
9. **Affordability.** Fees, subsidy and tutoring spending as a share of income, by income decile.
10. **Non-local pupils by wealth and ability.** Who is diverted, who goes private, who returns home?
11. **Late bloomers and early leaders.** Pupils whose rank rises or falls most between 15 and 18: who are they?
12. **The near-able.** Pupils in the 80th–90th ability percentiles: do rich ones overtake able poor ones, and how
    often?
13. **Power analysis.** How many pupils would a real school study need to detect the tutoring effect the model
    implies? (Directly useful for planning data collection with schools.)

## B. A parameter change (minutes of work)

14. Abolish neighbourhood teacher gradients (equalise junior schools): how much of the gap closes?
15. Expand quota places, or academic senior-high places.
16. A full tutoring ban, or no 2021 restriction at all.
17. More boarding places, or none.
18. Open public senior-high seats fully to non-local pupils.
19. Free private senior high for low-income families.
20. Less exam-day noise (a second sitting).
21. Remove the art and Hong Kong routes (already run: Appendix C).

## C. A new mechanism (a real extension)

22. Sex: average score differences, subject choices, family investment by child's sex.
23. Siblings and family size (resource dilution in two-child families).
24. Families moving house for school zones; house prices capitalising school quality.
25. Hometown boarding for non-local pupils (the scope choice in Section 4).
26. University tier to graduate outcomes and earnings.
27. Several cohorts, with families learning and policy changing over time.
28. Wellbeing: sleep, time use and mental health as costs of the pipeline.
29. Other places: the Cambodian hybrid public–private tutoring system that first motivated the model;
    other Chinese provinces with different quotas.
