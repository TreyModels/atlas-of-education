#!/usr/bin/env python3
"""Rewrite the Explorer's guided story (storyBeats, English and Chinese) with the longer plain-English storyboard of 8 December 2026.

Reused steps come from story_beats_before_342.json (the nine-step story as committed before this change) with new tags, leads and extra
paragraphs; new steps are written here. Every number is from the paper (Sorting_Machine_2026-12-08_clean_v2_opus.docx, Sections 1, 4, 5, 7,
Appendices D, F3, F5) or from a saved file under research/guangzhou-explorer-342 (explorer_342_numbers.json, rerun_342_all.jsonl, data.json).
Idempotent: replaces the storyBeats arrays in i18n.js, the story-step counts in the hint strings and adds the 'extremes' topic's Chinese block once.
Run after build_gz_explorer_342_topics.py (which writes zh_topics_342.json) and before build_provenance_342.py.
Usage: build_storyboard_342.py EXPLORER_DIR
"""
import copy, json, os, re, sys

D = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = json.load(open(os.path.join(HERE, 'story_beats_before_342.json')))
ZHT = json.load(open(os.path.join(HERE, 'zh_topics_342.json')))

REPO = 'https://github.com/TreyModels/atlas-of-education'
EXPLORER = 'https://treymodels.github.io/atlas-of-education/guangzhou-explorer/'
CFPS = 'https://www.isss.pku.edu.cn/cfps/en/'
CFPS_CODE = REPO + '/tree/main/research/guangzhou-cfps-recal'
YANG = 'https://doi.org/10.3390/economies14090415'
PAPER = 'paper.html'
PDF = '../research/guangzhou/paper.pdf'
ZIP = '../research/guangzhou/model.zip'

# ----------------------------------------------------------------------------------------------- English
EN = {}
EN[0] = dict(tag='STEP 1 · THE QUESTION', title='A teacher’s question',
             lead='Does a talented child from a poorer family in Guangzhou get the same shot at a top university as a talented child from a richer family? I teach at a public high school in Guangzhou, and that is the question I kept coming back to.',
             extra_paras=[
                 'Two big exams shape the answer. The zhongkao (中考) is the entrance exam for senior high school, taken at about 15. The gaokao (高考) is the national university entrance exam, taken at about 18. Both promise that talent, not family, decides who gets ahead. This study asks how well that promise holds.'],
             insert_at=0)
EN[1] = dict(tag='STEP 2 · THE ROAD FROM JUNIOR SCHOOL TO UNIVERSITY', title='The road from junior school to university',
             lead='Seven things decide who ends up at a selective university. Here they are in plain words, in the order a pupil meets them. The chart below shows how two imaginary pupils fare at the two main gates.')
EN[2] = dict(kind='text', tag='STEP 3 · WHY A SIMULATION', title='No dataset follows the same pupils all the way',
             lead='To answer the question properly, you would follow the same children for years. No public Chinese dataset does that.',
             paras=[
                 'You would need each pupil’s starting ability and family wealth. Then their junior-school teachers, their tutoring, whether they board, and their scores on both the zhongkao and the gaokao. Such linked records exist inside government, but researchers cannot get them.',
                 'What researchers do have is studies of single stages: one estimate of what tutoring does, another of how teacher quality differs between neighbourhoods, another of boarding. It is tempting to multiply these numbers together. That misses three features of an exam system. First, places are fixed, so one pupil’s gain is another pupil’s loss. Second, early advantages can fade or can compound, and nobody knows which. Third, rules such as quotas, boarding weeks and class re-sorting change how family resources turn into results.',
                 'The standard answer is microsimulation: build a computer model of the whole system and run it. Governments and researchers use it when decisions cannot wait for perfect data or cannot be tested by experiment. Europe’s tax and benefit model EUROMOD and the American tax model TAXSIM are microsimulations. So was the redesign of New York City’s high-school admissions match. So were the models behind the American decision to start colorectal-cancer screening at 45 instead of 50 (Section 4.1 of the paper).',
                 'A simulation is not a measurement. It cannot tell you what is true in Guangzhou. It can tell you what follows if the assumptions are right, which assumptions matter most, and what data would settle the argument.'],
             callout='In one line: when the real experiment is impossible and the real data do not exist, a carefully checked model is a way to think clearly and to decide what to measure next.',
             links=[['Read Section 4.1 of the paper', PAPER, 'why a simulation, and what it can and cannot do']])
EN[3] = dict(tag='STEP 4 · THE BIGGEST RULE CHANGE: DOUBLE REDUCTION', title='Double Reduction: tutoring moved, it did not vanish',
             extra_paras=['We start with this policy because it is the largest recent change to the rules the model has to reproduce, and the one most people ask about first. The chart shows how the school calendar shapes tutoring inside the simulation.'], insert_at=0)
EN[4] = dict(tag='STEP 5 · HOW THE IMAGINARY CITY WORKS', title='40,000 imaginary pupils, real 2025–2026 rules',
             lead='The model is a city of 40,000 imaginary pupils. We run them through Guangzhou’s admission rules and watch where they end up.',
             paras=[
                 'Each pupil is given a starting ability, a family (richer or poorer), a neighbourhood and a junior school. Then the year-by-year story begins. Some families buy tutoring. Some pupils board. Some neighbourhoods have better teachers. At about 15 every pupil sits the zhongkao, and the model applies the real 2025–2026 rules for quota places, local registration (hukou, 户口) and school places. Pupils who enter an academic high school are sorted again inside the school, and at about 18 they sit the gaokao. The top 10% of the cohort count as winning a selective university place.',
                 'Many facts are uncertain. How much does tutoring help? How fast do early advantages fade? Instead of picking one guess for each, we try many. “Monte Carlo” is the name for repeating an experiment many times with random draws. Here every run is a different, plausible version of the city. The question then becomes: what is true in all of them, or in most of them?',
                 'Behind the model sit seven main assumptions. Here is each one, and where it comes from.'],
             items=copy.deepcopy(OLD['en'][4]['items']),
             subNote='The Assumptions tab lists all 119 assumptions, with the range tested and the evidence for each. The Math and Methods pages give the full rules.',
             ctas=copy.deepcopy(OLD['en'][4]['ctas']))
EN[5] = dict(kind='text', tag='STEP 6 · HOW WE FIT IT TO THE REAL WORLD', title='20,480 versions of the city, 342 kept',
             lead='A model that is free to take any values proves nothing. So we checked each version of the city against real survey data, and kept only the versions that match.',
             paras=[
                 'The model has 42 uncertain inputs. Examples are how much the home environment shapes skill at age 15, how effective tutoring is, and how fast early advantages fade. We drew 20,480 combinations of these 42 inputs, each within a stated plausible range, and simulated 40,000 pupils for each combination.',
                 'We then kept only the combinations that reproduce four real-world benchmarks at the same time, plus one more screen. This is called calibration. Only 342 of the 20,480 combinations (1.67%) pass every test.'],
             items=[
                 ['1 · Family wealth and the zhongkao', 'Family wealth should explain 8% to 17% of the differences in zhongkao scores. The anchor is PISA 2018 for Beijing, Shanghai, Jiangsu and Zhejiang, where family background explains 12.6% of the differences in 15-year-olds’ scores.'],
                 ['2 · Tutoring before the zhongkao', 'Between 15% and 30% of pupils should be tutored before the zhongkao, after the 2021 rules. This comes from national household surveys (Wei 2026, China Institute for Educational Finance Research).'],
                 ['3 · The rich and poor tutoring gap', 'Pupils in the richest quarter of families should tutor 2.5 to 6.0 times as often as pupils in the poorest quarter before the zhongkao. Same survey source.'],
                 ['4 · Tutoring in senior high', 'Between 20% and 40% of academic-track pupils should be tutored in senior high.'],
                 ['Plus a local-demand screen', 'We set aside versions where local demand for public places looked too high (an assumed ceiling of 0.90).']],
             bars=dict(title='How much did the real-world checks narrow each input? (spread after ÷ spread before)', max=1.0,
                       markLabel='A value near 0 means the data pinned the input down. A value of 1.00 means the data told us nothing about it.',
                       rows=[dict(label='Senior-high holiday tutoring share', value=0.37, text='0.37'),
                             dict(label='Share tutored before the zhongkao', value=0.81, text='0.81'),
                             dict(label='How steeply tutoring rises with wealth', value=0.83, text='0.83'),
                             dict(label='Home advantage before 15', value=0.93, text='0.93'),
                             dict(label='How fast early advantages fade in senior high', value=1.00, text='1.00'),
                             dict(label='Better teachers in richer neighbourhoods', value=1.00, text='1.00')],
                       note='Appendix D, Table D1: the standard deviation of each input among the 342 kept versions, divided by its standard deviation among all 20,480.'),
             paras_after=[
                 'Every input is also labelled by how strong its evidence is. There are five tiers: (1) direct measurement in Guangzhou; (2) measurement elsewhere in China; (3) international evidence, such as the French boarding-school lotteries studied by Behaghel and colleagues (2017); (4) an informed assumption from theory or from teachers’ observation; and (5) a relationship nobody has measured, which we sweep across a wide range.',
                 'It is worth being plain about what this fitting does and does not do. It tightens the tutoring inputs a lot. It leaves almost untouched how fast early advantages fade in senior high and how much better teachers are in richer neighbourhoods. Those are exactly the open questions the paper’s research agenda is built around.'],
             links=[['Appendix D of the paper: calibration, filtering and what it pins down', PAPER, 'Tables D1 to D3'],
                    ['Code and saved results for the 20,480-setting sweep (GitHub)', REPO + '/tree/main/research/guangzhou-revision-2.6', '']])
EN[6] = dict(kind='text', tag='STEP 7 · A FROZEN MODEL AND TWO ROBUSTNESS CHECKS', title='Do the conclusions change if we check against national data?',
             lead='Once the 342-version model was settled, we froze it. Then we rechecked it against a different source, without touching the original.',
             paras=[
                 'The new source is Yang (2026). Using the China Family Panel Studies (CFPS), a long-running national survey, Yang measured how many Chinese children aged 12 to 18 take tutoring before and after the 2021 rules, and how tutoring rises with family income. These are national figures, covering urban and rural families across China, not Guangzhou alone.',
                 'We ran the same 20,480 combinations again, widened a few tutoring inputs, and added bands (plus or minus 25%) around Yang’s numbers. Check A keeps all four original Guangzhou benchmarks and adds three CFPS bands. 97 versions pass. Check B drops the tutoring-quartile benchmark. 317 versions pass.',
                 'The headline results did not change. The equal-ability ratio T (richer pupils’ chance divided by poorer pupils’ chance at the same starting ability) is 1.72 in the original model, 1.68 under Check A and 1.70 under Check B. The same-score ratio S is 1.05 in all three. The ranking of the mechanisms that make up the gap held up as well: home environment first, then neighbourhood teachers (Appendix F5).',
                 'We also tried alternative screens in the original model: dropping the PISA benchmark (753 versions) and swapping the tutoring ratio for an absolute gap (324 versions). The conclusions were similar (Appendix D, Tables D2 and D3).'],
             bars=dict(title='The equal-ability ratio T: richer pupils’ chance ÷ poorer pupils’ chance', max=2.0, mark=1,
                       markLabel='The dark line marks 1.00: equal chances.',
                       rows=[dict(label='Original model (342 versions)', value=1.72, text='1.72'),
                             dict(label='National-data Check A (97 versions)', value=1.682, text='1.68'),
                             dict(label='National-data Check B (317 versions)', value=1.699, text='1.70')],
                       note='Appendix F5, Table F5. The same-score ratio S is 1.048, 1.050 and 1.052.'),
             callout='What these checks mean: the conclusions held up, and did not hinge on one calibration choice. What they do not mean: they do not prove the simulation correct. The CFPS bands are descriptive, not confidence intervals, and they cover the whole country, not Guangzhou. Part of the match is also built in, because the screen sits within a band around Yang’s numbers.',
             links=[['Yang (2026), Economies 14(9), 415: the paper behind the national figures', YANG, ''],
                    ['China Family Panel Studies (CFPS), Peking University', CFPS, ''],
                    ['Code and results for the two robustness checks (GitHub)', CFPS_CODE, ''],
                    ['Appendices F5 and D of the paper', PAPER, '']])
EN[7] = dict(tag='STEP 8 · HOW WE MEASURE FAIRNESS', title='Four ways to ask: is it fair?',
             lead='Fairness can mean different things. We use four measures, and three ratios named S, S* and T. Each starts with an everyday question.',
             items_patch={0: ['1 · Chances for talented pupils (the ratio T)', 'Take pupils who start in the top tenth for ability. How many in 100 from poorer families reach a selective university place? How many from richer families? “Poorer” means the lowest 40% of local families by wealth. “Richer” means the highest 40%. Dividing the richer chance by the poorer chance at the same starting ability gives the ratio we call T. In the middle version of the city, T is 1.72.']},
             items_patch2={1: ['2 · Same score, same chance? (the ratio S)', None], 2: ['3 · Same score and same talent, same chance? (the ratio S*)', None]})
EN[8] = dict(kind='choice', tag='STEP 9 · WHAT WE FOUND (1 OF 3): POOREST TENTH AGAINST RICHEST TENTH', title='At the two ends, the gap nearly doubles',
             lead='Start with the two ends of the wealth scale. Take able pupils: those who start in the top tenth for ability. About 44 in 100 of those from the poorest tenth of families reach a selective university place. For the richest tenth, it is about 90 in 100.',
             paras=[
                 'That is a gap of 44.5 points between equally able children, in the middle of the 342 versions of the city. For the poorer 40% against the richer 40% of families, the figures are 56.7 and 82.8 (a gap of 25.7 points). The nearer you look to the poorest families, the larger the gap.',
                 'There are two ways to read this. As a floor, many able pupils from the poorest tenth still win a place. As fair competition, they have about half the chance of an equally able pupil from the richest tenth. Both are true at once.',
                 'Use the buttons to compare other cut-offs, and to switch off one early input at a time on the same cohorts. Switching off the wealth-linked home inputs lifts the poorest tenth from 44.3 to 62.1 in 100, and lowers the richest tenth from 89.7 to 83.0. Switching off tutoring before the zhongkao barely changes the poorest tenth (+0.6 points).',
                 'Cost does not look like the barrier in the model. A regulated year of tuition and dormitory (¥3,350) is about 4.7% of the simulated family income of an able poorest-tenth pupil who wins a place (median ¥71,290; Appendix F3).'],
             subNote='Each dot is the middle result across the 342 versions of the city. The line shows the range holding 90 in 100 versions.',
             controlLabel='Compare:',
             options=[
                 dict(label='Poorest vs richest tenth', topic='extremes', caseId=0, pill='Top-tenth ability · poorest and richest tenths of families',
                      caption='About 44 in 100 able pupils from the poorest tenth reach a selective place, against about 90 in 100 from the richest tenth.'),
                 dict(label='Poorer vs richer 40%', topic='access', caseId=2, pill='Top-tenth ability · poorer and richer 40% of families',
                      caption='About 57 in 100 able pupils from the poorer 40% reach a selective place, against about 83 in 100 from the richer 40%.'),
                 dict(label='Top 5% ability, the two tenths', topic='access', caseId=1, pill='Top-5% ability · poorest and richest tenths',
                      caption='Even among the very ablest, the poorest tenth reach a selective place at about 69 in 100, against about 97 in 100 for the richest tenth.'),
                 dict(label='Top 20% ability, the two tenths', topic='access', caseId=5, pill='Top-20% ability · poorest and richest tenths',
                      caption='Among the top fifth for ability, about 22 in 100 of the poorest tenth reach a selective place, against about 71 in 100 of the richest tenth.'),
                 dict(label='Without home inputs', topic='extremes', caseId=1, pill='Wealth-linked home inputs removed',
                      caption='With the wealth-linked home inputs switched off, the poorest tenth rises to about 62 in 100 and the richest tenth falls to about 83 in 100. The paired change for the poorest tenth is +17.8 points.'),
                 dict(label='Without teacher gradient', topic='extremes', caseId=2, pill='Neighbourhood teacher gradient removed',
                      caption='With neighbourhood differences in junior-school teachers switched off, the poorest tenth rises to about 51 in 100 (+5.4 points).'),
                 dict(label='Without tutoring', topic='extremes', caseId=3, pill='Tutoring before the zhongkao removed',
                      caption='With tutoring before the zhongkao switched off, the poorest tenth moves from about 44 to about 45 in 100 (+0.6 points).'),
                 dict(label='Without all three early inputs', topic='extremes', caseId=5, pill='Home inputs, teacher gradient and early tutoring all removed',
                      caption='With all three early inputs removed, the poorest tenth reaches about 69 in 100 and the richest tenth about 80 in 100. The two ends move toward each other but do not meet.')],
             links=[['Appendix F3 of the paper: extreme-decile counterfactuals and affordability', PAPER, '']])
EN[9] = dict(tag='STEP 10 · WHAT WE FOUND (2 OF 3): THE SAME ENTRANCE SCORE',
             title='The system finds talent. Whether it is fair at the same score depends on what we don’t know.')
EN[10] = dict(tag='STEP 11 · WHAT WE FOUND (3 OF 3): WHERE THE GAP OPENS', title='The gap opens before age 15',
              lead='Most of the gap forms before and at the high-school entrance stage. It comes through home and neighbourhood schooling. Tutoring accounts for only a small part.',
              extra_paras=['A plain note on one word. “Shapley” is a way of sharing out credit fairly when several things work together and overlap. It comes from game theory: imagine each mechanism joining the team in every possible order, and give each its average contribution. We use it so that the shares add up to the whole gap, which switching things off one at a time cannot do.'], insert_at=1)
EN[11] = dict(tag='STEP 12 · WHAT WE DO NOT KNOW', title='What we don’t know, and the data that would settle it',
              lead='The model is only as good as its assumptions. Some of them we cannot yet pin down, and the real-world checks barely narrow them. Two matter most: how fast early advantages fade, and whether early skill compounds.',
              callout='The paper turns these unknowns into 16 measurable questions (Section 7, Table 6). Several of them could be started inside a single Guangzhou school by linking entrance scores, a short household survey, boarding records and final exam results.',
              ctas_drop=True)
EN[12] = dict(kind='text', tag='STEP 13 · WHY THIS IS USEFUL TO SOCIAL SCIENTISTS', title='A tool you can inspect, change and carry elsewhere',
              lead='The finding matters, but so does the tool. Here is what a researcher can do with it that a table of regression coefficients cannot.',
              items=[
                  ['It shows why regressions can miss effects', 'In the model, the true effect of senior-high tutoring is always positive: +0.066 of a standard deviation in the middle version. Yet the usual regression, which controls for earlier test scores, returns a middle estimate of −0.004 and a zero or negative effect in 53% of versions. Families choose tutoring because of how the child is doing. That selection can hide a real benefit. It is one reason studies of tutoring disagree.'],
                  ['Every assumption is explicit and swept', 'You can see which conclusions hold across the whole range of assumptions and which depend on something nobody has measured. The Assumptions tab lists all 119, with the range tested and the evidence behind each.'],
                  ['Rules are kept apart from parameters', 'The admission rules are one part of the code and the uncertain numbers are another. Swap in a different city’s rules, recalibrate against that city’s benchmarks, and the same tool can study Beijing, Shanghai or Seoul. This version describes only Guangzhou.'],
                  ['It produces a research agenda', 'The paper lists 16 measurable questions. For example: how quickly do advantages gained before 15 fade in senior high? Does higher skill at 15 speed up later learning? How reliable are the two exams? Several can begin with data from one school.']],
              callout='Single-stage studies each answer a piece of the puzzle. A simulation puts the pieces in one system, so you can see how they interact and which missing piece matters most.',
              links=[['Section 7 and Table 6 of the paper: the 16 questions', PAPER, '']])
EN[13] = dict(kind='text', tag='STEP 14 · THE LIMITS, PLAINLY', title='What this study cannot tell you',
              lead='A simulation can mislead if its limits are hidden. Here they are.',
              items=[
                  ['It is a model, not a measurement', 'The results describe imaginary pupils under stated assumptions. They are not estimates of Guangzhou’s actual admission gaps and not a prediction for any real child or school.'],
                  ['Starting ability is a construct', 'We cannot observe it directly. It is a model quantity, not something we can look up for a real pupil.'],
                  ['The fitting leaves key questions open', 'The real-world checks barely narrow how fast early advantages fade, whether early skill compounds, or how much better teachers are in richer neighbourhoods. Different answers give different results at the same score (steps 10 and 12).'],
                  ['The benchmarks are imperfect', 'Several come from national or mixed-stage surveys, or from a PISA sample that covers four provinces and cities. The CFPS bands are descriptive, not confidence intervals. The sets of 342, 97 and 317 versions overlap, so they are not independent validations.'],
                  ['“Selective university” is a stand-in', 'The model counts the top 10% of the cohort as winning one. This is not a list of real universities, and a different cut-off changes the size of the gap.'],
                  ['One city', 'The model is built for Guangzhou. It is designed so that other cities can be modelled the same way, but it does not yet describe any other.'],
                  ['Many aims of policy are out of scope', 'For example, Double Reduction also aims to cut the burden on pupils. We ask only whether talented poorer pupils are pushed out of selective places.']],
              callout='If you have data that could tighten a benchmark, or you think we got an assumption wrong, please get in touch or contribute.',
              ctas=[dict(label='Set the dials yourself', action='dials'), dict(label='Get in touch or contribute', action='github'), dict(label='Check all 119 assumptions', action='assumptions')])
EN[14] = dict(kind='text', tag='STEP 15 · GET THE CODE', title='Download it, run it, or point your AI at it',
              lead='All the code, parameter sources and saved results are public. You do not have to take our word for any number.',
              items=[
                  ['Point your AI assistant at it', f'Give your AI assistant this page’s address, {EXPLORER}, or the GitHub repository, {REPO}, and ask it to explain the model, check a number or rerun it. Every number in the paper comes from a saved file in the repository.'],
                  ['Download and run it', 'If you know Python (3.10 or later, with numpy), download the model bundle (the link is below). Then, in the folder research/guangzhou-final, run: python3 final_arms.py 8. It first checks that it reproduces the saved results exactly. Then python3 final_shapley.py 8 gives the six-mechanism decomposition and python3 final_summary.py writes final_numbers.json. The full 20,480-setting sweep takes several CPU-hours.'],
                  ['Read', 'The full working paper is online and as a PDF. The Math and Methods pages in this Explorer give the model in equations and in plain steps.']],
              links=[['Model bundle (zip): code, saved outputs and README', ZIP, ''],
                     ['Working paper online', PAPER, ''],
                     ['Working paper (PDF)', PDF, ''],
                     ['Final model code on GitHub', REPO + '/tree/main/research/guangzhou-final', ''],
                     ['Repository root on GitHub', REPO, ''],
                     ['This Explorer', EXPLORER, '']])
EN_GROUPS = [
    ('Data behind the robustness checks', [
        ['China Family Panel Studies (CFPS), Institute of Social Science Survey, Peking University', CFPS, ''],
        ['Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. Economies, 14(9), 415', YANG, '']]),
    ('Tutoring, family background and Double Reduction', [
        ['Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring. Oxford Review of Education, 44(2), 221–238', 'https://doi.org/10.1080/03054985.2017.1389710', ''],
        ['Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children’s educational performance in contemporary China. Chinese Sociological Review, 48(1), 64–82', 'https://doi.org/10.1080/21620555.2015.1096193', ''],
        ['Bray, M. (2024). Timescapes of shadow education. Globalisation, Societies and Education, 22(5), 890–903', 'https://doi.org/10.1080/14767724.2022.2143330', ''],
        ['Liu, J., & Bray, M. (2025). Parental heuristics and demand for private tutoring after Double Reduction. International Journal of Educational Development, 119, 103451', 'https://doi.org/10.1016/j.ijedudev.2025.103451', ''],
        ['Liu, D., Morgan, W. J., Zhang, X., & Wu, W. (2024). Private tutoring before and after the “double-reduction” policy in China. SAGE Open, 14(2)', 'https://doi.org/10.1177/21582440241255864', ''],
        ['Wei, Y. (2024). Household expenditure on education in China: Key findings from the CIEFR-Household Surveys. ECNU Review of Education, 7(3), 738–761', 'https://doi.org/10.1177/20965311241243389', ''],
        ['Wei, Y. (2026). Off-campus tutoring participation, household investment, and structural change, 2017–2025. Research Brief 2026 No. 16, China Institute for Educational Finance Research, Peking University (no web link; cited in the paper)', None, ''],
        ['Nickow, A., Oreopoulos, P., & Quan, V. (2024). The promise of tutoring for PreK–12 learning. American Educational Research Journal, 61(1), 74–107', 'https://doi.org/10.3102/00028312231208687', '']]),
    ('Schools, boarding, skills and fade-out', [
        ['OECD (2019). PISA 2018 results (Volume II): Where all students can succeed', 'https://doi.org/10.1787/b5fd1b8f-en', ''],
        ['Behaghel, L., de Chaisemartin, C., & Gurgand, M. (2017). Ready for boarding? American Economic Journal: Applied Economics, 9(1), 140–164', 'https://doi.org/10.1257/app.20150090', ''],
        ['Jacob, B. A., Lefgren, L., & Sims, D. P. (2010). The persistence of teacher-induced learning. Journal of Human Resources, 45(4), 915–943', 'https://doi.org/10.3368/jhr.45.4.915', ''],
        ['Cunha, F., & Heckman, J. J. (2007). The technology of skill formation. American Economic Review, 97(2), 31–47', 'https://doi.org/10.1257/aer.97.2.31', ''],
        ['Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances. China Economic Review, 55, 143–167', 'https://doi.org/10.1016/j.chieco.2019.03.004', '']]),
    ('Microsimulation as a method', [
        ['Sutherland, H., & Figari, F. (2013). EUROMOD: The European Union tax-benefit microsimulation model. International Journal of Microsimulation, 6(1), 4–26', 'https://microsimulation.pub/articles/00075/', ''],
        ['Feenberg, D., & Coutts, E. (1993). An introduction to the TAXSIM model. Journal of Policy Analysis and Management, 12(1), 189–194', 'https://doi.org/10.2307/3325474', ''],
        ['Knudsen, A. B., et al. (2021). Colorectal cancer screening: An updated modeling study for the US Preventive Services Task Force. JAMA, 325(19), 1998–2011', 'https://doi.org/10.1001/jama.2021.5746', ''],
        ['Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2009). Strategy-proofness versus efficiency in matching with indifferences: Redesigning the NYC high school match. American Economic Review, 99(5), 1954–1978 (no link; cited in the paper)', None, '']]),
    ('This study', [
        ['The working paper, with the full reference list', PAPER, ''],
        ['The code, data and saved results (GitHub)', REPO, '']])]
EN[15] = dict(kind='text', tag='SOURCES AND RELATED PAPERS', title='Research the model builds on',
              lead='These are the data sources and papers most closely behind what you have just read. The full reference list is in the paper.',
              links_groups=EN_GROUPS)

# ----------------------------------------------------------------------------------------------- Chinese
ZH = {}
ZH[0] = dict(tag='第 1 步 · 问题', title='一位老师的问题',
             lead='广州一个有天赋的贫困家庭孩子，和一个有天赋的富裕家庭孩子，进入顶尖大学的机会是否一样？我在广州一所公办高中任教，这个问题一直萦绕在我心头。',
             extra_paras=['两场大考决定了答案。中考是高中阶段学校招生考试，大约在 15 岁参加；高考是全国大学入学考试，大约在 18 岁参加。两者都承诺：决定谁能往上走的是才能，而不是家庭。本研究要问的是，这个承诺兑现得有多好。'], insert_at=0)
ZH[1] = dict(tag='第 2 步 · 从初中到大学的这条路', title='从初中到大学的这条路',
             lead='七个环节决定谁最终进入重点大学。下面按学生遇到的先后顺序，用大白话讲清楚。下面的图展示两名虚拟学生在两道主要关口的结果。')
ZH[2] = dict(kind='text', tag='第 3 步 · 为什么用模拟', title='没有任何数据能跟踪同一批学生走完全程',
             lead='要认真回答这个问题，需要连续多年跟踪同一批孩子。中国没有任何公开数据集做到这一点。',
             paras=[
                 '你需要知道每名学生的起始能力和家庭财富，然后是初中师资、补习、是否住校，以及中考和高考的成绩。这类关联记录在政府内部存在，但研究者拿不到。',
                 '研究者手里的是单个环节的研究：一项估计补习的效果，一项估计不同社区师资质量的差距，另一项估计寄宿的影响。很容易把这些数字直接相乘，但这会漏掉考试制度的三个特点。第一，名额固定，一个人得到就意味着另一个人失去。第二，早期优势可能消退，也可能不断累积，没有人知道是哪一种。第三，名额分配、寄宿周和重新分班等规则，会改变家庭资源转化为结果的方式。',
                 '标准的做法是微观模拟：为整个体系建立一个计算机模型，然后运行它。当决策不能等数据完备、也无法做实验时，政府和研究者就用它。欧洲的税收与福利模型 EUROMOD 和美国的税收模型 TAXSIM 都是微观模拟；纽约市高中录取匹配机制的重新设计也是；美国把结直肠癌筛查起始年龄从 50 岁降到 45 岁，背后同样有模拟模型（论文第 4.1 节）。',
                 '模拟不是测量。它不能告诉你广州的真实情况，但可以告诉你：如果假设成立，会得出什么；哪些假设最关键；以及什么数据能解决争论。'],
             callout='一句话：当真正的实验无法进行、真实的数据又不存在时，一个经过仔细检验的模型，是想清楚问题、决定下一步该测什么的办法。',
             links=[['阅读论文第 4.1 节', PAPER, '为什么用模拟，它能做什么、不能做什么']])
ZH[3] = dict(tag='第 4 步 · 最大的规则变化：“双减”', title='“双减”：补习转移了，没有消失',
             extra_paras=['我们先讲这项政策，因为它是模型必须还原的最近一次最大的规则变化，也是大多数人最先问到的。下图展示学校日历如何塑造模拟中的补习。'], insert_at=0)
ZH[4] = dict(tag='第 5 步 · 虚拟城市如何运转', title='4 万名虚拟学生，真实的 2025–2026 年规则',
             lead='模型是一座有 4 万名虚拟学生的城市。我们让他们走过广州的招生规则，看他们最终去向何处。',
             paras=[
                 '每名学生被赋予起始能力、一个家庭（较富裕或较贫困）、一个社区和一所初中。然后一年一年的故事开始：有的家庭购买补习，有的学生住校，有的社区师资更好。大约 15 岁时每名学生参加中考，模型按真实的 2025–2026 年规则处理指标到校名额、本地户籍（户口）和学位。进入普通高中的学生在校内再次分流，大约 18 岁参加高考。同龄人中排名前 10% 的视为获得重点大学名额。',
                 '许多事实并不确定。补习到底有多大帮助？早期优势消退得有多快？我们不为每一项挑一个猜测，而是尝试很多个。“蒙特卡洛”就是用随机抽取的方式把同一个实验重复很多次。这里每一次运行都是这座城市一个不同的、合理的版本。于是问题变成：在所有版本、或大多数版本里，什么始终成立？',
                 '模型背后有七项主要假设。下面逐项说明，以及各自的来源。'],
             items=copy.deepcopy(OLD['zh'][4]['items']),
             subNote='“假设”标签页列出全部 119 项假设，以及测试的范围和各自的证据。“数学”和“方法”页面给出完整的规则。',
             ctas=copy.deepcopy(OLD['zh'][4]['ctas']))
ZH[5] = dict(kind='text', tag='第 6 步 · 如何与现实数据对照', title='20,480 个版本的城市，保留 342 个',
             lead='一个可以任意取值的模型什么也证明不了。所以我们把每个版本的城市与真实调查数据对照，只保留吻合的版本。',
             paras=[
                 '模型有 42 个不确定的输入，例如家庭环境对 15 岁时能力有多大影响、补习有多有效、早期优势消退得有多快。我们在各自合理的范围内抽取了 20,480 种组合，每种组合模拟 4 万名学生。',
                 '然后只保留同时重现四项真实基准、并通过另一项筛选的组合。这叫校准。20,480 种组合中只有 342 种（1.67%）通过全部检验。'],
             items=[
                 ['1 · 家庭财富与中考', '家庭财富应能解释中考分数差异的 8% 到 17%。依据是 2018 年 PISA 北京、上海、江苏、浙江样本：家庭背景解释 15 岁学生分数差异的 12.6%。'],
                 ['2 · 中考前的补习', '2021 年新规之后，中考前有 15% 到 30% 的学生参加补习。依据是全国家庭调查（Wei 2026，中国教育财政家庭调查）。'],
                 ['3 · 富与穷的补习差距', '中考前，最富裕四分之一家庭的学生补习的频率应是最贫困四分之一家庭学生的 2.5 到 6.0 倍。数据来源同上。'],
                 ['4 · 高中阶段的补习', '普通高中学生中应有 20% 到 40% 参加补习。'],
                 ['再加一项本地需求筛选', '我们排除了本地公办学位需求看起来过高的版本（设定上限为 0.90）。']],
             bars=dict(title='现实检验把每个输入收窄了多少？（校准后的离散程度 ÷ 校准前）', max=1.0,
                       markLabel='接近 0 表示数据把这个输入基本钉住了；1.00 表示数据对它毫无约束。',
                       rows=[dict(label='高中阶段假期补习比例', value=0.37, text='0.37'),
                             dict(label='中考前接受补习的比例', value=0.81, text='0.81'),
                             dict(label='补习随财富上升的陡峭程度', value=0.83, text='0.83'),
                             dict(label='15 岁前的家庭优势', value=0.93, text='0.93'),
                             dict(label='高中阶段早期优势消退的速度', value=1.00, text='1.00'),
                             dict(label='较富社区的师资更好', value=1.00, text='1.00')],
                       note='附录 D，表 D1：保留的 342 个版本中每个输入的标准差，除以全部 20,480 个版本中的标准差。'),
             paras_after=[
                 '每个输入还按证据强弱分级，共五级：（1）广州直接测量；（2）中国其他地区的测量；（3）国际证据，例如 Behaghel 等人（2017）研究的法国寄宿学校抽签；（4）来自理论或教师观察的有根据的假设；（5）无人测量过、因此在很宽范围内变动的关系。',
                 '需要说清楚这种校准做到了什么、没做到什么。它大幅收窄了补习的输入，但几乎没有收窄高中阶段早期优势消退的速度，以及较富社区师资更好的程度。这正是论文研究议程所围绕的未解问题。'],
             links=[['论文附录 D：校准、筛选及其约束了什么', PAPER, '表 D1 至 D3'],
                    ['20,480 组设定扫描的代码和已保存结果（GitHub）', REPO + '/tree/main/research/guangzhou-revision-2.6', '']])
ZH[6] = dict(kind='text', tag='第 7 步 · 冻结的模型与两项稳健性检验', title='用全国数据检验，结论会改变吗？',
             lead='342 个版本的模型确定后，我们把它冻结。然后用另一套数据重新检验，原模型一字未动。',
             paras=[
                 '新的数据来源是 Yang（2026）。他利用长期开展的全国调查“中国家庭追踪调查”（CFPS），测算了全国 12 至 18 岁儿童在 2021 年新规前后的补习参与率，以及补习随家庭收入上升的程度。这些是全国数字，覆盖全国城乡家庭，不只是广州。',
                 '我们把同样的 20,480 种组合重新跑了一遍，放宽了几项补习输入，并在 Yang 的数字周围加上正负 25% 的区间。检验 A 保留全部四项广州基准，再加三项 CFPS 区间，共 97 个版本通过。检验 B 去掉补习四分位比这一项基准，共 317 个版本通过。',
                 '主要结果没有改变。等能力比值 T（同样起始能力下，富裕学生的机会除以贫困学生的机会）在原模型中是 1.72，检验 A 中是 1.68，检验 B 中是 1.70；同分比值 S 在三种情形下都是 1.05。构成差距的各种机制的排序也保持不变：家庭环境居首，其次是社区师资（附录 F5）。',
                 '我们还在原模型中试了其他筛选方式：去掉 PISA 基准（保留 753 个版本），以及把补习比值换成绝对差距（保留 324 个版本）。结论相似（附录 D，表 D2 和 D3）。'],
             bars=dict(title='等能力比值 T：富裕学生的机会 ÷ 贫困学生的机会', max=2.0, mark=1,
                       markLabel='深色竖线标出 1.00：机会相同。',
                       rows=[dict(label='原模型（342 个版本）', value=1.72, text='1.72'),
                             dict(label='全国数据检验 A（97 个版本）', value=1.682, text='1.68'),
                             dict(label='全国数据检验 B（317 个版本）', value=1.699, text='1.70')],
                       note='附录 F5，表 F5。同分比值 S 分别为 1.048、1.050 和 1.052。'),
             callout='这些检验说明的是：结论经受住了检验，并不取决于某一项校准选择。它们不说明的是：并不能证明模拟“正确”。CFPS 区间是描述性的，不是置信区间，而且覆盖全国而不是广州。匹配的一部分也是设计使然，因为筛选条件本身就落在 Yang 数字周围的区间内。',
             links=[['Yang（2026），Economies 14(9), 415：全国数据所依据的论文', YANG, ''],
                    ['中国家庭追踪调查（CFPS），北京大学', CFPS, ''],
                    ['两项稳健性检验的代码和结果（GitHub）', CFPS_CODE, ''],
                    ['论文附录 F5 和附录 D', PAPER, '']])
ZH[7] = dict(tag='第 8 步 · 如何衡量公平', title='四种方式回答：公平吗？',
             lead='“公平”可以有不同含义。我们用四种衡量方式，以及三个叫 S、S* 和 T 的比值。每一种都先从一个日常的问题说起。',
             items_patch={0: ['1 · 优秀学生的机会（比值 T）', '取起始能力排在前十分之一的学生。家庭较贫困的每 100 人中有多少人获得重点大学名额？家庭较富裕的又有多少？“较贫困”指本地家庭财富最低的 40%，“较富裕”指最高的 40%。在同样的起始能力下，用富裕学生的机会除以贫困学生的机会，就是我们所说的比值 T。在城市的中间版本中，T 是 1.72。']},
             items_patch2={1: ['2 · 分数相同，机会相同吗？（比值 S）', None], 2: ['3 · 分数和能力都相同，机会相同吗？（比值 S*）', None]})
ZH[8] = dict(kind='choice', tag='第 9 步 · 我们的发现（共 3 部分之 1）：最穷十分之一对最富十分之一', title='在两端，差距几乎翻倍',
             lead='先看财富的两端。取能力出众的学生：起始能力排在前十分之一。来自最贫困十分之一家庭的学生中，约 44 人（每 100 人）获得重点大学名额；最富裕十分之一，则约有 90 人。',
             paras=[
                 '在 342 个版本的中间，能力相当的孩子之间相差 44.5 个百分点。较贫困 40% 对较富裕 40% 的家庭，数字是 56.7 对 82.8（相差 25.7 个百分点）。越靠近最贫困的家庭，差距越大。',
                 '这可以有两种读法。从“底线”看，最贫困十分之一家庭中仍有很多有能力的学生获得名额；从“公平竞争”看，他们的机会只有最富裕十分之一同样有能力的学生的一半左右。两者同时成立。',
                 '用按钮比较其他分数线，也可以在同样的队列上逐一关闭一项早期输入。关闭与财富相关的家庭投入后，最贫困十分之一从每百人 44.3 人升到 62.1 人，最富裕十分之一从 89.7 人降到 83.0 人。关闭中考前补习，对最贫困十分之一几乎没有影响（+0.6 个百分点）。',
                 '在模型里，费用看起来不是障碍。一年受监管的学费加空调宿舍费（3,350 元）只占模拟中获得名额的最贫困十分之一的有能力学生家庭收入中位数（71,290 元）的约 4.7%（附录 F3）。'],
             subNote='每个点是 342 个版本的中间结果，线条表示其中 90% 的版本所处的范围。',
             controlLabel='比较：',
             options=[
                 dict(label='最穷与最富十分之一', topic='extremes', caseId=0, pill='前十分之一能力 · 最贫困与最富裕十分之一家庭',
                      caption='最贫困十分之一家庭的优秀学生中约有 44% 获得重点大学名额，最富裕十分之一家庭则约为 90%。'),
                 dict(label='较穷与较富 40%', topic='access', caseId=2, pill='前十分之一能力 · 较贫困与较富裕 40% 家庭',
                      caption='较贫困 40% 家庭的优秀学生中约有 57% 获得重点大学名额，较富裕 40% 则约为 83%。'),
                 dict(label='前 5% 能力，两端十分之一', topic='access', caseId=1, pill='前 5% 能力 · 最贫困与最富裕十分之一家庭',
                      caption='即使在能力最强的学生中，最贫困十分之一约有 69% 获得重点大学名额，最富裕十分之一约为 97%。'),
                 dict(label='前 20% 能力，两端十分之一', topic='access', caseId=5, pill='前 20% 能力 · 最贫困与最富裕十分之一家庭',
                      caption='在能力前五分之一的学生中，最贫困十分之一约有 22% 获得重点大学名额，最富裕十分之一约为 71%。'),
                 dict(label='去掉家庭投入', topic='extremes', caseId=1, pill='去掉与财富相关的家庭投入',
                      caption='去掉与财富相关的家庭投入后，最贫困十分之一升至约 62%，最富裕十分之一降至约 83%。最贫困十分之一的配对变化是 +17.8 个百分点。'),
                 dict(label='去掉师资梯度', topic='extremes', caseId=2, pill='去掉社区师资梯度',
                      caption='去掉社区之间初中师资的差异后，最贫困十分之一升至约 51%（+5.4 个百分点）。'),
                 dict(label='去掉补习', topic='extremes', caseId=3, pill='去掉中考前补习',
                      caption='去掉中考前补习后，最贫困十分之一从约 44% 变为约 45%（+0.6 个百分点）。'),
                 dict(label='去掉全部三项早期输入', topic='extremes', caseId=5, pill='家庭投入、师资梯度和早期补习全部去掉',
                      caption='去掉全部三项早期输入后，最贫困十分之一约为 69%，最富裕十分之一约为 80%。两端靠近了，但没有相遇。')],
             links=[['论文附录 F3：极端十分位反事实与费用承受力', PAPER, '']])
ZH[9] = dict(tag='第 10 步 · 我们的发现（共 3 部分之 2）：同样的中考分数',
             title='体系能发现人才。同分时是否公平，取决于我们不知道的事。')
ZH[10] = dict(tag='第 11 步 · 我们的发现（共 3 部分之 3）：差距从哪里开始', title='差距在 15 岁之前就已出现',
              lead='差距大多形成于高中入学之前和入学阶段，经由家庭和社区学校造成。补习只占很小一部分。',
              extra_paras=['说明一个词。“Shapley（沙普利）”是在几件事共同起作用、彼此重叠时，公平分摊功劳的方法，来自博弈论：设想每种机制以各种可能的顺序加入，取它的平均贡献。用它可以让各份额加起来正好等于整个差距，而一次只关闭一项做不到这一点。'], insert_at=1)
ZH[11] = dict(tag='第 12 步 · 我们不知道什么', title='我们不知道什么，以及能解决问题的数据',
              lead='模型只能和它的假设一样好。有些假设我们还无法钉住，现实检验也几乎没有收窄它们。最关键的有两个：早期优势消退得有多快，以及早期能力是否会累积。',
              callout='论文把这些未知变成了 16 个可测量的问题（第 7 节，表 6）。其中几个可以在广州的一所学校内开始：把入学分数、一份简短的家庭调查、寄宿记录和最终考试成绩联系起来。',
              ctas_drop=True)
ZH[12] = dict(kind='text', tag='第 13 步 · 对社会科学研究者有什么用', title='一个可以检查、修改和移植的工具',
              lead='发现本身重要，工具也重要。下面是研究者用它可以做、而一张回归系数表做不到的事。',
              items=[
                  ['说明回归为何会漏掉效果', '模型中高中补习的真实效果始终为正：中间版本为 +0.066 个标准差。但常见的、控制了此前考试成绩的回归，中位估计是 −0.004，并且在 53% 的版本中效果为零或为负。家庭是根据孩子的表现来选择补习的，这种选择可能掩盖真实的收益。这也是关于补习的研究结论不一的原因之一。'],
                  ['每个假设都公开并在范围内变化', '你可以看到哪些结论在全部假设范围内都成立，哪些取决于没人测量过的东西。“假设”标签页列出全部 119 项，以及测试的范围和各自的证据。'],
                  ['规则与参数分开', '招生规则在代码的一部分，不确定的数字在另一部分。换成另一座城市的规则，按该城市的基准重新校准，同一个工具就可以研究北京、上海或首尔。目前的版本只描述广州。'],
                  ['产生一份研究议程', '论文列出 16 个可测量的问题。例如：15 岁之前获得的优势在高中阶段消退得有多快？15 岁时能力更高，是否会加快之后的学习？两场考试有多可靠？其中几个可以用一所学校的数据开始。']],
              callout='单个环节的研究各自回答谜题的一块。模拟把这些块放进同一个体系，让你看到它们如何相互作用，以及缺失的哪一块最关键。',
              links=[['论文第 7 节与表 6：16 个问题', PAPER, '']])
ZH[13] = dict(kind='text', tag='第 14 步 · 局限，直说', title='这项研究不能告诉你什么',
              lead='如果隐藏局限，模拟就可能误导人。局限如下。',
              items=[
                  ['它是模型，不是测量', '结果描述的是在明确假设下的虚拟学生。它不是对广州真实录取差距的估计，也不是对任何一个真实孩子或学校的预测。'],
                  ['起始能力是一个构造', '我们无法直接观察它。它是模型中的一个量，不是能为某个真实学生查到的东西。'],
                  ['校准留下了关键问题', '现实检验几乎没有收窄早期优势消退的速度、早期能力是否累积、以及较富社区师资更好的程度。不同的答案会导致同分时不同的结果（第 10 步和第 12 步）。'],
                  ['基准并不完美', '有些来自全国或混合学段的调查，或来自只覆盖四个省市的 PISA 样本。CFPS 区间是描述性的，不是置信区间。342、97 和 317 个版本的集合相互重叠，所以它们不是独立的验证。'],
                  ['“重点大学”只是替代指标', '模型把同龄人中排名前 10% 视为获得名额。这不是真实大学的名单，换一个分数线，差距的大小也会改变。'],
                  ['只有一座城市', '模型是为广州建立的。它的设计让其他城市可以用同样方式建模，但目前还不描述任何其他城市。'],
                  ['政策的许多目标不在范围之内', '例如“双减”还有减轻学生负担的目标。我们只问：有天赋的贫困学生是否被挤出了重点大学名额。']],
              callout='如果你有数据可以收紧某一项基准，或者你认为我们某个假设有误，请与我们联系或参与贡献。',
              ctas=[dict(label='自己动手调旋钮', action='dials'), dict(label='联系我们或参与贡献', action='github'), dict(label='查看全部 119 项假设', action='assumptions')])
ZH[14] = dict(kind='text', tag='第 15 步 · 获取代码', title='下载、运行，或让你的 AI 来读',
              lead='所有代码、参数来源和已保存的结果都是公开的。你不必相信我们说的任何一个数字。',
              items=[
                  ['让你的 AI 助手去读', f'把本页地址 {EXPLORER} 或 GitHub 仓库 {REPO} 交给你的 AI 助手，请它解释模型、核对某个数字，或重新运行。论文中的每个数字都来自仓库里一个已保存的文件。'],
                  ['下载并运行', '如果你会 Python（3.10 或更高版本，需要 numpy），下载模型压缩包（链接见下）。然后在 research/guangzhou-final 文件夹中运行：python3 final_arms.py 8。它会先检查能否精确重现已保存的结果。接着 python3 final_shapley.py 8 给出六种机制的分解，python3 final_summary.py 写出 final_numbers.json。完整的 20,480 组设定扫描需要几个 CPU 小时。'],
                  ['阅读', '完整的工作论文提供在线版和 PDF。本探索器中的“数学”和“方法”页面用公式和白话步骤介绍模型。']],
              links=[['模型压缩包（zip）：代码、已保存输出和 README', ZIP, ''],
                     ['在线工作论文', PAPER, ''],
                     ['工作论文（PDF）', PDF, ''],
                     ['GitHub 上的最终模型代码', REPO + '/tree/main/research/guangzhou-final', ''],
                     ['GitHub 仓库首页', REPO, ''],
                     ['本探索器', EXPLORER, '']])
ZH_GROUP_TITLES = ['稳健性检验所用的数据', '补习、家庭背景与“双减”', '学校、寄宿、能力与消退', '作为一种方法的微观模拟', '本研究']
zh_groups = []
for (t_en, L), t_zh in zip(EN_GROUPS, ZH_GROUP_TITLES):
    L2 = []
    for a, h, c in L:
        a = a.replace('(no web link; cited in the paper)', '（无网页链接；论文中引用）').replace('(no link; cited in the paper)', '（无链接；论文中引用）')
        if a.startswith('The working paper, with'):
            a = '工作论文，附完整参考文献'
        if a.startswith('The code, data and saved'):
            a = '代码、数据和已保存的结果（GitHub）'
        L2.append((a, h, c))
    zh_groups.append((t_zh, L2))
ZH[15] = dict(kind='text', tag='资料来源与相关论文', title='模型依据的研究',
              lead='以下是与你刚刚读到的内容关系最密切的数据来源和论文。完整的参考文献见论文。',
              links_groups=zh_groups)


# ----------------------------------------------------------------------------------------------- assemble
def link_items(L):
    return [dict(label=a, href=b, note=c) for a, b, c in L]


def assemble(lang, spec):
    old = OLD[lang]
    plan = [(0, 0), (1, 1), (2, None), (3, 2), (4, None), (5, None), (6, None), (7, 5), (8, None), (9, 6), (10, 7), (11, 8), (12, None), (13, None), (14, None), (15, None)]
    beats = []
    for n, oi in plan:
        s = spec[n]
        b = copy.deepcopy(old[oi]) if oi is not None else {}
        for key in ('kind', 'tag', 'title', 'lead', 'subNote', 'callout', 'controlLabel', 'options', 'paras', 'items', 'bars', 'ctas'):
            if key in s and s[key] is not None:
                b[key] = copy.deepcopy(s[key])
        if 'paras_after' in s:
            b['paras'] = b.get('paras', []) + s['paras_after']
        if 'extra_paras' in s:
            ps = b.get('paras', [])
            at = s.get('insert_at', len(ps))
            b['paras'] = ps[:at] + s['extra_paras'] + ps[at:]
        if 'items_patch' in s:
            for k, v in s['items_patch'].items():
                b['items'][k] = v
        if 'items_patch2' in s:
            for k, (title, body) in s['items_patch2'].items():
                b['items'][k] = [title, body if body is not None else b['items'][k][1]]
        if s.get('ctas_drop'):
            b.pop('ctas', None)
        if n == 8:
            b.pop('source', None)
        if 'links' in s:
            b['links'] = link_items(s['links'])
        if 'links_groups' in s:
            b['linkGroups'] = [dict(title=t, links=link_items(L)) for t, L in s['links_groups']]
        beats.append(b)
    return beats


beats = {'en': assemble('en', EN), 'zh': assemble('zh', ZH)}

# The old Chinese same-score bars read 0.98 and 1.11 against 0.96 and 1.10 in the English text and in the paper; use the paper's values
for b in beats['zh']:
    if b.get('tag', '').startswith('第 8 步'):
        for r in b['bars']['rows']:
            if r['text'] == '0.98': r['value'], r['text'] = 0.96, '0.96'
            if r['text'] == '1.11': r['value'], r['text'] = 1.10, '1.10'

# ----------------------------------------------------------------------------------------------- write i18n.js
src = open(os.path.join(D, 'i18n.js')).read()
dec = json.JSONDecoder()
for lang in ('en', 'zh'):
    pos = [m.start() for m in re.finditer(r'storyBeats: \[', src)]
    p = pos[0 if lang == 'en' else 1]
    arr, end = dec.raw_decode(src[p + len('storyBeats: '):])
    new = json.dumps(beats[lang], ensure_ascii=False, indent=2).replace('\n', '\n    ')
    src = src[:p] + 'storyBeats: ' + new + src[p + len('storyBeats: ') + end:]
n = len(beats['en'])
src = re.sub(r'modeStory: "Guided story \(\d+ short steps\)"', f'modeStory: "Guided story ({n} short steps)"', src)
src = re.sub(r'The guided story below has \w+ short steps\.', f'The guided story below has {n} short steps.', src)
src = re.sub(r'modeStory: "故事导览（\d+个简短步骤）"', f'modeStory: "故事导览（{n}个简短步骤）"', src)
src = re.sub(r'下面的导览共[^，]+个简短步骤', f'下面的导览共 {n} 个简短步骤', src)
if '"extremes": {' not in src:
    i = src.index('      "hukou": {', src.index('storyBeats: ', src.index('storyBeats: ') + 5))
    blk = json.dumps(ZHT['extremes'], ensure_ascii=False, indent=2).replace('\n', '\n      ')
    src = src[:i] + '      "extremes": ' + blk + ',\n' + src[i:]
open(os.path.join(D, 'i18n.js'), 'w').write(src)
print('storyBeats', n, 'steps')
