'use strict';

window.GZ_I18N = {
  en: {
    htmlLang: 'en',
    pageTitle: 'Guangzhou Education Explorer · James W. Menefee III · Atlas of Education',
    brandTitle: 'Atlas of Education',
    githubRepo: 'Explorer source on GitHub',
    modeStory: "Guided story (16 short steps)",
    modeExplorer: 'Full Explorer & 119 Assumptions',
    skipToExplorer: 'Skip → Full Explorer',
    backToStory: "← Guided story",
    kicker: "A SIMULATION STUDY OF FAIRNESS IN SCHOOL ADMISSIONS · FINAL MODEL, 8 DECEMBER 2026",
    heroTitle: "Is Guangzhou’s school system fair to talented children from poorer families?",
    heroLead: "I teach at a public high school in Guangzhou. My students board and are at school all day. When I asked about weekend tutoring, they said no. So I asked a bigger question: does the system find talented children, whatever their family, and lift them to where they belong? Is everyone, including my own students, getting a fair shot?",
    researchersSummary: "For researchers: working paper, code and data",
    storyHint: "New here? The guided story below has 16 short steps. Each one explains an idea before it shows a number. Want to test your own ideas? Go to “Set the dials yourself”, just after the story.",
    heroMethod: "We cannot follow real pupils from the high-school entrance exam to the university entrance exam, because those records are not open to researchers. So we built an imaginary city of 40,000 pupils and ran it through Guangzhou’s 2026 admission rules. We tried 20,480 different sets of plausible assumptions, kept the 342 that match what surveys observe, and looked at what holds in all of them.",
    bylineAuthor: 'James W. Menefee III',
    bylineMeta: 'Revision 2.4 baseline (342 retained settings) · explorer updated 8 December 2026',
    badgePrecomputed: 'Results from saved simulations',
    methodsLink: 'How we ran the study',
    mathLink: 'The math and the code',
    heroAnswer: "What we found: the system finds talent, and family advantage gets through on top. Among talented pupils, about 57 in 100 from poorer families reach a selective university place, against about 83 in 100 from richer families. Whether richer pupils are ahead at the same entrance score depends on something we cannot yet measure: how fast an early head start fades. If it fades fast, poorer and richer pupils with the same score do about equally well. If it fades slowly, richer pupils pull ahead. At the same score and the same starting talent, richer pupils are ahead either way.",
    heroEvidence: "This is a model, not a measurement. It is a tool for thinking and for deciding what data to collect, not a prediction for any real pupil or school. Starting ability is a model construct, not something we can observe directly.",
    downloadPaper: 'Read the working paper (8 December 2026)',
    paper15: 'Revision 1.5 draft (PDF)',
    reassignmentPackage: 'Revised independent-switch analysis package',
    originalPackage: 'Revision 1.4 baseline code and results subset',
    choicePackage: 'Separate household-choice follow-up archive',
    packageScope: 'The revised analysis package contains the corrected independent-switch reassignment analysis. The dated archives below preserve the Revision 1.4 baseline and the separate household-choice follow-up.',
    originalPackageSource: 'Revision 1.4 baseline code and results subset (28 Nov 2026)',
    choicePackageSource: 'Separate household-choice follow-up code and results (28 Nov 2026)',
    reassignmentPackageSource: 'Corrected independent-switch reassignment analysis code and results (Revision 1.5)',
    homeInputSource: 'Revision 1.6 family-input and boarding sweep: code and results (GitHub)',
    packageScopeSource: 'The first two archives are preserved baselines and do not by themselves reproduce the corrected reassignment results in the Revision 1.5 draft.',
    storyPrev: '← Previous',
    storyNext: 'Next →',
    storyStepOf: (i, n) => `${i} / ${n}`,
    btnReplay: 'Replay result',
    btnPause: 'Pause',
    btnResume: 'Resume',
    storyBeats: [
      {
        "kind": "mc",
        "tag": "STEP 1 · THE QUESTION",
        "title": "A teacher’s question",
        "lead": "Does a talented child from a poorer family in Guangzhou get the same shot at a top university as a talented child from a richer family? I teach at a public high school in Guangzhou, and that is the question I kept coming back to.",
        "paras": [
          "Two big exams shape the answer. The zhongkao (中考) is the entrance exam for senior high school, taken at about 15. The gaokao (高考) is the national university entrance exam, taken at about 18. Both promise that talent, not family, decides who gets ahead. This study asks how well that promise holds.",
          "My students do not look wealthy. They board, and they are at school all day. When I asked about weekend tutoring, they said no.",
          "Then I found what the researcher Mark Bray calls the “timescapes” of tutoring. The tutoring had not gone. It had moved to the holidays.",
          "Underneath is the question parents care about. Is the system fair by its own terms? Does it find talented children, whatever their family, and raise them to where they belong? Is everyone, including my own students, getting a fair shot?"
        ],
        "subNote": "The blue dot is one imaginary pupil: talented, from one of the poorest tenth of families. The fainter trails are other pupils like her. Does she end up near the top? Press replay to watch."
      },
      {
        "kind": "gates",
        "tag": "STEP 2 · THE ROAD FROM JUNIOR SCHOOL TO UNIVERSITY",
        "title": "The road from junior school to university",
        "lead": "Seven things decide who ends up at a selective university. Here they are in plain words, in the order a pupil meets them. The chart below shows how two imaginary pupils fare at the two main gates.",
        "subNote": "A pupil can be sorted at the high-school entrance, again inside the school, and again at the university exam. Equal chances at one stage can still hide unequal chances at another."
      },
      {
        "kind": "text",
        "tag": "STEP 3 · WHY A SIMULATION",
        "title": "No dataset follows the same pupils all the way",
        "lead": "To answer the question properly, you would follow the same children for years. No public Chinese dataset does that.",
        "callout": "In one line: when the real experiment is impossible and the real data do not exist, a carefully checked model is a way to think clearly and to decide what to measure next.",
        "paras": [
          "You would need each pupil’s starting ability and family wealth. Then their junior-school teachers, their tutoring, whether they board, and their scores on both the zhongkao and the gaokao. Such linked records exist inside government, but researchers cannot get them.",
          "What researchers do have is studies of single stages: one estimate of what tutoring does, another of how teacher quality differs between neighbourhoods, another of boarding. It is tempting to multiply these numbers together. That misses three features of an exam system. First, places are fixed, so one pupil’s gain is another pupil’s loss. Second, early advantages can fade or can compound, and nobody knows which. Third, rules such as quotas, boarding weeks and class re-sorting change how family resources turn into results.",
          "The standard answer is microsimulation: build a computer model of the whole system and run it. Governments and researchers use it when decisions cannot wait for perfect data or cannot be tested by experiment. Europe’s tax and benefit model EUROMOD and the American tax model TAXSIM are microsimulations. So was the redesign of New York City’s high-school admissions match. So were the models behind the American decision to start colorectal-cancer screening at 45 instead of 50 (Section 4.1 of the paper).",
          "A simulation is not a measurement. It cannot tell you what is true in Guangzhou. It can tell you what follows if the assumptions are right, which assumptions matter most, and what data would settle the argument."
        ],
        "links": [
          {
            "label": "Read Section 4.1 of the paper",
            "href": "paper.html",
            "note": "why a simulation, and what it can and cannot do"
          }
        ]
      },
      {
        "kind": "choice",
        "tag": "STEP 4 · THE BIGGEST RULE CHANGE: DOUBLE REDUCTION",
        "title": "Double Reduction: tutoring moved, it did not vanish",
        "lead": "In July 2021, China’s “Double Reduction” policy sharply restricted for-profit tutoring in school subjects for pupils in grades 1 to 9, the years of compulsory schooling.",
        "paras": [
          "We start with this policy because it is the largest recent change to the rules the model has to reproduce, and the one most people ask about first. The chart shows how the school calendar shapes tutoring inside the simulation.",
          "Senior high school, grades 10 to 12, is covered only by reference, and enforcement is looser.",
          "Tutoring did not vanish. It shifted to the holidays, to one-to-one lessons and to formats that are harder to see. This is what Mark Bray calls the timescapes of tutoring: when it happens matters as much as whether it happens (Liu & Bray 2025).",
          "A national survey found about half as many pupils tutoring after the policy, but spending fell by much less (Wei 2026)."
        ],
        "subNote": "Each dot is a share of pupils out of 100. In the simulation, boarders tutor in term far less than day pupils, because the timetable leaves them little time. Holidays are different. Try the buttons.",
        "controlLabel": "Choose a case from the saved simulation:",
        "options": [
          {
            "label": "Boarders and day pupils in term time",
            "topic": "calendar",
            "caseId": "main",
            "pill": "Fitted settings",
            "caption": "In term time about 13 in 100 boarders tutor, against about 28 in 100 day pupils, who have free evenings. About 23 in 100 boarders buy tutoring in at least one holiday."
          },
          {
            "label": "Settings with the most term-time tutoring",
            "topic": "calendar",
            "caseId": "term_high",
            "pill": "Highest third on term-time tutoring",
            "caption": "In the third of settings with the most term-time tutoring, about 18 in 100 boarders and 44 in 100 day pupils tutor in term, and about 19 in 100 boarders tutor in a holiday."
          },
          {
            "label": "Before and after the zhongkao: fitted settings",
            "topic": "grade",
            "caseId": "main",
            "pill": "Fitted settings",
            "caption": "About 23 in 100 pupils are tutored before the zhongkao, and about 34 in 100 academic-track pupils after it."
          },
          {
            "label": "If the 2021 restriction had not happened",
            "topic": "grade",
            "caseId": "no_restriction",
            "pill": "No 2021 restriction",
            "caption": "Without the 2021 restriction about 34 in 100 pupils would be tutored before the zhongkao, instead of 23. After the zhongkao nothing changes: about 34 in 100."
          }
        ],
        "callout": "These figures come from the 342 fitted settings of the model. They show how the school calendar shapes tutoring in the simulation, not how much tutoring there is in Guangzhou.",
        "source": {
          "label": "Read the 2021 directive (Chinese)",
          "href": "https://www.mee.gov.cn/zcwj/zyygwj/202107/t20210724_849863.shtml"
        }
      },
      {
        "tag": "STEP 5 · HOW THE IMAGINARY CITY WORKS",
        "title": "40,000 imaginary pupils, real 2025–2026 rules",
        "lead": "The model is a city of 40,000 imaginary pupils. We run them through Guangzhou’s admission rules and watch where they end up.",
        "subNote": "The Assumptions tab lists all 119 assumptions, with the range tested and the evidence for each. The Math and Methods pages give the full rules.",
        "paras": [
          "Each pupil is given a starting ability, a family (richer or poorer), a neighbourhood and a junior school. Then the year-by-year story begins. Some families buy tutoring. Some pupils board. Some neighbourhoods have better teachers. At about 15 every pupil sits the zhongkao, and the model applies the real 2025–2026 rules for quota places, local registration (hukou, 户口) and school places. Pupils who enter an academic high school are sorted again inside the school, and at about 18 they sit the gaokao. The top 10% of the cohort count as winning a selective university place.",
          "Many facts are uncertain. How much does tutoring help? How fast do early advantages fade? Instead of picking one guess for each, we try many. “Monte Carlo” is the name for repeating an experiment many times with random draws. Here every run is a different, plausible version of the city. The question then becomes: what is true in all of them, or in most of them?",
          "Behind the model sit seven main assumptions. Here is each one, and where it comes from."
        ],
        "items": [
          [
            "The admission rules",
            "Official 2026 Guangzhou admission rules: quota places, hukou, school places and exam stages."
          ],
          [
            "How much family background matters for scores",
            "PISA 2018 for Beijing, Shanghai, Jiangsu and Zhejiang: family background explains 12.6% of the differences in 15-year-olds’ scores. We kept only versions between 8% and 17%."
          ],
          [
            "How many pupils take tutoring",
            "Surveys in Guangzhou (Liu et al. 2024) and nationally (Wei 2026). We kept versions with 15% to 30% tutoring before high-school entry and 20% to 40% of academic-track pupils after it. We also asked that, before entry, pupils in the richest quarter of families tutor 2.5 to 6 times as often as those in the poorest quarter, and we set aside versions where local demand for public places looked too high (an assumed ceiling of 0.90)."
          ],
          [
            "How much tutoring helps",
            "Chinese studies, which mostly find small or no effects, and Korean studies, which find larger ones. We test the whole range, with the Korean results as the strong case."
          ],
          [
            "How fast school-driven gains fade",
            "Jacob, Lefgren and Sims (2010) show that gains from a good year at school fade fast. How fast the advantage from home fades is not known, so we let it fade at its own, slower rate and test it."
          ],
          [
            "Whether early skill compounds",
            "Research in other countries says early skill can build on itself, but we found no estimate for pupils between the zhongkao and the gaokao. So we let a dial run from “a head start only fades” to “a head start keeps building”, and show what each does."
          ],
          [
            "How many pupils board",
            "Bed counts in the 2026 school list. Beds are not boarders: an empty or shared bed still counts, so the true share may be higher or lower."
          ]
        ],
        "ctas": [
          {
            "label": "See all assumptions",
            "action": "assumptions"
          },
          {
            "label": "How we ran the study",
            "action": "methods"
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 6 · HOW WE FIT IT TO THE REAL WORLD",
        "title": "20,480 versions of the city, 342 kept",
        "lead": "A model that is free to take any values proves nothing. So we checked each version of the city against real survey data, and kept only the versions that match.",
        "paras": [
          "The model has 42 uncertain inputs. Examples are how much the home environment shapes skill at age 15, how effective tutoring is, and how fast early advantages fade. We drew 20,480 combinations of these 42 inputs, each within a stated plausible range, and simulated 40,000 pupils for each combination.",
          "We then kept only the combinations that reproduce four real-world benchmarks at the same time, plus one more screen. This is called calibration. Only 342 of the 20,480 combinations (1.67%) pass every test.",
          "Every input is also labelled by how strong its evidence is. There are five tiers: (1) direct measurement in Guangzhou; (2) measurement elsewhere in China; (3) international evidence, such as the French boarding-school lotteries studied by Behaghel and colleagues (2017); (4) an informed assumption from theory or from teachers’ observation; and (5) a relationship nobody has measured, which we sweep across a wide range.",
          "It is worth being plain about what this fitting does and does not do. It tightens the tutoring inputs a lot. It leaves almost untouched how fast early advantages fade in senior high and how much better teachers are in richer neighbourhoods. Those are exactly the open questions the paper’s research agenda is built around."
        ],
        "items": [
          [
            "1 · Family wealth and the zhongkao",
            "Family wealth should explain 8% to 17% of the differences in zhongkao scores. The anchor is PISA 2018 for Beijing, Shanghai, Jiangsu and Zhejiang, where family background explains 12.6% of the differences in 15-year-olds’ scores."
          ],
          [
            "2 · Tutoring before the zhongkao",
            "Between 15% and 30% of pupils should be tutored before the zhongkao, after the 2021 rules. This comes from national household surveys (Wei 2026, China Institute for Educational Finance Research)."
          ],
          [
            "3 · The rich and poor tutoring gap",
            "Pupils in the richest quarter of families should tutor 2.5 to 6.0 times as often as pupils in the poorest quarter before the zhongkao. Same survey source."
          ],
          [
            "4 · Tutoring in senior high",
            "Between 20% and 40% of academic-track pupils should be tutored in senior high."
          ],
          [
            "Plus a local-demand screen",
            "We set aside versions where local demand for public places looked too high (an assumed ceiling of 0.90)."
          ]
        ],
        "bars": {
          "title": "How much did the real-world checks narrow each input? (spread after ÷ spread before)",
          "max": 1.0,
          "markLabel": "A value near 0 means the data pinned the input down. A value of 1.00 means the data told us nothing about it.",
          "rows": [
            {
              "label": "Senior-high holiday tutoring share",
              "value": 0.37,
              "text": "0.37"
            },
            {
              "label": "Share tutored before the zhongkao",
              "value": 0.81,
              "text": "0.81"
            },
            {
              "label": "How steeply tutoring rises with wealth",
              "value": 0.83,
              "text": "0.83"
            },
            {
              "label": "Home advantage before 15",
              "value": 0.93,
              "text": "0.93"
            },
            {
              "label": "How fast early advantages fade in senior high",
              "value": 1.0,
              "text": "1.00"
            },
            {
              "label": "Better teachers in richer neighbourhoods",
              "value": 1.0,
              "text": "1.00"
            }
          ],
          "note": "Appendix D, Table D1: the standard deviation of each input among the 342 kept versions, divided by its standard deviation among all 20,480."
        },
        "links": [
          {
            "label": "Appendix D of the paper: calibration, filtering and what it pins down",
            "href": "paper.html",
            "note": "Tables D1 to D3"
          },
          {
            "label": "Code and saved results for the 20,480-setting sweep (GitHub)",
            "href": "https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-revision-2.6",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 7 · A FROZEN MODEL AND TWO ROBUSTNESS CHECKS",
        "title": "Do the conclusions change if we check against national data?",
        "lead": "Once the 342-version model was settled, we froze it. Then we rechecked it against a different source, without touching the original.",
        "callout": "What these checks mean: the conclusions held up, and did not hinge on one calibration choice. What they do not mean: they do not prove the simulation correct. The CFPS bands are descriptive, not confidence intervals, and they cover the whole country, not Guangzhou. Part of the match is also built in, because the screen sits within a band around Yang’s numbers.",
        "paras": [
          "The new source is Yang (2026). Using the China Family Panel Studies (CFPS), a long-running national survey, Yang measured how many Chinese children aged 12 to 18 take tutoring before and after the 2021 rules, and how tutoring rises with family income. These are national figures, covering urban and rural families across China, not Guangzhou alone.",
          "We ran the same 20,480 combinations again, widened a few tutoring inputs, and added bands (plus or minus 25%) around Yang’s numbers. Check A keeps all four original Guangzhou benchmarks and adds three CFPS bands. 97 versions pass. Check B drops the tutoring-quartile benchmark. 317 versions pass.",
          "The headline results did not change. The equal-ability ratio T (richer pupils’ chance divided by poorer pupils’ chance at the same starting ability) is 1.72 in the original model, 1.68 under Check A and 1.70 under Check B. The same-score ratio S is 1.05 in all three. The ranking of the mechanisms that make up the gap held up as well: home environment first, then neighbourhood teachers (Appendix F5).",
          "We also tried alternative screens in the original model: dropping the PISA benchmark (753 versions) and swapping the tutoring ratio for an absolute gap (324 versions). The conclusions were similar (Appendix D, Tables D2 and D3)."
        ],
        "bars": {
          "title": "The equal-ability ratio T: richer pupils’ chance ÷ poorer pupils’ chance",
          "max": 2.0,
          "mark": 1,
          "markLabel": "The dark line marks 1.00: equal chances.",
          "rows": [
            {
              "label": "Original model (342 versions)",
              "value": 1.72,
              "text": "1.72"
            },
            {
              "label": "National-data Check A (97 versions)",
              "value": 1.682,
              "text": "1.68"
            },
            {
              "label": "National-data Check B (317 versions)",
              "value": 1.699,
              "text": "1.70"
            }
          ],
          "note": "Appendix F5, Table F5. The same-score ratio S is 1.048, 1.050 and 1.052."
        },
        "links": [
          {
            "label": "Yang (2026), Economies 14(9), 415: the paper behind the national figures",
            "href": "https://doi.org/10.3390/economies14090415",
            "note": ""
          },
          {
            "label": "China Family Panel Studies (CFPS), Peking University",
            "href": "https://www.isss.pku.edu.cn/cfps/en/",
            "note": ""
          },
          {
            "label": "Code and results for the two robustness checks (GitHub)",
            "href": "https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-cfps-recal",
            "note": ""
          },
          {
            "label": "Appendices F5 and D of the paper",
            "href": "paper.html",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 8 · HOW WE MEASURE FAIRNESS",
        "title": "Four ways to ask: is it fair?",
        "lead": "Fairness can mean different things. We use four measures, and three ratios named S, S* and T. Each starts with an everyday question.",
        "items": [
          [
            "1 · Chances for talented pupils (the ratio T)",
            "Take pupils who start in the top tenth for ability. How many in 100 from poorer families reach a selective university place? How many from richer families? “Poorer” means the lowest 40% of local families by wealth. “Richer” means the highest 40%. Dividing the richer chance by the poorer chance at the same starting ability gives the ratio we call T. In the middle version of the city, T is 1.72."
          ],
          [
            "2 · Same score, same chance? (the ratio S)",
            "Take two pupils with the same zhongkao score, one poorer and one richer. Do they have the same chance of a selective place? It depends on how fast an early head start fades, and we cannot yet tell how fast. If it fades fast, the richer pupil’s chance divided by the poorer pupil’s is about 0.96, so the two do about equally well. If it fades slowly, the ratio is about 1.10. (1.00 means equal.)"
          ],
          [
            "3 · Same score and same talent, same chance? (the ratio S*)",
            "Now take two pupils with the same score and the same starting ability. The richer pupil is about a third more likely to get in: the ratio is 1.36, whether early advantages fade fast or slowly. Why the difference from the question above? At the same score, a poorer pupil has usually started with more ability, because the richer pupil’s score was lifted by help at home and in neighbourhood schools. Once ability is equal too, any head start that survives or compounds puts the richer pupil ahead."
          ],
          [
            "4 · An inequality index",
            "This works like the Gini index for income. It asks how concentrated selective places are among richer families. A system that gave places purely by talent would still show some concentration, because in the model talent and wealth are slightly linked. The extra part is what we call family advantage."
          ]
        ],
        "bars": {
          "title": "Richer pupils’ chance ÷ poorer pupils’ chance",
          "max": 1.5,
          "mark": 1,
          "markLabel": "The dark line marks 1.00: equal chances.",
          "rows": [
            {
              "label": "Same entrance score, early advantages fade fast",
              "value": 0.96,
              "text": "0.96"
            },
            {
              "label": "Same entrance score, early advantages fade slowly",
              "value": 1.1,
              "text": "1.10"
            },
            {
              "label": "Same score and same talent",
              "value": 1.36,
              "text": "1.36"
            }
          ],
          "note": "Middle values across the 342 versions. The first two bars use the 94 versions where early advantages fade fast (fade rate 0.67 or more) and the 120 where they fade slowly (below 0.33). Across versions, they range from 0.80 to 1.21 and from 0.94 to 1.27, and the third from 1.15 to 1.69."
        }
      },
      {
        "kind": "choice",
        "tag": "STEP 9 · WHAT WE FOUND (1 OF 3): POOREST TENTH AGAINST RICHEST TENTH",
        "title": "At the two ends, the gap nearly doubles",
        "lead": "Start with the two ends of the wealth scale. Take able pupils: those who start in the top tenth for ability. About 44 in 100 of those from the poorest tenth of families reach a selective university place. For the richest tenth, it is about 90 in 100.",
        "subNote": "Each dot is the middle result across the 342 versions of the city. The line shows the range holding 90 in 100 versions.",
        "controlLabel": "Compare:",
        "options": [
          {
            "label": "Poorest vs richest tenth",
            "topic": "extremes",
            "caseId": 0,
            "pill": "Top-tenth ability · poorest and richest tenths of families",
            "caption": "About 44 in 100 able pupils from the poorest tenth reach a selective place, against about 90 in 100 from the richest tenth."
          },
          {
            "label": "Poorer vs richer 40%",
            "topic": "access",
            "caseId": 2,
            "pill": "Top-tenth ability · poorer and richer 40% of families",
            "caption": "About 57 in 100 able pupils from the poorer 40% reach a selective place, against about 83 in 100 from the richer 40%."
          },
          {
            "label": "Top 5% ability, the two tenths",
            "topic": "access",
            "caseId": 1,
            "pill": "Top-5% ability · poorest and richest tenths",
            "caption": "Even among the very ablest, the poorest tenth reach a selective place at about 69 in 100, against about 97 in 100 for the richest tenth."
          },
          {
            "label": "Top 20% ability, the two tenths",
            "topic": "access",
            "caseId": 5,
            "pill": "Top-20% ability · poorest and richest tenths",
            "caption": "Among the top fifth for ability, about 22 in 100 of the poorest tenth reach a selective place, against about 71 in 100 of the richest tenth."
          },
          {
            "label": "Without home inputs",
            "topic": "extremes",
            "caseId": 1,
            "pill": "Wealth-linked home inputs removed",
            "caption": "With the wealth-linked home inputs switched off, the poorest tenth rises to about 62 in 100 and the richest tenth falls to about 83 in 100. The paired change for the poorest tenth is +17.8 points."
          },
          {
            "label": "Without teacher gradient",
            "topic": "extremes",
            "caseId": 2,
            "pill": "Neighbourhood teacher gradient removed",
            "caption": "With neighbourhood differences in junior-school teachers switched off, the poorest tenth rises to about 51 in 100 (+5.4 points)."
          },
          {
            "label": "Without tutoring",
            "topic": "extremes",
            "caseId": 3,
            "pill": "Tutoring before the zhongkao removed",
            "caption": "With tutoring before the zhongkao switched off, the poorest tenth moves from about 44 to about 45 in 100 (+0.6 points)."
          },
          {
            "label": "Without all three early inputs",
            "topic": "extremes",
            "caseId": 5,
            "pill": "Home inputs, teacher gradient and early tutoring all removed",
            "caption": "With all three early inputs removed, the poorest tenth reaches about 69 in 100 and the richest tenth about 80 in 100. The two ends move toward each other but do not meet."
          }
        ],
        "paras": [
          "That is a gap of 44.5 points between equally able children, in the middle of the 342 versions of the city. For the poorer 40% against the richer 40% of families, the figures are 56.7 and 82.8 (a gap of 25.7 points). The nearer you look to the poorest families, the larger the gap.",
          "There are two ways to read this. As a floor, many able pupils from the poorest tenth still win a place. As fair competition, they have about half the chance of an equally able pupil from the richest tenth. Both are true at once.",
          "Use the buttons to compare other cut-offs, and to switch off one early input at a time on the same cohorts. Switching off the wealth-linked home inputs lifts the poorest tenth from 44.3 to 62.1 in 100, and lowers the richest tenth from 89.7 to 83.0. Switching off tutoring before the zhongkao barely changes the poorest tenth (+0.6 points).",
          "Cost does not look like the barrier in the model. A regulated year of tuition and dormitory (¥3,350) is about 4.7% of the simulated family income of an able poorest-tenth pupil who wins a place (median ¥71,290; Appendix F3)."
        ],
        "links": [
          {
            "label": "Appendix F3 of the paper: extreme-decile counterfactuals and affordability",
            "href": "paper.html",
            "note": ""
          }
        ]
      },
      {
        "kind": "choice",
        "tag": "STEP 10 · WHAT WE FOUND (2 OF 3): THE SAME ENTRANCE SCORE",
        "title": "The system finds talent. Whether it is fair at the same score depends on what we don’t know.",
        "lead": "Take talented pupils: those who start in the top tenth for ability. About 57 in 100 of those from poorer families reach a selective university place. For richer families it is about 83 in 100.",
        "paras": [
          "So the system does find talent: many able pupils from every kind of family reach a selective place. But family advantage gets through on top. Selective places are more concentrated among richer families than ability alone would produce: a Gini-style concentration index of 0.32, against 0.16 if places went purely by starting ability. That comparison describes the model; it does not split the gap into causes.",
          "Whether richer pupils are ahead at the same entrance score is a conditional answer. It depends on how fast an early head start fades, and no available data can tell us how fast. If it fades fast, the ratio of richer to poorer chances at the same score is about 0.96: poorer pupils do as well. If it fades slowly, it is about 1.10: richer pupils are ahead by about a tenth. At the same score and the same talent, richer pupils are ahead either way."
        ],
        "subNote": "Each dot is the middle result across versions of the city. The line shows the spread: 90 in 100 versions fall inside it.",
        "controlLabel": "Compare sets of versions:",
        "options": [
          {
            "label": "All 342 versions",
            "topic": "fitted",
            "caseId": 1,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "All 342 versions that match the surveys",
            "caption": "The middle result across all 342 versions: about 57 in 100 poorer pupils and 83 in 100 richer pupils reach a selective place."
          },
          {
            "label": "Early advantages fade fast",
            "topic": "fitted",
            "caseId": 2,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "94 versions where early advantages fade fast",
            "caption": "When a head start fades fast, poorer pupils do better: about 61 in 100, against 83 in 100 for richer pupils. At the same score the two groups do about equally well (ratio 0.96)."
          },
          {
            "label": "Early advantages fade slowly",
            "topic": "fitted",
            "caseId": 3,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "120 versions where early advantages fade slowly",
            "caption": "When a head start fades slowly, poorer pupils fall further behind: about 53 in 100, against 83 in 100 for richer pupils. At the same score richer pupils are ahead (ratio 1.10)."
          },
          {
            "label": "Home advantage fades slowly",
            "topic": "fitted",
            "caseId": 4,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "101 versions where home advantage fades slowly",
            "caption": "When the advantage from home fades slowly, poorer pupils do a little worse: about 55 in 100, against 83 in 100 for richer pupils."
          },
          {
            "label": "Tutoring helps strong pupils much more",
            "topic": "fitted",
            "caseId": 5,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "122 versions where tutoring helps stronger pupils much more",
            "caption": "Even when tutoring helps strong pupils much more than others, the answer barely moves: about 57 in 100 poorer pupils and 83 in 100 richer pupils."
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 11 · WHAT WE FOUND (3 OF 3): WHERE THE GAP OPENS",
        "title": "The gap opens before age 15",
        "lead": "Most of the gap forms before and at the high-school entrance stage. It comes through home and neighbourhood schooling. Tutoring accounts for only a small part.",
        "paras": [
          "We ran each version of the city again with one thing switched off. Cutting the link between family wealth and help at home closed about half of the gap: 14 points of 26. Removing the neighbourhood differences in junior-school teachers closed about 4 points.",
          "A plain note on one word. “Shapley” is a way of sharing out credit fairly when several things work together and overlap. It comes from game theory: imagine each mechanism joining the team in every possible order, and give each its average contribution. We use it so that the shares add up to the whole gap, which switching things off one at a time cannot do.",
          "Switched off on its own, tutoring closes about 2 points (1.6). Sharing out the overlaps between factors fairly (a Shapley split of 23.7 points), home before age 15 accounts for about 61% of the gap, neighbourhood junior-school teachers 20%, alternative admission routes 10%, all tutoring 9% (about 2 points), and premium kindergarten 3%, while boarding narrows it by 3%. Boarding limits how much family money can add later: if every pupil lived at home, the gap would be about 1 point wider.",
          "One more thing. In the model, families buy tutoring after they see how the child is doing. A simple comparison of tutored and untutored pupils can then show no benefit, or even a harm, although in every version tutoring really does raise scores (by about 0.07 of a standard deviation in the middle version). A regression of senior-high exam scores on tutoring that controls for earlier scores finds zero or a negative effect in 53% of versions. This is how studies can find null or negative effects even when tutoring helps.",
          "What about Double Reduction? For the question asked here, whether talented poorer pupils are pushed out of selective places, a ban on tutoring before high school has no detectable effect: in all 64 versions we checked on nine cohorts, its estimated effect changed sign from one cohort to the next, so it cannot be told apart from chance variation. Across all 342 versions its middle effect on the gap is about zero (+0.001 points). Its other aims, such as reducing the burden on pupils, are outside this question."
        ],
        "bars": {
          "title": "How many points of the 26-point gap does each factor account for?",
          "max": 26,
          "rows": [
            {
              "label": "Family wealth shaping help at home",
              "value": 13.6,
              "text": "13.6"
            },
            {
              "label": "Neighbourhood differences in junior-school teachers",
              "value": 4.2,
              "text": "4.2"
            },
            {
              "label": "The learning effect of tutoring",
              "value": 1.6,
              "text": "1.6"
            }
          ],
          "note": "The middle gap is 25.7 points (the two middle rates, 82.8 and 56.7, differ by 26.1 because a middle of differences is not a difference of middles). Each factor is switched off on its own, and they overlap, so they do not add up."
        }
      },
      {
        "kind": "slider",
        "tag": "STEP 12 · WHAT WE DO NOT KNOW",
        "title": "What we don’t know, and the data that would settle it",
        "lead": "The model is only as good as its assumptions. Some of them we cannot yet pin down, and the real-world checks barely narrow them. Two matter most: how fast early advantages fade, and whether early skill compounds.",
        "subNote": "Slide to compare. Among the 342 fitted settings, when little of the early advantage fades, about 51 in 100 talented poorer pupils reach a selective place. When most of it fades, about 61 do.",
        "controlLabel": "Share of the early advantage that fades:",
        "topic": "fade",
        "startIdx": 3,
        "metric": "Share reaching a selective university place (%)",
        "interval": "Dot: middle result. Line: the range holding 90 in 100 runs in that group.",
        "labels": [
          "0–15% fades",
          "15–30% fades",
          "30–45% fades",
          "45–60% fades",
          "60–75% fades",
          "75–90% fades"
        ],
        "chartCaption": "Each group collects the runs in which that share of the early advantage fades by senior high school. Poorer means the lowest 40% of families by wealth; richer, the highest 40%.",
        "bulletsLead": "These are the data that would settle what we cannot yet pin down:",
        "bullets": [
          "Records that follow the same pupils from zhongkao to gaokao, with their family background.",
          "Test scores repeated for the same teenagers over several years, to show whether early skill builds on itself.",
          "How much contact boarders really have with their families.",
          "How much tutoring actually raises test scores in China.",
          "How much the biggest tutoring buyers spend.",
          "Real boarding shares, school by school."
        ],
        "callout": "The paper turns these unknowns into 16 measurable questions (Section 7, Table 6). Several of them could be started inside a single Guangzhou school by linking entrance scores, a short household survey, boarding records and final exam results."
      },
      {
        "kind": "text",
        "tag": "STEP 13 · WHY THIS IS USEFUL TO SOCIAL SCIENTISTS",
        "title": "A tool you can inspect, change and carry elsewhere",
        "lead": "The finding matters, but so does the tool. Here is what a researcher can do with it that a table of regression coefficients cannot.",
        "callout": "Single-stage studies each answer a piece of the puzzle. A simulation puts the pieces in one system, so you can see how they interact and which missing piece matters most.",
        "items": [
          [
            "It shows why regressions can miss effects",
            "In the model, the true effect of senior-high tutoring is always positive: +0.066 of a standard deviation in the middle version. Yet the usual regression, which controls for earlier test scores, returns a middle estimate of −0.004 and a zero or negative effect in 53% of versions. Families choose tutoring because of how the child is doing. That selection can hide a real benefit. It is one reason studies of tutoring disagree."
          ],
          [
            "Every assumption is explicit and swept",
            "You can see which conclusions hold across the whole range of assumptions and which depend on something nobody has measured. The Assumptions tab lists all 119, with the range tested and the evidence behind each."
          ],
          [
            "Rules are kept apart from parameters",
            "The admission rules are one part of the code and the uncertain numbers are another. Swap in a different city’s rules, recalibrate against that city’s benchmarks, and the same tool can study Beijing, Shanghai or Seoul. This version describes only Guangzhou."
          ],
          [
            "It produces a research agenda",
            "The paper lists 16 measurable questions. For example: how quickly do advantages gained before 15 fade in senior high? Does higher skill at 15 speed up later learning? How reliable are the two exams? Several can begin with data from one school."
          ]
        ],
        "links": [
          {
            "label": "Section 7 and Table 6 of the paper: the 16 questions",
            "href": "paper.html",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 14 · THE LIMITS, PLAINLY",
        "title": "What this study cannot tell you",
        "lead": "A simulation can mislead if its limits are hidden. Here they are.",
        "callout": "If you have data that could tighten a benchmark, or you think we got an assumption wrong, please get in touch or contribute.",
        "items": [
          [
            "It is a model, not a measurement",
            "The results describe imaginary pupils under stated assumptions. They are not estimates of Guangzhou’s actual admission gaps and not a prediction for any real child or school."
          ],
          [
            "Starting ability is a construct",
            "We cannot observe it directly. It is a model quantity, not something we can look up for a real pupil."
          ],
          [
            "The fitting leaves key questions open",
            "The real-world checks barely narrow how fast early advantages fade, whether early skill compounds, or how much better teachers are in richer neighbourhoods. Different answers give different results at the same score (steps 10 and 12)."
          ],
          [
            "The benchmarks are imperfect",
            "Several come from national or mixed-stage surveys, or from a PISA sample that covers four provinces and cities. The CFPS bands are descriptive, not confidence intervals. The sets of 342, 97 and 317 versions overlap, so they are not independent validations."
          ],
          [
            "“Selective university” is a stand-in",
            "The model counts the top 10% of the cohort as winning one. This is not a list of real universities, and a different cut-off changes the size of the gap."
          ],
          [
            "One city",
            "The model is built for Guangzhou. It is designed so that other cities can be modelled the same way, but it does not yet describe any other."
          ],
          [
            "Many aims of policy are out of scope",
            "For example, Double Reduction also aims to cut the burden on pupils. We ask only whether talented poorer pupils are pushed out of selective places."
          ]
        ],
        "ctas": [
          {
            "label": "Set the dials yourself",
            "action": "dials"
          },
          {
            "label": "Get in touch or contribute",
            "action": "github"
          },
          {
            "label": "Check all 119 assumptions",
            "action": "assumptions"
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 15 · GET THE CODE",
        "title": "Download it, run it, or point your AI at it",
        "lead": "All the code, parameter sources and saved results are public. You do not have to take our word for any number.",
        "items": [
          [
            "Point your AI assistant at it",
            "Give your AI assistant this page’s address, https://treymodels.github.io/atlas-of-education/guangzhou-explorer/, or the GitHub repository, https://github.com/TreyModels/atlas-of-education, and ask it to explain the model, check a number or rerun it. Every number in the paper comes from a saved file in the repository."
          ],
          [
            "Download and run it",
            "If you know Python (3.10 or later, with numpy), download the model bundle (the link is below). Then, in the folder research/guangzhou-final, run: python3 final_arms.py 8. It first checks that it reproduces the saved results exactly. Then python3 final_shapley.py 8 gives the six-mechanism decomposition and python3 final_summary.py writes final_numbers.json. The full 20,480-setting sweep takes several CPU-hours."
          ],
          [
            "Read",
            "The full working paper is online and as a PDF. The Math and Methods pages in this Explorer give the model in equations and in plain steps."
          ]
        ],
        "links": [
          {
            "label": "Model bundle (zip): code, saved outputs and README",
            "href": "../research/guangzhou/model.zip",
            "note": ""
          },
          {
            "label": "Working paper online",
            "href": "paper.html",
            "note": ""
          },
          {
            "label": "Working paper (PDF)",
            "href": "../research/guangzhou/paper.pdf",
            "note": ""
          },
          {
            "label": "Final model code on GitHub",
            "href": "https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-final",
            "note": ""
          },
          {
            "label": "Repository root on GitHub",
            "href": "https://github.com/TreyModels/atlas-of-education",
            "note": ""
          },
          {
            "label": "This Explorer",
            "href": "https://treymodels.github.io/atlas-of-education/guangzhou-explorer/",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "SOURCES AND RELATED PAPERS",
        "title": "Research the model builds on",
        "lead": "These are the data sources and papers most closely behind what you have just read. The full reference list is in the paper.",
        "linkGroups": [
          {
            "title": "Data behind the robustness checks",
            "links": [
              {
                "label": "China Family Panel Studies (CFPS), Institute of Social Science Survey, Peking University",
                "href": "https://www.isss.pku.edu.cn/cfps/en/",
                "note": ""
              },
              {
                "label": "Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. Economies, 14(9), 415",
                "href": "https://doi.org/10.3390/economies14090415",
                "note": ""
              }
            ]
          },
          {
            "title": "Tutoring, family background and Double Reduction",
            "links": [
              {
                "label": "Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring. Oxford Review of Education, 44(2), 221–238",
                "href": "https://doi.org/10.1080/03054985.2017.1389710",
                "note": ""
              },
              {
                "label": "Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children’s educational performance in contemporary China. Chinese Sociological Review, 48(1), 64–82",
                "href": "https://doi.org/10.1080/21620555.2015.1096193",
                "note": ""
              },
              {
                "label": "Bray, M. (2024). Timescapes of shadow education. Globalisation, Societies and Education, 22(5), 890–903",
                "href": "https://doi.org/10.1080/14767724.2022.2143330",
                "note": ""
              },
              {
                "label": "Liu, J., & Bray, M. (2025). Parental heuristics and demand for private tutoring after Double Reduction. International Journal of Educational Development, 119, 103451",
                "href": "https://doi.org/10.1016/j.ijedudev.2025.103451",
                "note": ""
              },
              {
                "label": "Liu, D., Morgan, W. J., Zhang, X., & Wu, W. (2024). Private tutoring before and after the “double-reduction” policy in China. SAGE Open, 14(2)",
                "href": "https://doi.org/10.1177/21582440241255864",
                "note": ""
              },
              {
                "label": "Wei, Y. (2024). Household expenditure on education in China: Key findings from the CIEFR-Household Surveys. ECNU Review of Education, 7(3), 738–761",
                "href": "https://doi.org/10.1177/20965311241243389",
                "note": ""
              },
              {
                "label": "Wei, Y. (2026). Off-campus tutoring participation, household investment, and structural change, 2017–2025. Research Brief 2026 No. 16, China Institute for Educational Finance Research, Peking University (no web link; cited in the paper)",
                "href": null,
                "note": ""
              },
              {
                "label": "Nickow, A., Oreopoulos, P., & Quan, V. (2024). The promise of tutoring for PreK–12 learning. American Educational Research Journal, 61(1), 74–107",
                "href": "https://doi.org/10.3102/00028312231208687",
                "note": ""
              }
            ]
          },
          {
            "title": "Schools, boarding, skills and fade-out",
            "links": [
              {
                "label": "OECD (2019). PISA 2018 results (Volume II): Where all students can succeed",
                "href": "https://doi.org/10.1787/b5fd1b8f-en",
                "note": ""
              },
              {
                "label": "Behaghel, L., de Chaisemartin, C., & Gurgand, M. (2017). Ready for boarding? American Economic Journal: Applied Economics, 9(1), 140–164",
                "href": "https://doi.org/10.1257/app.20150090",
                "note": ""
              },
              {
                "label": "Jacob, B. A., Lefgren, L., & Sims, D. P. (2010). The persistence of teacher-induced learning. Journal of Human Resources, 45(4), 915–943",
                "href": "https://doi.org/10.3368/jhr.45.4.915",
                "note": ""
              },
              {
                "label": "Cunha, F., & Heckman, J. J. (2007). The technology of skill formation. American Economic Review, 97(2), 31–47",
                "href": "https://doi.org/10.1257/aer.97.2.31",
                "note": ""
              },
              {
                "label": "Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances. China Economic Review, 55, 143–167",
                "href": "https://doi.org/10.1016/j.chieco.2019.03.004",
                "note": ""
              }
            ]
          },
          {
            "title": "Microsimulation as a method",
            "links": [
              {
                "label": "Sutherland, H., & Figari, F. (2013). EUROMOD: The European Union tax-benefit microsimulation model. International Journal of Microsimulation, 6(1), 4–26",
                "href": "https://microsimulation.pub/articles/00075/",
                "note": ""
              },
              {
                "label": "Feenberg, D., & Coutts, E. (1993). An introduction to the TAXSIM model. Journal of Policy Analysis and Management, 12(1), 189–194",
                "href": "https://doi.org/10.2307/3325474",
                "note": ""
              },
              {
                "label": "Knudsen, A. B., et al. (2021). Colorectal cancer screening: An updated modeling study for the US Preventive Services Task Force. JAMA, 325(19), 1998–2011",
                "href": "https://doi.org/10.1001/jama.2021.5746",
                "note": ""
              },
              {
                "label": "Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2009). Strategy-proofness versus efficiency in matching with indifferences: Redesigning the NYC high school match. American Economic Review, 99(5), 1954–1978 (no link; cited in the paper)",
                "href": null,
                "note": ""
              }
            ]
          },
          {
            "title": "This study",
            "links": [
              {
                "label": "The working paper, with the full reference list",
                "href": "paper.html",
                "note": ""
              },
              {
                "label": "The code, data and saved results (GitHub)",
                "href": "https://github.com/TreyModels/atlas-of-education",
                "note": ""
              }
            ]
          }
        ]
      }
    ],
    opening: {"chart": "One imaginary pupil, and others like her", "axis": "From starting ability to final rank", "cohort": "One example group", "scrub": "Scrub through the replay", "caption": "The bright trail follows one imaginary pupil from her starting rank in ability (92nd percentile) to her final rank in the simulation (86th percentile). The faint trails are other talented pupils from poorer families in the same example group. The curves between the two ends are drawn for illustration."},
    gates: {"steps": [["Zhongkao (中考) · the high-school entrance exam", "Around age 15, scores and the number of places decide who enters an academic high school and who goes to vocational school."], ["Quota places for each junior school (指标到校)", "Elite high schools reserve some places for every junior school in their area. A strong pupil at a weaker school can win one of these places without beating the whole city."], ["Hukou (户口) · household registration", "Local registration opens more routes into public high schools than non-local registration does. In the model, local and non-local pupils face different rules."], ["Elite high schools", "A small number of top schools take the highest scorers. Their graduates often go on to selective universities."], ["Banded classes and re-banding", "Inside a school, pupils are placed in classes by level. Strong pupils can later be moved up a band. In a school in the city’s top fifth, re-banding can put a pupil into what is in effect a top-10% class."], ["Gaokao (高考) · the university entrance exam", "Pupils compete again, this time for university places."], ["A selective university place", "In the model, the top 10% of the cohort counts as winning one. This is a stand-in for selective universities, not a list of real ones."]], "source": "Guangzhou Education Bureau admissions guide (Chinese)", "compare": "Same city, two gates", "academic": "Entered an academic high school", "university": "Reached a selective university place", "poor": "Talented · poorer family (lowest 10% by wealth)", "midRich": "Middling ability · richest 10% by wealth", "highRich": "Talented · richest 10% by wealth", "cohortNote": "One example group of imaginary pupils. Getting into high school and getting into a selective university are different gates. Everyone shown here passes the first. Far fewer pass the second."},
    beat2CompareOptions: [{"id": "rich10_p60", "label": "Richer pupil, middling ability"}, {"id": "rich10_top10", "label": "Richer pupil, equally talented"}],
    mapTitle: 'How do two assumptions change the result?',
    mapIntro: 'The main charts change one saved case at a time. Here you can compare two assumptions across the 342 fitted settings. Each square averages the saved outcomes in that pair of ranges.',
    mapRows: 'Rows',
    mapColumns: 'Columns',
    mapOutcome: 'Outcome',
    mapLimit: 'The four bands divide each input’s sampled range into equal widths. Other assumptions vary within each square, so the colors show patterns across saved runs. An empty square had no sampled settings.',
    statPoor: "of talented pupils from poorer families reach a selective university place",
    statRich: "of equally talented pupils from richer families do",
    ratioLabel: "Richer pupils’ chance ÷ poorer pupils’ chance (1.00 = equal):",
    ratioScore: "at the same entrance score: 0.96 if early advantages fade fast, 1.10 if they fade slowly",
    ratioJoint: "at the same score and the same talent: about a third higher, either way",
    ratioMeaning: "A ratio of 1.00 would mean equal chances. 1.36 means richer pupils are about 36% more likely to win a place, not 36 percentage points more.",
    statNote: "Talented means starting in the top tenth for ability. Poorer and richer mean the lowest and highest 40% of local families by wealth. A selective university place is the model’s top 10% of the cohort, used as a stand-in for selective universities. Figures are middle values across the 342 versions of the simulated city. Across versions, the poorer rate runs from about 44 to 69 in 100 and the richer rate from about 74 to 90.",
    tabFindings: 'Explore results',
    tabAssumptions: 'Assumptions & tinker',
    tabSources: 'Sources, DOI & provenance',
    lblTopic: 'Research question',
    lblCase: 'Saved parameter setting',
    btnReset: 'Reset to baseline',
    btnCopyLink: 'Copy link',
    btnCopied: 'Link copied',
    guardrail: 'Controls step strictly through discrete saved runs from completed experiments. No live simulation is executed in the browser.',
    sweepHeading: 'Saved sweep overview',
    sweepSub: (n) => `${n} saved ${n === 1 ? 'case' : 'cases'} · click any row to jump`,
    casePos: (i, n) => `Case ${i} of ${n}`,
    deltaTitle: (label) => `Difference vs. baseline (${label}):`,
    assumpTitle: 'Assumptions, and what happens if you change them',
    assumpLead: 'See the starting value, the range we tested and the evidence for all 119 documented assumptions in the final model. Rows marked “Try it” have a small slider over saved runs, so you can see how changing that assumption shifts the outcome. You can also suggest a change to any row. “SD” means standard deviation: a typical spread between pupils. Researchers can open “For researchers: code name” on any row to find the matching name in the code.',
    lblSearch: 'Search assumptions',
    phSearch: 'Try boarding, decay, income, hukou, or gain',
    lblGroup: 'Category',
    optAllGroups: 'All categories',
    lblModel: 'Model',
    optAllModels: 'Both models',
    lblTinkerableOnly: 'Show only parameters with saved interactive comparisons',
    assumpCount: (shown, total) => `Showing ${shown} of ${total} documented assumptions`,
    pillTinker: 'Try it',
    metaModelCat: 'Model & category',
    metaDefault: 'Default value',
    metaRange: 'Saved range / uncertainty',
    basisPrefix: 'Evidence basis: ',
    inlineTinkerTitle: (label) => `In-page tinker · ${label}`,
    inlineSavedSetting: 'Saved setting:',
    vsBaseline: 'vs baseline',
    baselineTag: 'baseline',
    btnOpenChart: 'Show selected case in chart',
    btnChallenge: 'Challenge / suggest adjustment',
    challengeTitle: (name) => `Suggest a change to: ${name}`,
    phSuggested: (val) => `Suggested value or range (current: ${val})`,
    phNote: 'Empirical source, Guangzhou context, or rationale for adjustment...',
    btnCopyNote: 'Copy structured note for Dr. Trey Menefee',
    noteCopied: 'Copied structured note to clipboard.',
    permalink: 'Permalink',
    srcTitle: 'Sources, citation & data provenance',
    srcLead: 'The final model was run on 20,480 parameter settings with 40,000 synthetic pupils each (819.2M student-runs). The 342 settings that match four survey-based targets and a local-demand screen are kept, and every chart is rerun on those 342 at their saved seeds. Files and code: research/guangzhou-explorer-342.',
    citeHeading: 'Cite this working paper & collection',
    citeDoiLabel: 'Collection DOI:',
    btnCopyApa: 'Copy APA citation',
    btnCopyBib: 'Copy BibTeX',
    apaCopied: 'APA citation copied.',
    bibCopied: 'BibTeX copied.',
    dlHeading: 'Download verified data snapshots',
    dlData: 'All 15 topics & saved cases',
    dlAssump: 'Full 119-parameter register',
    dlStory: 'Real saved example-cohort results (story_paths.json)',
    dlProv: 'Experiment scope & SHA-256 hashes',
    dlGithub: 'GitHub repository (full Python simulation code)',
    dlZenodo: 'Zenodo Atlas of Education collection',
    anchorsHeading: 'Empirical & institutional anchors',
    provHeading: 'Cryptographic provenance (SHA-256)',
    provLead: 'Loaded live from provenance.json so every displayed chart and storyboard chart traces directly back to its saved output file.',
    provColLayer: 'Layer',
    provColFile: 'File',
    provColHash: 'SHA-256',
    layerServed: 'Served snapshot',
    layerSource: 'Saved model output',
    footerLeft: 'Guangzhou Education Explorer · Revision 1.4 baseline · James W. Menefee III',
    footerRepo: 'Explorer source on GitHub',
    loadError: 'The saved results could not be loaded. Refresh the page to try again.',
    topicGroups: {
      all: 'All questions (15)',
      core: 'Access & Equity',
      mech: 'Mechanisms & Restrictions',
      choice: 'Tutoring & Timescapes',
      sens: 'Institutional & Skill Sensitivity'
    },
    models: {},
    groups: {},
    topics: {}
  },

  zh: {
    htmlLang: 'zh-Hans',
    pageTitle: '广州教育机会交互浏览器 · James W. Menefee III · Atlas of Education',
    brandTitle: '教育图谱 · Atlas of Education',
    githubRepo: '在 GitHub 查看探索器源码',
    modeStory: "故事导览（16个简短步骤）",
    modeExplorer: '完整数据浏览器与119项假设',
    skipToExplorer: '跳过导览 → 完整浏览器',
    backToStory: "← 返回故事导览",
    kicker: "关于招生公平的模拟研究 · 最终模型，2026 年 12 月 8 日",
    heroTitle: "广州的教育体系，对家庭较贫困的优秀孩子公平吗？",
    heroLead: "我在广州一所公办高中任教。我的学生住校，一整天都在学校。我问起周末补习，他们说没有。于是我想问一个更大的问题：这套体系能不能发现有天赋的孩子，不论家庭出身，并把他们托举到应有的位置？包括我自己的学生在内，每个孩子都得到公平的机会了吗？",
    researchersSummary: "研究者专区：工作论文、代码与数据",
    storyHint: "初次来访？下面的导览共 16 个简短步骤，每一步先把一个概念讲清楚，再给出数字。想试试自己的想法？导览之后就是“自己动手调旋钮”。",
    heroMethod: "我们无法追踪真实学生从中考一路走到高考，因为这类衔接起来的记录并不向研究者开放。所以我们造了一座假想的城市：4 万名虚拟学生，按广州 2026 年的招生规则走一遍。我们尝试了 20,480 组不同的合理假设，只保留与调查观察相符的 342 组，再看哪些结论在所有这些版本里都成立。",
    bylineAuthor: 'James W. Menefee III',
    bylineMeta: '修订版 2.4 基线（保留 342 组设定）· 浏览器更新于 2026年12月8日',
    badgePrecomputed: '展示已保存的模拟结果',
    methodsLink: '研究方法',
    mathLink: '数学公式与代码',
    heroAnswer: "我们的发现：这套体系能发现人才，但在能力之外，家庭优势仍然起作用。在起点能力很高的学生中，家庭较贫困的每 100 人约有 57 人获得重点大学名额，家庭较富裕的约有 83 人。分数相同时富裕学生是否领先，取决于一件我们目前还无法测量的事：早期的领先优势消退得有多快。如果消退得快，分数相同的贫困学生和富裕学生机会大致相当；如果消退得慢，富裕学生就会领先。而在分数和起始能力都相同的情况下，无论哪种情形，富裕学生都领先。",
    heroEvidence: "这是模型，不是实测。它是帮助我们思考、并判断该去收集哪些数据的工具，不是对任何真实学生或学校的预测。起始能力是模型里的构造，我们无法直接观察。",
    downloadPaper: '阅读工作论文（2026年12月8日，英文）',
    paper15: '修订版 1.5 草稿（PDF）',
    reassignmentPackage: '修订版独立开关重新分班分析代码包',
    originalPackage: '修订版 1.4 基线代码与结果子集',
    choicePackage: '独立的家庭补习选择扩展代码包',
    packageScope: '修订版分析代码包包含重新分班独立开关修正分析。下方带日期的代码包分别保留修订版 1.4 基线和独立的家庭补习选择扩展实验。',
    originalPackageSource: '修订版 1.4 基线代码与结果子集（2026年11月28日）',
    choicePackageSource: '独立的家庭补习选择扩展代码及结果（2026年11月28日）',
    reassignmentPackageSource: '重新分班独立开关修正分析代码及结果（修订版 1.5）',
    homeInputSource: '修订版 1.6 家庭投入与住校模拟：代码及结果（GitHub）',
    packageScopeSource: '前两个代码包保留原有基线，单独使用无法复现修订版 1.5 草稿中重新分班修正结果。',
    storyPrev: '← 上一步',
    storyNext: '下一步 →',
    storyStepOf: (i, n) => `${i} / ${n}`,
    btnReplay: '重播结果',
    btnPause: '暂停',
    btnResume: '继续',
    storyBeats: [
      {
        "kind": "mc",
        "tag": "第 1 步 · 问题",
        "title": "一位老师的问题",
        "lead": "广州一个有天赋的贫困家庭孩子，和一个有天赋的富裕家庭孩子，进入顶尖大学的机会是否一样？我在广州一所公办高中任教，这个问题一直萦绕在我心头。",
        "paras": [
          "两场大考决定了答案。中考是高中阶段学校招生考试，大约在 15 岁参加；高考是全国大学入学考试，大约在 18 岁参加。两者都承诺：决定谁能往上走的是才能，而不是家庭。本研究要问的是，这个承诺兑现得有多好。",
          "我的学生看上去并不富裕。他们住校，一整天都在学校。我问起周末补习，他们说没有。",
          "后来我读到研究者 Mark Bray 所说的补习“时间景观”：补习并没有消失，只是转移到了假期。",
          "更深一层，是家长最关心的问题：这套体系按它自己的标准公平吗？它能不能发现有天赋的孩子，不论家庭出身，并把他们托举到应有的位置？包括我自己的学生在内，每个孩子都得到公平的机会了吗？"
        ],
        "subNote": "蓝点是一名虚拟学生：能力出众，家庭财富在最低的十分之一。较淡的轨迹是和她相似的其他学生。她最终能留在靠前的位置吗？点“重播结果”看看。"
      },
      {
        "kind": "gates",
        "tag": "第 2 步 · 从初中到大学的这条路",
        "title": "从初中到大学的这条路",
        "lead": "七个环节决定谁最终进入重点大学。下面按学生遇到的先后顺序，用大白话讲清楚。下面的图展示两名虚拟学生在两道主要关口的结果。",
        "subNote": "学生会在中考入学时被分流一次，进入学校后再分一次，到高考时又分一次。某一个环节机会均等，并不代表其他环节也均等。"
      },
      {
        "kind": "text",
        "tag": "第 3 步 · 为什么用模拟",
        "title": "没有任何数据能跟踪同一批学生走完全程",
        "lead": "要认真回答这个问题，需要连续多年跟踪同一批孩子。中国没有任何公开数据集做到这一点。",
        "callout": "一句话：当真正的实验无法进行、真实的数据又不存在时，一个经过仔细检验的模型，是想清楚问题、决定下一步该测什么的办法。",
        "paras": [
          "你需要知道每名学生的起始能力和家庭财富，然后是初中师资、补习、是否住校，以及中考和高考的成绩。这类关联记录在政府内部存在，但研究者拿不到。",
          "研究者手里的是单个环节的研究：一项估计补习的效果，一项估计不同社区师资质量的差距，另一项估计寄宿的影响。很容易把这些数字直接相乘，但这会漏掉考试制度的三个特点。第一，名额固定，一个人得到就意味着另一个人失去。第二，早期优势可能消退，也可能不断累积，没有人知道是哪一种。第三，名额分配、寄宿周和重新分班等规则，会改变家庭资源转化为结果的方式。",
          "标准的做法是微观模拟：为整个体系建立一个计算机模型，然后运行它。当决策不能等数据完备、也无法做实验时，政府和研究者就用它。欧洲的税收与福利模型 EUROMOD 和美国的税收模型 TAXSIM 都是微观模拟；纽约市高中录取匹配机制的重新设计也是；美国把结直肠癌筛查起始年龄从 50 岁降到 45 岁，背后同样有模拟模型（论文第 4.1 节）。",
          "模拟不是测量。它不能告诉你广州的真实情况，但可以告诉你：如果假设成立，会得出什么；哪些假设最关键；以及什么数据能解决争论。"
        ],
        "links": [
          {
            "label": "阅读论文第 4.1 节",
            "href": "paper.html",
            "note": "为什么用模拟，它能做什么、不能做什么"
          }
        ]
      },
      {
        "kind": "choice",
        "tag": "第 4 步 · 最大的规则变化：“双减”",
        "title": "“双减”：补习转移了，没有消失",
        "lead": "2021 年 7 月，“双减”政策大幅限制面向义务教育阶段（1 至 9 年级）学生的营利性学科类校外培训。",
        "paras": [
          "我们先讲这项政策，因为它是模型必须还原的最近一次最大的规则变化，也是大多数人最先问到的。下图展示学校日历如何塑造模拟中的补习。",
          "高中阶段（10 至 12 年级）只是参照管理，执行也较宽松。",
          "补习并没有消失。它转到了假期、一对一辅导，以及更难被看见的形式。这就是 Mark Bray 所说的补习“时间景观”：补习发生在什么时候，与补不补同样重要（Liu 和 Bray，2025）。",
          "一项全国调查发现，政策出台后参加补习的学生约减少了一半，但花费的下降幅度小得多（Wei，2026）。"
        ],
        "subNote": "每个点表示每 100 名学生中的人数。在模拟中，住校生学期内补习的比走读生少得多，因为日程里空档很少；假期则不同。试试下面的按钮。",
        "controlLabel": "选择一个已保存的模拟情境：",
        "options": [
          {
            "label": "学期内：住校生与走读生",
            "topic": "calendar",
            "caseId": "main",
            "pill": "拟合设定",
            "caption": "学期内约 13% 的住校生补习，走读生晚上有空，约 28% 补习。约 23% 的住校生至少在一个假期购买补习。"
          },
          {
            "label": "学期内补习最多的一批设定",
            "topic": "calendar",
            "caseId": "term_high",
            "pill": "学期内补习最高的三分之一",
            "caption": "在学期内补习最多的三分之一设定中，约 18% 的住校生和 44% 的走读生在学期内补习，约 19% 的住校生在假期补习。"
          },
          {
            "label": "中考前后：拟合设定",
            "topic": "grade",
            "caseId": "main",
            "pill": "拟合设定",
            "caption": "中考前约 23% 的学生接受补习，中考后普通高中学术轨学生约 34%。"
          },
          {
            "label": "如果没有 2021 年的限制政策",
            "topic": "grade",
            "caseId": "no_restriction",
            "pill": "没有 2021 年限制",
            "caption": "没有 2021 年限制政策时，中考前约有 34% 的学生补习，而不是 23%。中考后没有变化：约 34%。"
          }
        ],
        "callout": "这些数字来自模型的 342 组拟合设定。它们说明校历如何影响模拟中的补习，而不是广州实际有多少人补习。",
        "source": {
          "label": "阅读 2021 年政策原文",
          "href": "https://www.mee.gov.cn/zcwj/zyygwj/202107/t20210724_849863.shtml"
        }
      },
      {
        "tag": "第 5 步 · 虚拟城市如何运转",
        "title": "4 万名虚拟学生，真实的 2025–2026 年规则",
        "lead": "模型是一座有 4 万名虚拟学生的城市。我们让他们走过广州的招生规则，看他们最终去向何处。",
        "subNote": "“假设”标签页列出全部 119 项假设，以及测试的范围和各自的证据。“数学”和“方法”页面给出完整的规则。",
        "paras": [
          "每名学生被赋予起始能力、一个家庭（较富裕或较贫困）、一个社区和一所初中。然后一年一年的故事开始：有的家庭购买补习，有的学生住校，有的社区师资更好。大约 15 岁时每名学生参加中考，模型按真实的 2025–2026 年规则处理指标到校名额、本地户籍（户口）和学位。进入普通高中的学生在校内再次分流，大约 18 岁参加高考。同龄人中排名前 10% 的视为获得重点大学名额。",
          "许多事实并不确定。补习到底有多大帮助？早期优势消退得有多快？我们不为每一项挑一个猜测，而是尝试很多个。“蒙特卡洛”就是用随机抽取的方式把同一个实验重复很多次。这里每一次运行都是这座城市一个不同的、合理的版本。于是问题变成：在所有版本、或大多数版本里，什么始终成立？",
          "模型背后有七项主要假设。下面逐项说明，以及各自的来源。"
        ],
        "items": [
          [
            "招生规则",
            "广州 2026 年官方招生规则：指标到校、户口、学位数量和考试环节。"
          ],
          [
            "家庭背景对成绩有多大影响",
            "PISA 2018 北京、上海、江苏、浙江数据：家庭背景解释了 15 岁学生成绩差异的 12.6%。我们只保留在 8% 至 17% 之间的版本。"
          ],
          [
            "多少学生参加补习",
            "广州调查（Liu 等，2024）和全国调查（Wei，2026）。我们保留的版本是：进入高中前 15% 至 30% 的学生补习，入学后学术方向学生中 20% 至 40% 补习；入学前最富裕四分之一家庭的补习比例是最贫困四分之一的 2.5 至 6 倍；并排除本地学位需求看起来过高的版本（设定的上限为 0.90）。"
          ],
          [
            "补习能提多少分",
            "中国的研究多数发现效果很小或没有效果；韩国的研究发现效果更大。我们测试整个范围，并把韩国的结果当作强效果情形。"
          ],
          [
            "学校带来的进步消退得有多快",
            "Jacob、Lefgren 和 Sims（2010）发现，一学年好教学带来的进步消退得很快。家庭优势消退得多快，目前并不清楚，所以我们让它按自己较慢的速度消退，并对此进行检验。"
          ],
          [
            "早期技能是否会累积",
            "其他国家的研究认为，早期技能可以在后来的学习中继续累积，但对于从中考到高考的学生，我们没有找到任何估计值。所以我们设了一个旋钮：从“领先优势只会消退”一直调到“领先优势不断累积”，并展示各自的结果。"
          ],
          [
            "多少学生住校",
            "来自 2026 年学校名单的床位数。床位不等于住校生：空床或共用的床也计入，所以真实比例可能更高，也可能更低。"
          ]
        ],
        "ctas": [
          {
            "label": "查看全部假设",
            "action": "assumptions"
          },
          {
            "label": "我们如何开展研究",
            "action": "methods"
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 6 步 · 如何与现实数据对照",
        "title": "20,480 个版本的城市，保留 342 个",
        "lead": "一个可以任意取值的模型什么也证明不了。所以我们把每个版本的城市与真实调查数据对照，只保留吻合的版本。",
        "paras": [
          "模型有 42 个不确定的输入，例如家庭环境对 15 岁时能力有多大影响、补习有多有效、早期优势消退得有多快。我们在各自合理的范围内抽取了 20,480 种组合，每种组合模拟 4 万名学生。",
          "然后只保留同时重现四项真实基准、并通过另一项筛选的组合。这叫校准。20,480 种组合中只有 342 种（1.67%）通过全部检验。",
          "每个输入还按证据强弱分级，共五级：（1）广州直接测量；（2）中国其他地区的测量；（3）国际证据，例如 Behaghel 等人（2017）研究的法国寄宿学校抽签；（4）来自理论或教师观察的有根据的假设；（5）无人测量过、因此在很宽范围内变动的关系。",
          "需要说清楚这种校准做到了什么、没做到什么。它大幅收窄了补习的输入，但几乎没有收窄高中阶段早期优势消退的速度，以及较富社区师资更好的程度。这正是论文研究议程所围绕的未解问题。"
        ],
        "items": [
          [
            "1 · 家庭财富与中考",
            "家庭财富应能解释中考分数差异的 8% 到 17%。依据是 2018 年 PISA 北京、上海、江苏、浙江样本：家庭背景解释 15 岁学生分数差异的 12.6%。"
          ],
          [
            "2 · 中考前的补习",
            "2021 年新规之后，中考前有 15% 到 30% 的学生参加补习。依据是全国家庭调查（Wei 2026，中国教育财政家庭调查）。"
          ],
          [
            "3 · 富与穷的补习差距",
            "中考前，最富裕四分之一家庭的学生补习的频率应是最贫困四分之一家庭学生的 2.5 到 6.0 倍。数据来源同上。"
          ],
          [
            "4 · 高中阶段的补习",
            "普通高中学生中应有 20% 到 40% 参加补习。"
          ],
          [
            "再加一项本地需求筛选",
            "我们排除了本地公办学位需求看起来过高的版本（设定上限为 0.90）。"
          ]
        ],
        "bars": {
          "title": "现实检验把每个输入收窄了多少？（校准后的离散程度 ÷ 校准前）",
          "max": 1.0,
          "markLabel": "接近 0 表示数据把这个输入基本钉住了；1.00 表示数据对它毫无约束。",
          "rows": [
            {
              "label": "高中阶段假期补习比例",
              "value": 0.37,
              "text": "0.37"
            },
            {
              "label": "中考前接受补习的比例",
              "value": 0.81,
              "text": "0.81"
            },
            {
              "label": "补习随财富上升的陡峭程度",
              "value": 0.83,
              "text": "0.83"
            },
            {
              "label": "15 岁前的家庭优势",
              "value": 0.93,
              "text": "0.93"
            },
            {
              "label": "高中阶段早期优势消退的速度",
              "value": 1.0,
              "text": "1.00"
            },
            {
              "label": "较富社区的师资更好",
              "value": 1.0,
              "text": "1.00"
            }
          ],
          "note": "附录 D，表 D1：保留的 342 个版本中每个输入的标准差，除以全部 20,480 个版本中的标准差。"
        },
        "links": [
          {
            "label": "论文附录 D：校准、筛选及其约束了什么",
            "href": "paper.html",
            "note": "表 D1 至 D3"
          },
          {
            "label": "20,480 组设定扫描的代码和已保存结果（GitHub）",
            "href": "https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-revision-2.6",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 7 步 · 冻结的模型与两项稳健性检验",
        "title": "用全国数据检验，结论会改变吗？",
        "lead": "342 个版本的模型确定后，我们把它冻结。然后用另一套数据重新检验，原模型一字未动。",
        "callout": "这些检验说明的是：结论经受住了检验，并不取决于某一项校准选择。它们不说明的是：并不能证明模拟“正确”。CFPS 区间是描述性的，不是置信区间，而且覆盖全国而不是广州。匹配的一部分也是设计使然，因为筛选条件本身就落在 Yang 数字周围的区间内。",
        "paras": [
          "新的数据来源是 Yang（2026）。他利用长期开展的全国调查“中国家庭追踪调查”（CFPS），测算了全国 12 至 18 岁儿童在 2021 年新规前后的补习参与率，以及补习随家庭收入上升的程度。这些是全国数字，覆盖全国城乡家庭，不只是广州。",
          "我们把同样的 20,480 种组合重新跑了一遍，放宽了几项补习输入，并在 Yang 的数字周围加上正负 25% 的区间。检验 A 保留全部四项广州基准，再加三项 CFPS 区间，共 97 个版本通过。检验 B 去掉补习四分位比这一项基准，共 317 个版本通过。",
          "主要结果没有改变。等能力比值 T（同样起始能力下，富裕学生的机会除以贫困学生的机会）在原模型中是 1.72，检验 A 中是 1.68，检验 B 中是 1.70；同分比值 S 在三种情形下都是 1.05。构成差距的各种机制的排序也保持不变：家庭环境居首，其次是社区师资（附录 F5）。",
          "我们还在原模型中试了其他筛选方式：去掉 PISA 基准（保留 753 个版本），以及把补习比值换成绝对差距（保留 324 个版本）。结论相似（附录 D，表 D2 和 D3）。"
        ],
        "bars": {
          "title": "等能力比值 T：富裕学生的机会 ÷ 贫困学生的机会",
          "max": 2.0,
          "mark": 1,
          "markLabel": "深色竖线标出 1.00：机会相同。",
          "rows": [
            {
              "label": "原模型（342 个版本）",
              "value": 1.72,
              "text": "1.72"
            },
            {
              "label": "全国数据检验 A（97 个版本）",
              "value": 1.682,
              "text": "1.68"
            },
            {
              "label": "全国数据检验 B（317 个版本）",
              "value": 1.699,
              "text": "1.70"
            }
          ],
          "note": "附录 F5，表 F5。同分比值 S 分别为 1.048、1.050 和 1.052。"
        },
        "links": [
          {
            "label": "Yang（2026），Economies 14(9), 415：全国数据所依据的论文",
            "href": "https://doi.org/10.3390/economies14090415",
            "note": ""
          },
          {
            "label": "中国家庭追踪调查（CFPS），北京大学",
            "href": "https://www.isss.pku.edu.cn/cfps/en/",
            "note": ""
          },
          {
            "label": "两项稳健性检验的代码和结果（GitHub）",
            "href": "https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-cfps-recal",
            "note": ""
          },
          {
            "label": "论文附录 F5 和附录 D",
            "href": "paper.html",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 8 步 · 如何衡量公平",
        "title": "四种方式回答：公平吗？",
        "lead": "“公平”可以有不同含义。我们用四种衡量方式，以及三个叫 S、S* 和 T 的比值。每一种都先从一个日常的问题说起。",
        "items": [
          [
            "1 · 优秀学生的机会（比值 T）",
            "取起始能力排在前十分之一的学生。家庭较贫困的每 100 人中有多少人获得重点大学名额？家庭较富裕的又有多少？“较贫困”指本地家庭财富最低的 40%，“较富裕”指最高的 40%。在同样的起始能力下，用富裕学生的机会除以贫困学生的机会，就是我们所说的比值 T。在城市的中间版本中，T 是 1.72。"
          ],
          [
            "2 · 分数相同，机会相同吗？（比值 S）",
            "取两个中考分数相同的学生，一个较贫困，一个较富裕。他们获得重点大学名额的机会一样吗？这取决于早期的领先优势消退得有多快，而我们目前还无法判断。如果消退得快，富裕学生的机会除以贫困学生的机会约为 0.96，两者的结果大致相当；如果消退得慢，这个比值约为 1.10。（1.00 表示完全相同。）"
          ],
          [
            "3 · 分数和能力都相同，机会相同吗？（比值 S*）",
            "再取两个分数和起始能力都相同的学生。无论早期优势消退得快还是慢，富裕学生被录取的可能性都高约三分之一：比值为 1.36。为什么与上一个问题不同？因为分数相同时，贫困学生通常起点能力更高，而富裕学生的分数是靠家里和所在片区学校的助力抬上去的。一旦能力也相同，只要还有领先优势保留下来或不断累积，富裕学生就领先。"
          ],
          [
            "4 · 不平等指数",
            "它的原理和衡量收入不平等的基尼系数类似：重点大学名额在富裕家庭中有多集中。即使完全按能力分配名额，也会有一定程度的集中，因为在模型里能力和财富略有关联。超出的那一部分，就是我们所说的家庭优势。"
          ]
        ],
        "bars": {
          "title": "富裕学生的机会 ÷ 贫困学生的机会",
          "max": 1.5,
          "mark": 1,
          "markLabel": "深色竖线标出 1.00：机会相同。",
          "rows": [
            {
              "label": "中考分数相同：早期优势消退得快",
              "value": 0.96,
              "text": "0.96"
            },
            {
              "label": "中考分数相同：早期优势消退得慢",
              "value": 1.1,
              "text": "1.10"
            },
            {
              "label": "分数和能力都相同",
              "value": 1.36,
              "text": "1.36"
            }
          ],
          "note": "342 个版本的中间值。前两项分别取早期优势消退得快（消退速度 0.67 及以上，94 个版本）和消退得慢（低于 0.33，120 个版本）的版本。在不同版本之间，前两项分别在 0.80 至 1.21 和 0.94 至 1.27 之间，第三项在 1.15 至 1.69 之间。"
        }
      },
      {
        "kind": "choice",
        "tag": "第 9 步 · 我们的发现（共 3 部分之 1）：最穷十分之一对最富十分之一",
        "title": "在两端，差距几乎翻倍",
        "lead": "先看财富的两端。取能力出众的学生：起始能力排在前十分之一。来自最贫困十分之一家庭的学生中，约 44 人（每 100 人）获得重点大学名额；最富裕十分之一，则约有 90 人。",
        "subNote": "每个点是 342 个版本的中间结果，线条表示其中 90% 的版本所处的范围。",
        "controlLabel": "比较：",
        "options": [
          {
            "label": "最穷与最富十分之一",
            "topic": "extremes",
            "caseId": 0,
            "pill": "前十分之一能力 · 最贫困与最富裕十分之一家庭",
            "caption": "最贫困十分之一家庭的优秀学生中约有 44% 获得重点大学名额，最富裕十分之一家庭则约为 90%。"
          },
          {
            "label": "较穷与较富 40%",
            "topic": "access",
            "caseId": 2,
            "pill": "前十分之一能力 · 较贫困与较富裕 40% 家庭",
            "caption": "较贫困 40% 家庭的优秀学生中约有 57% 获得重点大学名额，较富裕 40% 则约为 83%。"
          },
          {
            "label": "前 5% 能力，两端十分之一",
            "topic": "access",
            "caseId": 1,
            "pill": "前 5% 能力 · 最贫困与最富裕十分之一家庭",
            "caption": "即使在能力最强的学生中，最贫困十分之一约有 69% 获得重点大学名额，最富裕十分之一约为 97%。"
          },
          {
            "label": "前 20% 能力，两端十分之一",
            "topic": "access",
            "caseId": 5,
            "pill": "前 20% 能力 · 最贫困与最富裕十分之一家庭",
            "caption": "在能力前五分之一的学生中，最贫困十分之一约有 22% 获得重点大学名额，最富裕十分之一约为 71%。"
          },
          {
            "label": "去掉家庭投入",
            "topic": "extremes",
            "caseId": 1,
            "pill": "去掉与财富相关的家庭投入",
            "caption": "去掉与财富相关的家庭投入后，最贫困十分之一升至约 62%，最富裕十分之一降至约 83%。最贫困十分之一的配对变化是 +17.8 个百分点。"
          },
          {
            "label": "去掉师资梯度",
            "topic": "extremes",
            "caseId": 2,
            "pill": "去掉社区师资梯度",
            "caption": "去掉社区之间初中师资的差异后，最贫困十分之一升至约 51%（+5.4 个百分点）。"
          },
          {
            "label": "去掉补习",
            "topic": "extremes",
            "caseId": 3,
            "pill": "去掉中考前补习",
            "caption": "去掉中考前补习后，最贫困十分之一从约 44% 变为约 45%（+0.6 个百分点）。"
          },
          {
            "label": "去掉全部三项早期输入",
            "topic": "extremes",
            "caseId": 5,
            "pill": "家庭投入、师资梯度和早期补习全部去掉",
            "caption": "去掉全部三项早期输入后，最贫困十分之一约为 69%，最富裕十分之一约为 80%。两端靠近了，但没有相遇。"
          }
        ],
        "paras": [
          "在 342 个版本的中间，能力相当的孩子之间相差 44.5 个百分点。较贫困 40% 对较富裕 40% 的家庭，数字是 56.7 对 82.8（相差 25.7 个百分点）。越靠近最贫困的家庭，差距越大。",
          "这可以有两种读法。从“底线”看，最贫困十分之一家庭中仍有很多有能力的学生获得名额；从“公平竞争”看，他们的机会只有最富裕十分之一同样有能力的学生的一半左右。两者同时成立。",
          "用按钮比较其他分数线，也可以在同样的队列上逐一关闭一项早期输入。关闭与财富相关的家庭投入后，最贫困十分之一从每百人 44.3 人升到 62.1 人，最富裕十分之一从 89.7 人降到 83.0 人。关闭中考前补习，对最贫困十分之一几乎没有影响（+0.6 个百分点）。",
          "在模型里，费用看起来不是障碍。一年受监管的学费加空调宿舍费（3,350 元）只占模拟中获得名额的最贫困十分之一的有能力学生家庭收入中位数（71,290 元）的约 4.7%（附录 F3）。"
        ],
        "links": [
          {
            "label": "论文附录 F3：极端十分位反事实与费用承受力",
            "href": "paper.html",
            "note": ""
          }
        ]
      },
      {
        "kind": "choice",
        "tag": "第 10 步 · 我们的发现（共 3 部分之 2）：同样的中考分数",
        "title": "体系能发现人才。同分时是否公平，取决于我们不知道的事。",
        "lead": "取能力出众的学生，也就是起始能力排在前十分之一的人。其中家庭较贫困的每 100 人约有 57 人获得重点大学名额，家庭较富裕的约有 83 人。",
        "paras": [
          "所以，体系确实能发现人才：各种家庭出身的许多优秀学生都能进入重点大学名额。但在此之上，家庭优势仍然渗入。名额向富裕家庭集中的程度，高于单凭能力会产生的程度：类似基尼系数的集中指数为 0.32，而如果名额完全按起始能力分配，则为 0.16。这一比较只是描述模型，并不把差距拆分为各个成因。",
          "分数相同时富裕学生是否领先，答案是有条件的：取决于早期的领先优势消退得有多快，而现有数据无法告诉我们究竟有多快。如果消退得快，分数相同时富裕学生与贫困学生的机会之比约为 0.96，贫困学生的结果同样好；如果消退得慢，约为 1.10，富裕学生领先约十分之一。而在分数和能力都相同时，无论哪种情形，富裕学生都领先。"
        ],
        "subNote": "每个点是各版本城市的中间结果，横线表示离散程度：100 个版本中有 90 个落在线内。",
        "controlLabel": "比较不同组别的版本：",
        "options": [
          {
            "label": "全部 342 个版本",
            "topic": "fitted",
            "caseId": 1,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "与调查相符的全部 342 个版本",
            "caption": "342 个版本的中间结果：较贫困学生每 100 人约 57 人、较富裕学生约 83 人获得重点大学名额。"
          },
          {
            "label": "早期优势消退得快",
            "topic": "fitted",
            "caseId": 2,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "94 个早期优势消退得快的版本",
            "caption": "早期的领先优势消退得快时，较贫困学生的结果更好：约 61%，较富裕学生约 83%。分数相同时两组结果大致相当（比值 0.96）。"
          },
          {
            "label": "早期优势消退得慢",
            "topic": "fitted",
            "caseId": 3,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "120 个早期优势消退得慢的版本",
            "caption": "早期的领先优势消退得慢时，较贫困学生落后更多：约 53%，较富裕学生约 83%。分数相同时富裕学生领先（比值 1.10）。"
          },
          {
            "label": "家庭优势消退较慢",
            "topic": "fitted",
            "caseId": 4,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "101 个家庭优势消退较慢的版本",
            "caption": "家庭优势消退较慢时，较贫困学生的结果略差：约 55%，较富裕学生约 83%。"
          },
          {
            "label": "补习对强者帮助大得多",
            "topic": "fitted",
            "caseId": 5,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "122 个补习对较强学生帮助大得多的版本",
            "caption": "即使补习对较强学生的帮助远大于其他人，结果也几乎不变：较贫困学生约 57%，较富裕学生约 83%。"
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 11 步 · 我们的发现（共 3 部分之 3）：差距从哪里开始",
        "title": "差距在 15 岁之前就已出现",
        "lead": "差距大多形成于高中入学之前和入学阶段，经由家庭和社区学校造成。补习只占很小一部分。",
        "paras": [
          "我们把每个版本的城市重新运行一遍，每次关掉一个因素。切断家庭财富与家庭助力之间的联系，差距缩小约一半：26 个百分点中的 14 个。去掉初中师资的片区差异，差距缩小约 4 个百分点。",
          "说明一个词。“Shapley（沙普利）”是在几件事共同起作用、彼此重叠时，公平分摊功劳的方法，来自博弈论：设想每种机制以各种可能的顺序加入，取它的平均贡献。用它可以让各份额加起来正好等于整个差距，而一次只关闭一项做不到这一点。",
          "单独关掉补习，差距缩小约 2 个百分点（1.6）。把各因素之间的重叠公平分摊（沙普利分解，共 23.7 个百分点），中考前的家庭环境约占差距的 61%，片区初中师资约 20%，其他录取途径约 10%，全部补习约 9%（约 2 个百分点），优质幼儿园约 3%，而住校使差距缩小 3%。住校限制了家庭财力在之后还能增加多少：如果所有学生都走读，差距会再大约 1 个百分点。",
          "还有一点。在模型里，家庭是在看到孩子的表现之后才去买补习。这样一来，把补习和没补习的学生简单一比，可能看不出任何好处，甚至显示为有害，尽管在每一个版本中补习实际上都能提高成绩（中间版本约提高 0.07 个标准差）。在 53% 的版本中，把高中考试成绩对补习做回归并控制早先成绩，得到的是零或负效应。这就是为什么即使补习有帮助，研究也可能得出无效或负面的结果。",
          "那么“双减”呢？就本研究提出的问题，即优秀的贫困学生是否被挤出重点大学名额而言，限制中考前补习没有可检测到的影响：在以九个队列检查的 64 个版本中，全部 64 个版本其估计效应的正负号在不同队列之间发生了变化，因此无法与随机波动区分开。在全部 342 个版本中，它对差距的中间影响约为零（+0.001 个百分点）。“双减”的其他目标，例如减轻学生负担，不在这个问题的范围之内。"
        ],
        "bars": {
          "title": "这 26 个百分点的差距，每个因素各占多少？",
          "max": 26,
          "rows": [
            {
              "label": "家庭财富塑造的家庭助力",
              "value": 13.6,
              "text": "13.6"
            },
            {
              "label": "初中师资的片区差异",
              "value": 4.2,
              "text": "4.2"
            },
            {
              "label": "补习带来的学习效果",
              "value": 1.6,
              "text": "1.6"
            }
          ],
          "note": "中间差距为 25.7 个百分点（所示两个中间比例 82.8 与 56.7 相差 26.1，因为差值的中位数不等于中位数之差）。每个因素都是单独关掉的，彼此有重叠，所以相加不等于总差距。"
        }
      },
      {
        "kind": "slider",
        "tag": "第 12 步 · 我们不知道什么",
        "title": "我们不知道什么，以及能解决问题的数据",
        "lead": "模型只能和它的假设一样好。有些假设我们还无法钉住，现实检验也几乎没有收窄它们。最关键的有两个：早期优势消退得有多快，以及早期能力是否会累积。",
        "subNote": "拖动比较。在 342 组拟合设定中，早期优势消退很少时，能力出众的贫困学生每 100 人约有 51 人获得重点大学名额；消退大半时，约有 61 人。",
        "controlLabel": "早期优势消退的比例：",
        "topic": "fade",
        "startIdx": 3,
        "metric": "进入重点大学名额的学生比例（%）",
        "interval": "圆点：中间结果。横线：该组 100 次模拟中 90 次所在的范围。",
        "labels": [
          "消退 0–15%",
          "消退 15–30%",
          "消退 30–45%",
          "消退 45–60%",
          "消退 60–75%",
          "消退 75–90%"
        ],
        "chartCaption": "每一组汇集了早期优势在高中阶段消退相应比例的模拟。较贫困指家庭财富最低的 40%，较富裕指最高的 40%。",
        "bulletsLead": "下面这些数据，能帮我们确定目前还无法确定的东西：",
        "bullets": [
          "跟踪同一批学生从中考到高考、并带有家庭背景的记录。",
          "对同一批青少年多年重复测量的考试成绩，用来判断早期技能是否会自我累积。",
          "住校生与家人之间到底有多少联系。",
          "补习在中国到底能把成绩提高多少。",
          "补习花费最高的那批家庭到底花了多少。",
          "各所学校真实的住校比例。"
        ],
        "callout": "论文把这些未知变成了 16 个可测量的问题（第 7 节，表 6）。其中几个可以在广州的一所学校内开始：把入学分数、一份简短的家庭调查、寄宿记录和最终考试成绩联系起来。"
      },
      {
        "kind": "text",
        "tag": "第 13 步 · 对社会科学研究者有什么用",
        "title": "一个可以检查、修改和移植的工具",
        "lead": "发现本身重要，工具也重要。下面是研究者用它可以做、而一张回归系数表做不到的事。",
        "callout": "单个环节的研究各自回答谜题的一块。模拟把这些块放进同一个体系，让你看到它们如何相互作用，以及缺失的哪一块最关键。",
        "items": [
          [
            "说明回归为何会漏掉效果",
            "模型中高中补习的真实效果始终为正：中间版本为 +0.066 个标准差。但常见的、控制了此前考试成绩的回归，中位估计是 −0.004，并且在 53% 的版本中效果为零或为负。家庭是根据孩子的表现来选择补习的，这种选择可能掩盖真实的收益。这也是关于补习的研究结论不一的原因之一。"
          ],
          [
            "每个假设都公开并在范围内变化",
            "你可以看到哪些结论在全部假设范围内都成立，哪些取决于没人测量过的东西。“假设”标签页列出全部 119 项，以及测试的范围和各自的证据。"
          ],
          [
            "规则与参数分开",
            "招生规则在代码的一部分，不确定的数字在另一部分。换成另一座城市的规则，按该城市的基准重新校准，同一个工具就可以研究北京、上海或首尔。目前的版本只描述广州。"
          ],
          [
            "产生一份研究议程",
            "论文列出 16 个可测量的问题。例如：15 岁之前获得的优势在高中阶段消退得有多快？15 岁时能力更高，是否会加快之后的学习？两场考试有多可靠？其中几个可以用一所学校的数据开始。"
          ]
        ],
        "links": [
          {
            "label": "论文第 7 节与表 6：16 个问题",
            "href": "paper.html",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 14 步 · 局限，直说",
        "title": "这项研究不能告诉你什么",
        "lead": "如果隐藏局限，模拟就可能误导人。局限如下。",
        "callout": "如果你有数据可以收紧某一项基准，或者你认为我们某个假设有误，请与我们联系或参与贡献。",
        "items": [
          [
            "它是模型，不是测量",
            "结果描述的是在明确假设下的虚拟学生。它不是对广州真实录取差距的估计，也不是对任何一个真实孩子或学校的预测。"
          ],
          [
            "起始能力是一个构造",
            "我们无法直接观察它。它是模型中的一个量，不是能为某个真实学生查到的东西。"
          ],
          [
            "校准留下了关键问题",
            "现实检验几乎没有收窄早期优势消退的速度、早期能力是否累积、以及较富社区师资更好的程度。不同的答案会导致同分时不同的结果（第 10 步和第 12 步）。"
          ],
          [
            "基准并不完美",
            "有些来自全国或混合学段的调查，或来自只覆盖四个省市的 PISA 样本。CFPS 区间是描述性的，不是置信区间。342、97 和 317 个版本的集合相互重叠，所以它们不是独立的验证。"
          ],
          [
            "“重点大学”只是替代指标",
            "模型把同龄人中排名前 10% 视为获得名额。这不是真实大学的名单，换一个分数线，差距的大小也会改变。"
          ],
          [
            "只有一座城市",
            "模型是为广州建立的。它的设计让其他城市可以用同样方式建模，但目前还不描述任何其他城市。"
          ],
          [
            "政策的许多目标不在范围之内",
            "例如“双减”还有减轻学生负担的目标。我们只问：有天赋的贫困学生是否被挤出了重点大学名额。"
          ]
        ],
        "ctas": [
          {
            "label": "自己动手调旋钮",
            "action": "dials"
          },
          {
            "label": "联系我们或参与贡献",
            "action": "github"
          },
          {
            "label": "查看全部 119 项假设",
            "action": "assumptions"
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 15 步 · 获取代码",
        "title": "下载、运行，或让你的 AI 来读",
        "lead": "所有代码、参数来源和已保存的结果都是公开的。你不必相信我们说的任何一个数字。",
        "items": [
          [
            "让你的 AI 助手去读",
            "把本页地址 https://treymodels.github.io/atlas-of-education/guangzhou-explorer/ 或 GitHub 仓库 https://github.com/TreyModels/atlas-of-education 交给你的 AI 助手，请它解释模型、核对某个数字，或重新运行。论文中的每个数字都来自仓库里一个已保存的文件。"
          ],
          [
            "下载并运行",
            "如果你会 Python（3.10 或更高版本，需要 numpy），下载模型压缩包（链接见下）。然后在 research/guangzhou-final 文件夹中运行：python3 final_arms.py 8。它会先检查能否精确重现已保存的结果。接着 python3 final_shapley.py 8 给出六种机制的分解，python3 final_summary.py 写出 final_numbers.json。完整的 20,480 组设定扫描需要几个 CPU 小时。"
          ],
          [
            "阅读",
            "完整的工作论文提供在线版和 PDF。本探索器中的“数学”和“方法”页面用公式和白话步骤介绍模型。"
          ]
        ],
        "links": [
          {
            "label": "模型压缩包（zip）：代码、已保存输出和 README",
            "href": "../research/guangzhou/model.zip",
            "note": ""
          },
          {
            "label": "在线工作论文",
            "href": "paper.html",
            "note": ""
          },
          {
            "label": "工作论文（PDF）",
            "href": "../research/guangzhou/paper.pdf",
            "note": ""
          },
          {
            "label": "GitHub 上的最终模型代码",
            "href": "https://github.com/TreyModels/atlas-of-education/tree/main/research/guangzhou-final",
            "note": ""
          },
          {
            "label": "GitHub 仓库首页",
            "href": "https://github.com/TreyModels/atlas-of-education",
            "note": ""
          },
          {
            "label": "本探索器",
            "href": "https://treymodels.github.io/atlas-of-education/guangzhou-explorer/",
            "note": ""
          }
        ]
      },
      {
        "kind": "text",
        "tag": "资料来源与相关论文",
        "title": "模型依据的研究",
        "lead": "以下是与你刚刚读到的内容关系最密切的数据来源和论文。完整的参考文献见论文。",
        "linkGroups": [
          {
            "title": "稳健性检验所用的数据",
            "links": [
              {
                "label": "China Family Panel Studies (CFPS), Institute of Social Science Survey, Peking University",
                "href": "https://www.isss.pku.edu.cn/cfps/en/",
                "note": ""
              },
              {
                "label": "Yang, Z. (2026). Regulating private tutoring: Human capital formation, inequality, and intergenerational mobility. Economies, 14(9), 415",
                "href": "https://doi.org/10.3390/economies14090415",
                "note": ""
              }
            ]
          },
          {
            "title": "补习、家庭背景与“双减”",
            "links": [
              {
                "label": "Zhang, W., & Bray, M. (2018). Equalising schooling, unequalising private supplementary tutoring. Oxford Review of Education, 44(2), 221–238",
                "href": "https://doi.org/10.1080/03054985.2017.1389710",
                "note": ""
              },
              {
                "label": "Zhang, Y., & Xie, Y. (2016). Family background, private tutoring, and children’s educational performance in contemporary China. Chinese Sociological Review, 48(1), 64–82",
                "href": "https://doi.org/10.1080/21620555.2015.1096193",
                "note": ""
              },
              {
                "label": "Bray, M. (2024). Timescapes of shadow education. Globalisation, Societies and Education, 22(5), 890–903",
                "href": "https://doi.org/10.1080/14767724.2022.2143330",
                "note": ""
              },
              {
                "label": "Liu, J., & Bray, M. (2025). Parental heuristics and demand for private tutoring after Double Reduction. International Journal of Educational Development, 119, 103451",
                "href": "https://doi.org/10.1016/j.ijedudev.2025.103451",
                "note": ""
              },
              {
                "label": "Liu, D., Morgan, W. J., Zhang, X., & Wu, W. (2024). Private tutoring before and after the “double-reduction” policy in China. SAGE Open, 14(2)",
                "href": "https://doi.org/10.1177/21582440241255864",
                "note": ""
              },
              {
                "label": "Wei, Y. (2024). Household expenditure on education in China: Key findings from the CIEFR-Household Surveys. ECNU Review of Education, 7(3), 738–761",
                "href": "https://doi.org/10.1177/20965311241243389",
                "note": ""
              },
              {
                "label": "Wei, Y. (2026). Off-campus tutoring participation, household investment, and structural change, 2017–2025. Research Brief 2026 No. 16, China Institute for Educational Finance Research, Peking University （无网页链接；论文中引用）",
                "href": null,
                "note": ""
              },
              {
                "label": "Nickow, A., Oreopoulos, P., & Quan, V. (2024). The promise of tutoring for PreK–12 learning. American Educational Research Journal, 61(1), 74–107",
                "href": "https://doi.org/10.3102/00028312231208687",
                "note": ""
              }
            ]
          },
          {
            "title": "学校、寄宿、能力与消退",
            "links": [
              {
                "label": "OECD (2019). PISA 2018 results (Volume II): Where all students can succeed",
                "href": "https://doi.org/10.1787/b5fd1b8f-en",
                "note": ""
              },
              {
                "label": "Behaghel, L., de Chaisemartin, C., & Gurgand, M. (2017). Ready for boarding? American Economic Journal: Applied Economics, 9(1), 140–164",
                "href": "https://doi.org/10.1257/app.20150090",
                "note": ""
              },
              {
                "label": "Jacob, B. A., Lefgren, L., & Sims, D. P. (2010). The persistence of teacher-induced learning. Journal of Human Resources, 45(4), 915–943",
                "href": "https://doi.org/10.3368/jhr.45.4.915",
                "note": ""
              },
              {
                "label": "Cunha, F., & Heckman, J. J. (2007). The technology of skill formation. American Economic Review, 97(2), 31–47",
                "href": "https://doi.org/10.1257/aer.97.2.31",
                "note": ""
              },
              {
                "label": "Wu, J., Wei, X., Zhang, H., & Zhou, X. (2019). Elite schools, magnet classes, and academic performances. China Economic Review, 55, 143–167",
                "href": "https://doi.org/10.1016/j.chieco.2019.03.004",
                "note": ""
              }
            ]
          },
          {
            "title": "作为一种方法的微观模拟",
            "links": [
              {
                "label": "Sutherland, H., & Figari, F. (2013). EUROMOD: The European Union tax-benefit microsimulation model. International Journal of Microsimulation, 6(1), 4–26",
                "href": "https://microsimulation.pub/articles/00075/",
                "note": ""
              },
              {
                "label": "Feenberg, D., & Coutts, E. (1993). An introduction to the TAXSIM model. Journal of Policy Analysis and Management, 12(1), 189–194",
                "href": "https://doi.org/10.2307/3325474",
                "note": ""
              },
              {
                "label": "Knudsen, A. B., et al. (2021). Colorectal cancer screening: An updated modeling study for the US Preventive Services Task Force. JAMA, 325(19), 1998–2011",
                "href": "https://doi.org/10.1001/jama.2021.5746",
                "note": ""
              },
              {
                "label": "Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2009). Strategy-proofness versus efficiency in matching with indifferences: Redesigning the NYC high school match. American Economic Review, 99(5), 1954–1978 （无链接；论文中引用）",
                "href": null,
                "note": ""
              }
            ]
          },
          {
            "title": "本研究",
            "links": [
              {
                "label": "工作论文，附完整参考文献",
                "href": "paper.html",
                "note": ""
              },
              {
                "label": "代码、数据和已保存的结果（GitHub）",
                "href": "https://github.com/TreyModels/atlas-of-education",
                "note": ""
              }
            ]
          }
        ]
      }
    ],
    opening: {"chart": "一名虚拟学生，和与她相似的同学", "axis": "从起始能力到最终排名", "cohort": "一组示例学生", "scrub": "拖动查看回放", "caption": "亮蓝色曲线连接这名虚拟学生在能力上的起始排名（第 92 百分位）和她在模拟中的最终排名（第 86 百分位）。浅蓝色是同一示例组中，其他家庭较贫困的优秀学生。曲线中间部分仅用于示意。"},
    gates: {"steps": [["中考 · 高中阶段学校招生考试", "15 岁左右，分数和学位数量决定谁进入普通高中、谁进入职业学校。"], ["指标到校 · 分配给每所初中的名额", "优质高中会给辖区内每所初中留出一部分名额。薄弱学校里的优秀学生，不必在全市范围内竞争，也有机会拿到这样的名额。"], ["户口 · 户籍规则", "本地户籍比非本地户籍有更多进入公办高中的途径。在模型里，本地和非本地学生适用不同的规则。"], ["重点高中", "少数顶尖学校录取分数最高的学生，它们的毕业生往往升入重点大学。"], ["分层班级与重新分班", "学校内部按水平把学生分到不同的班。成绩突出的学生之后可以升入更高层级的班。在全市前 20% 的学校，重新分班可以让学生进入实际上相当于前 10% 的班级。"], ["高考 · 大学入学考试", "学生再次竞争，这一次争的是大学名额。"], ["重点大学名额", "在模型里，同龄人最终排名前 10% 视为获得名额。这只是重点大学的替代指标，不是真实大学名单。"]], "source": "广州市教育局招生指南", "compare": "同一座城市，两道关口", "academic": "进入普通高中", "university": "获得重点大学名额", "poor": "能力出众 · 家庭较贫困（财富最低 10%）", "midRich": "能力中等 · 财富最高 10%", "highRich": "能力出众 · 财富最高 10%", "cohortNote": "这是一组虚拟学生的例子。进入高中和进入重点大学是两道不同的关口：这里展示的学生都通过了第一道，通过第二道的要少得多。"},
    beat2CompareOptions: [{"id": "rich10_p60", "label": "较富裕 · 能力中等"}, {"id": "rich10_top10", "label": "较富裕 · 同样优秀"}],
    mapTitle: '两个假设如何共同影响结果？',
    mapIntro: '主图一次切换一个已保存场景。这里可以在 342 组拟合设定中同时比较两个假设。每个方格显示落入两个区间的模拟结果平均值。',
    mapRows: '行变量',
    mapColumns: '列变量',
    mapOutcome: '结果指标',
    mapLimit: '每个输入的取样范围分成四个等宽区间。方格内的其他假设也有变化，颜色展示已保存结果的分布规律。空白表示该组合没有取样。',
    statPoor: "起点能力很高、家庭较贫困的学生获得重点大学名额",
    statRich: "同样优秀、家庭较富裕的学生获得重点大学名额",
    ratioLabel: "富裕家庭学生的机会 ÷ 贫困家庭学生的机会（1.00 表示相同）：",
    ratioScore: "中考分数相同：早期优势消退得快时 0.96，消退得慢时 1.10",
    ratioJoint: "分数和能力都相同：无论哪种情形都高出约三分之一",
    ratioMeaning: "比值 1.00 表示机会相同。1.36 表示富裕家庭的学生获得名额的可能性高约 36%，不是高 36 个百分点。",
    statNote: "“起点能力很高”指起始能力排在前十分之一。“较贫困”和“较富裕”分别指本地家庭财富最低和最高的 40%。重点大学名额指模型中同龄人最终排名的前 10%，用来代替重点大学。数字是 342 个模拟城市版本的中间值；在不同版本之间，较贫困组的比例约为每 100 人 44 至 69 人，较富裕组约为 74 至 90 人。",
    tabFindings: '探索模拟结果',
    tabAssumptions: '假设清单与页内调试',
    tabSources: '文献、DOI 与数据溯源',
    lblTopic: '研究问题',
    lblCase: '已保存参数情境',
    btnReset: '重置为基准',
    btnCopyLink: '复制链接',
    btnCopied: '链接已复制',
    guardrail: '所有滑块与下拉框严格切换已完成实验的离散保存结果，浏览器端不重新运行模拟，亦不插值生成未测试组合。',
    sweepHeading: '已保存情境全览',
    sweepSub: (n) => `共 ${n} 个已保存情境 · 点击任意行快速切换`,
    casePos: (i, n) => `第 ${i} / ${n} 个情境`,
    deltaTitle: (label) => `相对基准情境（${label}）的变化：`,
    assumpTitle: '全部 119 项模型假设，以及改动它们会怎样',
    assumpLead: '查看模型中每项假设的起始取值、测试范围和证据依据。标注“可动手试”的假设带有一个小滑块，可以看到调整该假设后结果如何变化；你也可以对任意一条假设提出修改建议。“SD”指标准差，即学生之间的典型差距。研究者可以在任意一行展开“研究者专用：代码名称”，查看它在代码中的对应名称。',
    lblSearch: '搜索假设或关键词',
    phSearch: '如：住校、消退、收入、户籍、补习',
    lblGroup: '参数类别',
    optAllGroups: '全部类别',
    lblModel: '所属模型',
    optAllModels: '全部模型',
    lblTinkerableOnly: '仅显示支持页内对比调试的参数',
    assumpCount: (shown, total) => `当前显示 ${shown} / ${total} 项已记录假设`,
    pillTinker: '可动手试',
    metaModelCat: '模型与类别',
    metaDefault: '默认值',
    metaRange: '已测试区间 / 不确定性',
    basisPrefix: '依据来源：',
    inlineTinkerTitle: (label) => `页内调试 · ${label}`,
    inlineSavedSetting: '已保存设定：',
    vsBaseline: '相对基准',
    baselineTag: '基准',
    btnOpenChart: '在图表中显示所选情景',
    btnChallenge: '质疑 / 提出修正建议',
    challengeTitle: (name) => `针对这项假设提出建议：${name}`,
    phSuggested: (val) => `建议值或合理区间（当前默认：${val}）`,
    phNote: '请填写实证文献、广州一线经验或调整理由……',
    btnCopyNote: '复制结构化反馈发给 Dr. Trey Menefee',
    noteCopied: '已复制结构化反馈到剪贴板。',
    permalink: '固定链接',
    srcTitle: '文献锚点、引用格式与数据溯源',
    srcLead: '最终模型在 20,480 组参数设定上运行，每组 40,000 名合成学生（共 8.192 亿学生次）。保留与四项调查目标及本地需求筛查相符的 342 组设定，每张图都在这 342 组设定、沿用已保存的种子重新运行。文件与代码见 research/guangzhou-explorer-342。',
    citeHeading: '引用本工作论文与数据集',
    citeDoiLabel: '数据集 DOI：',
    btnCopyApa: '复制 APA 引文',
    btnCopyBib: '复制 BibTeX',
    apaCopied: 'APA 引文已复制。',
    bibCopied: 'BibTeX 已复制。',
    dlHeading: '下载已校验的数据快照',
    dlData: '全部 15 个主题与已保存情境数据',
    dlAssump: '完整 119 项假设与参数清单',
    dlStory: '示例队列的已保存结果（story_paths.json）',
    dlProv: '实验范围与 SHA-256 校验值',
    dlGithub: 'GitHub 开源仓库（完整 Python 模拟代码）',
    dlZenodo: 'Zenodo 教育图谱总合集',
    anchorsHeading: '核心实证与制度参考文献',
    provHeading: '密码学溯源校验（SHA-256）',
    provLead: '实时读取自 provenance.json，确保每一张图表与动画均可溯源至原始保存输出文件。',
    provColLayer: '层级',
    provColFile: '文件名',
    provColHash: 'SHA-256 哈希值',
    layerServed: '前端服务快照',
    layerSource: '模型原始汇总输出',
    footerLeft: '广州教育机会交互浏览器 · 修订版 1.4 模拟基线 · James W. Menefee III',
    footerRepo: 'Atlas 开源仓库',
    loadError: '无法加载已保存的数据文件，请刷新页面重试。',
    topicGroups: {
      all: '全部研究问题 (15)',
      core: '升学机会与公平性',
      mech: '作用机制与补习限制',
      choice: '补习与时间景观',
      sens: '制度与能力敏感性'
    },
    models: {
      'Final Guangzhou model': '广州最终模型'
    },
    groups: {
      'Simulation design and sensitivity': '模拟设计与敏感性',
      'Population and household resources': '人口结构与家庭资源',
      'School access and hukou': '入学通道与户籍规则',
      'School learning': '校内教学与同伴投入',
      'Tutoring and full-time preparation': '校外补习与全日制备考',
      'Alternative university routes': '多元升学通道（艺考/联考）',
      'Outcomes and comparisons': '结果指标与比较口径'
    },
    topics: {
      "access": {
        "label": "谁能进入重点大学通道？",
        "description": "在本地户籍中能力最强的学生里，来自较贫困家庭的学生进入重点大学通道的比例，远低于来自较富裕家庭的学生。数字为 342 组拟合设定的中位数。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "收入后40%本地家庭",
          "收入前40%本地家庭"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "前 5%能力 · 财富最低与最高 40%",
            "caption": "本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。"
          },
          {
            "label": "前 5%能力 · 财富最低与最高 10%",
            "caption": "本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。"
          },
          {
            "label": "前 10%能力 · 财富最低与最高 40%",
            "caption": "本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。"
          },
          {
            "label": "前 10%能力 · 财富最低与最高 10%",
            "caption": "本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。"
          },
          {
            "label": "前 20%能力 · 财富最低与最高 40%",
            "caption": "本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。"
          },
          {
            "label": "前 20%能力 · 财富最低与最高 10%",
            "caption": "本地户籍学生。起始能力决定全队列的分数线。结果指标是重点大学名额的代理。"
          }
        ]
      },
      "fairness": {
        "label": "中考分数能反映全部公平性吗？",
        "description": "按学生已经考出的中考分数分组比较时，家庭优势显得很小；一旦改按起始能力比较，差距立刻拉大。在 342 组拟合设定中，富贫机会比的中位数在分数相同时为 1.05，分数和起始能力都相同时为 1.36，起始能力相同时为 1.72。",
        "metric": "富贫重点大学通道比率（1.0 为完全均等）",
        "series": [
          "富贫比率"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "分数相近",
            "caption": "本地学生，取中考分数最高的五分之一。在各分数段内做标准化。"
          },
          {
            "label": "分数和起始能力都相近",
            "caption": "分数最高的五分之一。在有对应数据的“分数与能力”组合里联合标准化。"
          },
          {
            "label": "起始能力相近",
            "caption": "本地学生，取起始能力最高的五分之一。在各能力段内做标准化。"
          }
        ]
      },
      "fade": {
        "label": "早期学习优势能持续多久？",
        "description": "在早期优势消退更多的参数组中，贫困高能力学生的升学机会显著上升。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "收入后40%本地家庭",
          "收入前40%本地家庭"
        ],
        "interval": "各消退区间内拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "0–15% 消退",
            "caption": "342 组拟合设定中有 52 组落在该区间。其他抽样输入也在各区间内外变化。"
          },
          {
            "label": "15–30% 消退",
            "caption": "342 组拟合设定中有 58 组落在该区间。其他抽样输入也在各区间内外变化。"
          },
          {
            "label": "30–45% 消退",
            "caption": "342 组拟合设定中有 53 组落在该区间。其他抽样输入也在各区间内外变化。"
          },
          {
            "label": "45–60% 消退",
            "caption": "342 组拟合设定中有 59 组落在该区间。其他抽样输入也在各区间内外变化。"
          },
          {
            "label": "60–75% 消退",
            "caption": "342 组拟合设定中有 60 组落在该区间。其他抽样输入也在各区间内外变化。"
          },
          {
            "label": "75–90% 消退",
            "caption": "342 组拟合设定中有 60 组落在该区间。其他抽样输入也在各区间内外变化。"
          }
        ]
      },
      "inputs": {
        "label": "哪些投入对贫困学生影响最大？",
        "description": "在同样的 342 组拟合设定和队列上逐项关闭各项投入：去掉与财富挂钩的家庭投入使贫困学生的通道率上升 9.8 个百分点，去掉社区师资差距上升 3.1 个，去掉中考后付费渠道上升 3.5 个，去掉中考前补习上升 0.5 个。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "收入后40%本地家庭",
          "收入前40%本地家庭"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "基准情形",
            "caption": "基准：342 个拟合设定，所有投入保持开启。"
          },
          {
            "label": "去掉与财富挂钩的家庭投入",
            "caption": "贫困学生的配对变化中位数：+9.8 个百分点。"
          },
          {
            "label": "去掉社区之间的教师差距",
            "caption": "贫困学生的配对变化中位数：+3.1 个百分点。"
          },
          {
            "label": "去掉中考前补习的效果",
            "caption": "贫困学生的配对变化中位数：+0.5 个百分点。"
          },
          {
            "label": "同时去掉三项早期投入",
            "caption": "贫困学生的配对变化中位数：+13.7 个百分点。"
          },
          {
            "label": "去掉中考后的付费渠道",
            "caption": "贫困学生的配对变化中位数：+3.5 个百分点。"
          },
          {
            "label": "关闭高二重新分班",
            "caption": "贫困学生的配对变化中位数：−3.4 个百分点。"
          }
        ]
      },
      "restriction": {
        "label": "如果限制校外补习会怎样？",
        "description": "限制政策的效果取决于补习的提分幅度，以及富裕家庭是否能够规避限制。每组设定自己的中考前与中考后补习提分幅度一并按倍数缩放。",
        "metric": "贫困高能力生重点大学通道率平均变化（百分点）",
        "series": [
          "各群体均等削减",
          "富裕家庭基本规避"
        ],
        "interval": "342 组拟合设定的均值",
        "cases": [
          {
            "label": "补习提分幅度为拟合值的 0.5 倍",
            "caption": "贫困高能力本地生（能力前 10%）的配对变化，单位为百分点。两组对早期补习预期参与率的总削减幅度相同，均为 40%。各设定间第5–95百分位：−2.0 至 +2.0（均等承担），−2.2 至 +1.6（富裕家庭基本规避）。"
          },
          {
            "label": "补习提分幅度等于拟合值",
            "caption": "贫困高能力本地生（能力前 10%）的配对变化，单位为百分点。两组对早期补习预期参与率的总削减幅度相同，均为 40%。各设定间第5–95百分位：−2.1 至 +2.5（均等承担），−2.6 至 +1.7（富裕家庭基本规避）。"
          },
          {
            "label": "补习提分幅度为拟合值的 2 倍",
            "caption": "贫困高能力本地生（能力前 10%）的配对变化，单位为百分点。两组对早期补习预期参与率的总削减幅度相同，均为 40%。各设定间第5–95百分位：−1.7 至 +3.3（均等承担），−3.0 至 +2.1（富裕家庭基本规避）。"
          },
          {
            "label": "补习提分幅度为拟合值的 3 倍",
            "caption": "贫困高能力本地生（能力前 10%）的配对变化，单位为百分点。两组对早期补习预期参与率的总削减幅度相同，均为 40%。各设定间第5–95百分位：−2.0 至 +3.4（均等承担），−3.8 至 +1.9（富裕家庭基本规避）。"
          },
          {
            "label": "补习提分幅度为拟合值的 4 倍",
            "caption": "贫困高能力本地生（能力前 10%）的配对变化，单位为百分点。两组对早期补习预期参与率的总削减幅度相同，均为 40%。各设定间第5–95百分位：−1.9 至 +4.2（均等承担），−4.0 至 +1.8（富裕家庭基本规避）。"
          }
        ]
      },
      "ranks": {
        "label": "谁会被挤落排位档次？",
        "description": "在学校与班级分配固定的前提下，扣除富裕家庭的模拟补习与全日制加分，观察贫困高能力生排位下滑的比例。在拟合效果下，每 100 名贫困高能力生约有 4 人至少下滑一个排位档次；随着假定的补习效果增大，比例迅速上升（四倍拟合效果时约 17 人）。",
        "metric": "至少下滑一个排位档次的贫困高能力生比例（%）",
        "series": [
          "至少下滑一档的比例"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "0.5 倍拟合效果",
            "caption": "本地户籍、能力前 10% 的贫困学生，每个队列约 878 人。排位变化在学校与轨道分配固定的前提下计算。补习与全日制提分幅度按各设定自身拟合值的指定倍数缩放。"
          },
          {
            "label": "1 倍拟合效果 · 中心情形",
            "caption": "本地户籍、能力前 10% 的贫困学生，每个队列约 878 人。排位变化在学校与轨道分配固定的前提下计算。补习与全日制提分幅度按各设定自身拟合值的指定倍数缩放。"
          },
          {
            "label": "2 倍拟合效果",
            "caption": "本地户籍、能力前 10% 的贫困学生，每个队列约 878 人。排位变化在学校与轨道分配固定的前提下计算。补习与全日制提分幅度按各设定自身拟合值的指定倍数缩放。"
          },
          {
            "label": "3 倍拟合效果 · 压力测试",
            "caption": "本地户籍、能力前 10% 的贫困学生，每个队列约 878 人。排位变化在学校与轨道分配固定的前提下计算。补习与全日制提分幅度按各设定自身拟合值的指定倍数缩放。"
          },
          {
            "label": "4 倍拟合效果 · 压力测试",
            "caption": "本地户籍、能力前 10% 的贫困学生，每个队列约 878 人。排位变化在学校与轨道分配固定的前提下计算。补习与全日制提分幅度按各设定自身拟合值的指定倍数缩放。"
          }
        ]
      },
      "grade": {
        "label": "中考前后的补习参与率",
        "description": "在拟合设定中，中考前约有 23% 的学生接受补习，中考后普通高中学术轨学生约有 34%。若没有 2021 年的限制政策，中考前的比例约为 34%。",
        "metric": "补习参与率（%）",
        "series": [
          "中考前（全部学生）",
          "中考后（普通高中学术轨）"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "拟合设定（全部 342 组）",
            "caption": "补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "没有 2021 年限制政策",
            "caption": "每组设定都在关闭 2021 年中考前补习削减（BAN_RED = 0）的情况下重新运行。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "学期内补习输入最低的三分之一",
            "caption": "114 组设定，学期内补习输入（TERM_SHARE）不超过 5.4%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "学期内补习输入最高的三分之一",
            "caption": "114 组设定，学期内补习输入（TERM_SHARE）不低于 8.8%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "假期补习输入最低的三分之一",
            "caption": "114 组设定，假期补习输入（HOL_SHARE）不超过 11.1%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "假期补习输入最高的三分之一",
            "caption": "114 组设定，假期补习输入（HOL_SHARE）不低于 16.1%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          }
        ]
      },
      "calendar": {
        "label": "住校制度与补习“时间景观”",
        "description": "对比住校生与走读生在学期内的补习参与率，以及住校生在寒暑假的参与率。在拟合设定中，学期内补习的住校生约占 13%，走读生约占 28%，寒暑假任一时段补习的住校生约占 23%。",
        "metric": "分时段补习参与率（%）",
        "series": [
          "住校生（学期内）",
          "走读生（学期内）",
          "住校生（寒暑假任一时段）"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "拟合设定（全部 342 组）",
            "caption": "补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "没有 2021 年限制政策",
            "caption": "每组设定都在关闭 2021 年中考前补习削减（BAN_RED = 0）的情况下重新运行。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "学期内补习输入最低的三分之一",
            "caption": "114 组设定，学期内补习输入（TERM_SHARE）不超过 5.4%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "学期内补习输入最高的三分之一",
            "caption": "114 组设定，学期内补习输入（TERM_SHARE）不低于 8.8%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "假期补习输入最低的三分之一",
            "caption": "114 组设定，假期补习输入（HOL_SHARE）不超过 11.1%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "假期补习输入最高的三分之一",
            "caption": "114 组设定，假期补习输入（HOL_SHARE）不低于 16.1%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          }
        ]
      },
      "wealth": {
        "label": "哪些家庭在购买校外补习？",
        "description": "中考后，本地收入前 40% 家庭的学术轨学生约有 43% 补习，收入后 40% 家庭约为 21%。",
        "metric": "中考后补习参与率（%）",
        "series": [
          "本地收入后40%学术轨学生",
          "本地收入前40%学术轨学生"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "拟合设定（全部 342 组）",
            "caption": "补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "没有 2021 年限制政策",
            "caption": "每组设定都在关闭 2021 年中考前补习削减（BAN_RED = 0）的情况下重新运行。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "学期内补习输入最低的三分之一",
            "caption": "114 组设定，学期内补习输入（TERM_SHARE）不超过 5.4%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "学期内补习输入最高的三分之一",
            "caption": "114 组设定，学期内补习输入（TERM_SHARE）不低于 8.8%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "假期补习输入最低的三分之一",
            "caption": "114 组设定，假期补习输入（HOL_SHARE）不超过 11.1%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          },
          {
            "label": "假期补习输入最高的三分之一",
            "caption": "114 组设定，假期补习输入（HOL_SHARE）不低于 16.1%。 补习学生的比例，各情形内设定的中位数。其他抽样输入也在变化。中考前的分母是整个队列；中考后是普通高中学术轨学生（学期内或假期有任一补习即计入）。"
          }
        ]
      },
      "fulltime": {
        "label": "有多少学生接受全日制补习？",
        "description": "在最终模型中，全日制路线是一项输入：队列中的一定比例（FT_SHARE，0–5%）从付得起学费的候选者中选出。在拟合设定中，每 40,000 人中位数约 1,076 人接受全日制备考，候选者约 1,878 人。模型中没有高端一对一市场。",
        "metric": "每40,000人队列中的人数",
        "series": [
          "全日制备考学生",
          "付得起的候选者"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "全部 342 组拟合设定",
            "caption": "每 40,000 人队列中的人数；各设定的中位数与第5–95百分位。候选者指家庭支付年费不超过收入一半的、较弱一半的学术轨学生。"
          },
          {
            "label": "全日制比例输入最低的三分之一",
            "caption": "114 组设定，全日制比例（FT_SHARE）低于队列的 1.8%。 每 40,000 人队列中的人数；各设定的中位数与第5–95百分位。候选者指家庭支付年费不超过收入一半的、较弱一半的学术轨学生。"
          },
          {
            "label": "全日制比例输入居中的三分之一",
            "caption": "114 组设定，全日制比例（FT_SHARE）为队列的 1.8% 至 3.5%。 每 40,000 人队列中的人数；各设定的中位数与第5–95百分位。候选者指家庭支付年费不超过收入一半的、较弱一半的学术轨学生。"
          },
          {
            "label": "全日制比例输入最高的三分之一",
            "caption": "114 组设定，全日制比例（FT_SHARE）高于队列的 3.5%。 每 40,000 人队列中的人数；各设定的中位数与第5–95百分位。候选者指家庭支付年费不超过收入一半的、较弱一半的学术轨学生。"
          }
        ]
      },
      "schools": {
        "label": "引入216所真实校区清单是否改变结论？",
        "description": "在同样的 342 组设定上，简化学校设定与基于广州 216 所校区的设计，贫困群体的中位数结果非常接近。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "收入后40%本地家庭",
          "收入前40%本地家庭"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "简化的学校设计",
            "caption": "简化的公办学校设定，学术轨比例调整到与校区设计一致（误差在 0.002 以内）。多项制度与学校输入不同；校区招生计划与床位数为暂定。"
          },
          {
            "label": "216 个校区的设计",
            "caption": "基于 216 个已汇编校区、151,000 人的队列；任何付得起的家庭都可选择民办学位。校区招生计划与床位数为暂定。"
          }
        ]
      },
      "skills": {
        "label": "如果纳入第二项非认知能力权重会怎样？",
        "description": "主模型对额外非认知能力赋予零权重；此处展示逐步提高其权重后的敏感性变化。仅限贫困本地生；数字为 342 组拟合设定的中位数。",
        "metric": "贫困本地生进入重点大学通道的比例（%）",
        "series": [
          "认知能力前10%",
          "双项能力均在前10%"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "额外能力权重 0",
            "caption": "拟合设计对额外能力赋予零权重。此处，随着这些被测量的投入获得更大权重，凭这些投入入选的学生受益。"
          },
          {
            "label": "额外能力权重 0.125",
            "caption": "拟合设计对额外能力赋予零权重。此处，随着这些被测量的投入获得更大权重，凭这些投入入选的学生受益。"
          },
          {
            "label": "额外能力权重 0.25",
            "caption": "拟合设计对额外能力赋予零权重。此处，随着这些被测量的投入获得更大权重，凭这些投入入选的学生受益。"
          },
          {
            "label": "额外能力权重 0.375",
            "caption": "拟合设计对额外能力赋予零权重。此处，随着这些被测量的投入获得更大权重，凭这些投入入选的学生受益。"
          },
          {
            "label": "额外能力权重 0.5",
            "caption": "拟合设计对额外能力赋予零权重。此处，随着这些被测量的投入获得更大权重，凭这些投入入选的学生受益。"
          }
        ]
      },
      "extremes": {
        "label": "最贫困十分之一与最富裕十分之一",
        "description": "在起始能力位于前十分之一的本地学生中，来自最贫困十分之一家庭者进入重点大学通道的比例，远低于来自最富裕十分之一家庭者。随后在同样的 342 组拟合设定和队列上，依次去掉每项早期投入。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "最贫困十分之一的本地家庭",
          "最富裕十分之一的本地家庭"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "基准：所有输入都保留",
            "caption": "起始能力位于前十分之一的本地学生中，来自最贫困与最富裕十分之一家庭者，所有输入都保留。342 组拟合设定的中位数。"
          },
          {
            "label": "去掉与财富相关的家庭投入",
            "caption": "配对变化的中位数：最贫困十分之一 +17.8 个百分点，最富裕十分之一 −6.0 个百分点。"
          },
          {
            "label": "去掉社区师资梯度",
            "caption": "配对变化的中位数：最贫困十分之一 +5.4 个百分点，最富裕十分之一 −1.5 个百分点。"
          },
          {
            "label": "去掉中考前补习的效果",
            "caption": "配对变化的中位数：最贫困十分之一 +0.6 个百分点，最富裕十分之一 −0.3 个百分点。"
          },
          {
            "label": "去掉中考后的付费渠道",
            "caption": "配对变化的中位数：最贫困十分之一 +4.0 个百分点，最富裕十分之一 −0.2 个百分点。"
          },
          {
            "label": "去掉三项早期投入",
            "caption": "配对变化的中位数：最贫困十分之一 +24.1 个百分点，最富裕十分之一 −9.1 个百分点。"
          }
        ]
      },
      "hukou": {
        "label": "非本地户籍学生的升学分流去向",
        "description": "户籍名额限制影响公办普高录取，此处展示模型中非本地户籍学生在四类路径间的分布。",
        "metric": "占非本地户籍学生的比例（%）",
        "series": [
          "非本地户籍学生"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "公办普通高中",
            "caption": "分母是模拟队列中没有本地户籍的学生。各路径在不同设定间的中位数相加后可能不等于 100。"
          },
          {
            "label": "民办普通高中",
            "caption": "分母是模拟队列中没有本地户籍的学生。各路径在不同设定间的中位数相加后可能不等于 100。"
          },
          {
            "label": "模型中的退出",
            "caption": "分母是模拟队列中没有本地户籍的学生。各路径在不同设定间的中位数相加后可能不等于 100。"
          },
          {
            "label": "职业教育",
            "caption": "分母是模拟队列中没有本地户籍的学生。各路径在不同设定间的中位数相加后可能不等于 100。"
          }
        ]
      },
      "boarding-home": {
        "label": "高中阶段家庭支持是否仍然重要？",
        "description": "拟合设定会抽取中考后家庭帮助持续多少、住校生能保留多少。这些模拟分别把它设为零、只对走读生完整保留、以及所有学生都走读并完整保留。多数学生住校时结果变化不大；若所有学生都走读，高能力学生的差距比住校生得不到家庭投入时中位数宽 2.1 个百分点（第5–95百分位 -0.0 至 8.6）。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "收入后40%本地家庭",
          "收入前40%本地家庭"
        ],
        "interval": "342 组拟合设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "拟合设定：中考后的家庭投入按各设定抽取值",
            "caption": "342 组拟合设定，中考后的家庭投入取各自抽取的数值（走读生恢复已消退家庭优势的 0–100%，住校生得到其中的 0–50%）。同分数下富贫机会比的中位数为 1.05；在 37% 的设定中低于 1。"
          },
          {
            "label": "中考后没有家庭投入",
            "caption": "同样的 342 组设定和队列，关闭中考后持续的家庭投入。同分数下富贫机会比的中位数为 1.04；在 39% 的设定中低于 1。"
          },
          {
            "label": "完整的家庭投入，但住校生得不到",
            "caption": "走读生保留全部家庭优势；住校生（84.6%）得不到恢复的那一部分。同分数下富贫机会比的中位数为 1.05；在 37% 的设定中低于 1。"
          },
          {
            "label": "完整的家庭投入，所有学生走读",
            "caption": "没有住校：每名学生在高中阶段都保留全部家庭优势。同分数下富贫机会比的中位数为 1.10；在 20% 的设定中低于 1。"
          }
        ]
      },
      "fitted": {
        "label": "拟合观察到的补习参与率与成绩梯度",
        "description": "重新抽取设定，只保留能复现观察到的补习参与率以及家庭财富与中考成绩梯度的设定。在拟合设定中，贫困与富裕家庭进入模拟重点大学通道的差距依然很大，补习只解释其中一小部分；分数相同时富裕学生是否领先，则取决于早期优势消退得有多快。",
        "metric": "进入模拟重点大学通道的比例（%）",
        "series": [
          "收入后40%本地家庭",
          "收入前40%本地家庭"
        ],
        "interval": "各情境内设定的中位数与第5–95百分位区间",
        "cases": [
          {
            "label": "全部 20,480 组设定",
            "caption": "20,480 组设定。所有抽取的设定，不论是否与调查相符。同分数下的机会之比中位数 1.05，在 66% 的设定中高于 1；补习使富贫差距变化 +2.2 个百分点（中位数）。"
          },
          {
            "label": "与调查相符：342 组设定",
            "caption": "342 组设定。中考前补习占同龄人 15–30%、中考前最富与最贫四分之一家庭的补习比例之比为 2.5–6.0，入学后补习占学术方向学生 20–40%，家庭财富解释中考成绩方差 8–17%，并要求本地学位需求低于 0.9。同分数下的机会之比中位数 1.05，在 63% 的设定中高于 1；补习使富贫差距变化 +1.6 个百分点（中位数）。"
          },
          {
            "label": "与调查相符，早期优势消退得快",
            "caption": "94 组设定。早期优势消退速度不低于 0.67 的拟合设定：领先优势大多会消退。同分数下的机会之比中位数 0.96，在 37% 的设定中高于 1；补习使富贫差距变化 +1.3 个百分点（中位数）。"
          },
          {
            "label": "与调查相符，早期优势消退得慢",
            "caption": "120 组设定。早期优势消退速度低于 0.33 的拟合设定：领先优势大多会保留。同分数下的机会之比中位数 1.10，在 85% 的设定中高于 1；补习使富贫差距变化 +2.1 个百分点（中位数）。"
          },
          {
            "label": "与调查相符，家庭优势消退较慢",
            "caption": "101 组设定。家庭优势的消退速度不到教师与早期补习优势的三分之一。同分数下的机会之比中位数 1.08，在 70% 的设定中高于 1；补习使富贫差距变化 +1.4 个百分点（中位数）。"
          },
          {
            "label": "与调查相符，补习对较强学生帮助大得多",
            "caption": "122 组设定。补习对能力较高学生的帮助远大于能力较低的学生（能力斜率取值不低于三分之二）。同分数下的机会之比中位数 1.04，在 62% 的设定中高于 1；补习使富贫差距变化 +1.7 个百分点（中位数）。"
          }
        ]
      }
    }
  }
};

/* ---------------------------------------------------------------------------------------------
   Additions: desktop note, opening animation, "Set the dials yourself", and plain-English
   wording for the explorer, assumptions and sources tabs. No variable or code names appear in
   any visible string; code names live only in data files and in a collapsed "for researchers" detail.
   --------------------------------------------------------------------------------------------- */
Object.assign(window.GZ_I18N.en, {
  desktopNote: 'Best viewed on a desktop or tablet; it works on phones too.',
  modeDials: 'Set the dials yourself',
  skipToDials: 'Set the dials yourself ↓',
  dialsKicker: 'TRY IT YOURSELF',
  heroDialsLink: 'Think we got an assumption wrong? You can change the main ones yourself.',
  tabFindings: 'Explore results',
  tabAssumptions: 'Assumptions & tinker',
  tabSources: 'Sources, DOI & provenance',
  explorerDialsBtn: 'Set the dials yourself',
  topicHeadingDefault: 'Who reaches a selective university',
  lblSlider: 'Saved case slider',
  sweepNote: 'Click any saved case to compare',
  mapLead: 'The main charts change one saved case at a time. Here you can compare two assumptions across the 342 fitted settings. Each square averages the saved outcomes in that pair of ranges.',
  linkExplorerFiles: 'Explorer rerun scripts and saved outputs on the 342 settings (GitHub)',
  forResearchers: 'For researchers: code name',
  forResearchersNote: 'The name this assumption has in the model code and in the saved data files:',
  assumpSdNote: 'SD = standard deviation, a typical spread between pupils.',
  fairnessNote: 'This chart shows the median across the 342 fitted settings: richer ÷ poorer chances of 1.05 at the same score, 1.36 at the same score and talent, and 1.72 at the same talent. The first depends on how fast early advantages fade: it is 0.96 if they fade fast and 1.10 if they fade slowly.',
  fairnessJumpFitted: 'See fast and slow fade-out',
  fairnessJumpDials: 'Set the dials yourself',
  srcLeadPlain: 'The final model tried 20,480 sets of assumptions, with 40,000 imaginary pupils in each. We kept the 342 that match survey data, and every chart on this page comes from those 342. All of them use imaginary pupils, to show what follows from stated assumptions.',
  citeLead: 'Collection DOI:',
  dlDataLabel: 'All 15 topics and saved cases',
  dlDialsLabel: 'The 20,480 saved runs behind the dials',
  dlProvLabel: 'Experiment scope and SHA-256 fingerprints',
  provPlain: 'A SHA-256 fingerprint is a long code that changes if even one character of a file changes, so you can check that the numbers on this page match the saved files.',
  flow: {
    title: 'Watch talented pupils pass through the two gates',
    aria: 'Animation. Dots for imaginary talented pupils, teal for poorer families and orange for richer families, pass the high-school entrance exam, a banded high school and the university entrance exam. More of the richer pupils than the poorer pupils end in a selective university place.',
    illustration: 'Illustration',
    legendPoor: 'Poorer family',
    legendRich: 'Richer family',
    gate1: 'Gate 1 · Zhongkao',
    gate1sub: 'high-school entrance exam',
    gate2: 'Gate 2 · Gaokao',
    gate2sub: 'university entrance exam',
    band: 'Banded high-school classes',
    spawn: 'Talented pupils',
    binUni: 'Selective university place',
    binOther: 'Other routes',
    per100: 'in 100',
    caption: (poor, rich, academic) => `Each dot is an imaginary talented pupil. The paths and timing are an illustration. The end counts come from our saved runs: about ${poor} in 100 talented pupils from poorer families and ${rich} in 100 from richer families reach a selective university place. At the first gate, ${academic} in 100 talented pupils in the saved example group entered an academic high school.`,
    pause: 'Pause',
    play: 'Resume',
    replay: 'Replay'
  },
  dials: {
    title: 'Set the dials yourself',
    lead: 'Every answer here comes from runs we already computed; the page finds the runs closest to your settings.',
    sub: 'Move a dial to say what you think is true. Dials you leave alone are averaged over everything we tried. Nothing new is simulated in your browser.',
    notSet: 'Not set (any value)',
    clear: 'Clear',
    groupMain: 'Main dials',
    groupAsk: 'Questions people ask',
    presetsLabel: 'Try a scenario',
    presets: [
      { id: 'tutoring', label: 'Tutoring works much better than studies suggest', desc: 'Sets only the tutoring dial to a very high effect.' },
      { id: 'family', label: 'Family advantage lasts', desc: 'A strong home boost that fades slowly, while school gains fade less.' },
      { id: 'luck', label: 'Exams are luckier', desc: 'Sets only the luck-in-exam-scores dial to very high.' },
      { id: 'compound', label: 'Early advantages compound', desc: 'Sets only the “builds on itself” dial to high: pupils who are ahead at 15 keep pulling ahead.' },
      { id: 'fade', label: 'Early advantages fade', desc: 'A head start wears off and does not build on itself.' }
    ],
    reset: 'Reset all dials',
    toggle: 'Only versions that match real survey data',
    toggleHint: (a, n) => `${a.toLocaleString('en')} of the ${n.toLocaleString('en')} saved runs match surveys on how many pupils take tutoring and how much family background explains score differences. Untick to use all of them.`,
    resultsTitle: 'What the saved runs say',
    loading: 'Loading the saved runs…',
    error: 'The saved runs could not be loaded. Please refresh the page.',
    setCount: (k, n) => `${k} of ${n} dials set; the rest are averaged over.`,
    noneSet: 'No dials set: this is the answer averaged over every saved run.',
    ess: (e, m) => `Effective number of runs behind this answer: about ${e.toLocaleString('en')} (out of ${m.toLocaleString('en')} in the pool).`,
    warnFew: 'Few saved runs near these settings — treat with caution.',
    warnVeryFew: 'Very few saved runs are near these settings, so this answer rests on only a handful of runs. Treat it as a rough hint.',
    legend: 'The dark tick on each bar is the answer with no dials set. On the ratio bars the dashed line marks 1.00, equal chances.',
    levels: ['Very low', 'Low', 'Middle', 'High', 'Very high'],
    lean: {
      low: 'Runs that match surveys lean toward the low end.',
      mid: 'Runs that match surveys cover the whole range.',
      high: 'Runs that match surveys lean toward the high end.'
    },
    plausible: 'Plausible range',
    vs: 'vs. no dials set',
    same: 'about the same as with no dials set',
    mini: { poor: 'Poorer', rich: 'Richer', gap: 'Gap', runs: 'Runs' },
    rows: {
      poor: { label: 'Talented pupils from poorer families who reach a selective university place', fmt: (n) => `${n} in 100`, help: 'Out of every 100 pupils who start in the top tenth for ability, from the poorest 40% of local families.' },
      rich: { label: 'Equally talented pupils from richer families who reach one', fmt: (n) => `${n} in 100`, help: 'The same, for the richest 40% of local families.' },
      gap: { label: 'The gap between them', fmt: (n) => `${n} points`, help: 'Richer minus poorer, in places per 100 talented pupils.' },
      S: { label: 'Richer ÷ poorer chance at the same entrance score', fmt: (n) => String(n), help: '1.00 means equal chances for pupils with the same zhongkao score. Below 1.00 means poorer pupils do slightly better; above 1.00, richer pupils. Try the “builds on itself” dial.' },
      Sstar: { label: 'Richer ÷ poorer chance at the same score and the same starting talent', fmt: (n) => String(n), help: 'Above 1.00 means richer pupils are more likely to win a place. 1.30 means about 30% more likely.' },
      T: { label: 'Richer ÷ poorer chance at the same starting talent, whatever the score', fmt: (n) => String(n), help: 'Compares pupils who started equally talented, without looking at how they scored.' },
      tut: { label: 'Share of the gap that tutoring accounts for', fmt: (n) => `${n}%`, help: 'We switch tutoring off in each run and see how much of the gap disappears.' }
    },
    summary: (res, base, nSet) => {
      const r = (x) => Math.round(x);
      return nSet
        ? `With your dials, about ${r(res.poor)} in 100 talented poorer pupils and ${r(res.rich)} in 100 talented richer pupils reach a selective university place, a gap of ${r(res.gap)} points. With no dials set it is ${r(base.poor)} and ${r(base.rich)}.`
        : `With no dials set, about ${r(res.poor)} in 100 talented poorer pupils and ${r(res.rich)} in 100 talented richer pupils reach a selective university place, a gap of ${r(res.gap)} points. Move a dial to see what changes.`;
    },
    how: {
      summary: 'How the answer is found',
      body: [
        'We saved 20,480 runs of the imaginary city, each with its own mix of assumptions. For every dial you set, a run counts for more the closer its value is to yours. It is a bell-shaped weighting: a run whose value is a fifth of the dial’s range away counts about 60% as much. Dials you leave alone are ignored, so those assumptions are averaged over everything we tried.',
        'Each number shown is the weighted median: the middle value of the saved runs after weighting. Tutoring’s share of the gap compares each run with the same run when tutoring is switched off.',
        'The effective number of runs says how many equally weighted runs the answer is worth. When it is small, the answer rests on few runs and can jump around.',
        'With “only versions that match real survey data” ticked, we use the 342 runs whose tutoring take-up and family-background effects match surveys. Unticked, we use all 20,480.'
      ]
    },
    items: {
      DYN_COMP: { name: 'Does an early head start build on itself?', help: 'Low: a head start can only wear off. High: pupils who are ahead at 15 learn faster afterwards, so the head start grows.', lo: 'It only wears off', hi: 'It keeps building', fmt: '{v}% of later growth builds on skill already gained', evidence: 'Research in other countries says early skill can build on itself, but nobody has measured it for pupils between the zhongkao and the gaokao.' },
      GROW: { name: 'How fast talent keeps growing after 15', help: 'How much extra learning each unit of natural ability brings in senior high school.', lo: 'Slowly', hi: 'Quickly', evidence: 'Not measured, so we test a wide range. It changes the answer little.' },
      DECAY: { name: 'How fast early advantages fade', help: 'By senior high school, how much of the head start from early teaching, home and tutoring has worn off.', lo: 'Most of it lasts', hi: 'Most of it fades', fmt: '{v}% of the head start has faded', evidence: 'Studies of school-year gains find they fade fast (toward high). How fast a home advantage fades is not known.' },
      HOME: { name: 'How much family background boosts learning before age 15', help: 'How much extra learning a richer home brings before the high-school entrance exam.', lo: 'Almost none', hi: 'A big boost', evidence: '' },
      HOME_FADE_RATIO: { name: 'How long home advantage lasts compared with school gains', help: 'Low: the home advantage fades much more slowly than gains from teachers and tutoring. High: it fades just as fast.', lo: 'Home advantage lasts much longer', hi: 'Fades as fast as school gains', fmt: 'Home advantage fades at {v}% of the speed of school gains', evidence: 'Not known from data, so we test everything from much longer-lasting to equal.' },
      TEACH_SD: { name: 'How much teachers differ in quality', help: 'How big the gap is between a weaker and a stronger teacher.', lo: 'All much alike', hi: 'Big differences', evidence: '' },
      TEACH_ZONE: { name: 'Neighbourhood gap in teacher quality', help: 'How much better junior-school teachers are in richer neighbourhoods.', lo: 'No gap', hi: 'A large gap', evidence: '' },
      NOISE: { name: 'How much luck is in an exam score', help: 'How much a score depends on the day rather than on real learning.', lo: 'Very reliable', hi: 'Quite lucky', evidence: '' },
      TUT_EFF: { name: 'How much tutoring raises scores', help: 'The score boost one pupil gets from tutoring, both before and after the high-school entrance exam.', lo: 'Hardly at all', hi: 'Quite a lot', evidence: 'Most studies (mainly Chinese): low. A few Korean studies: higher.' },
      TUT_TAL_SLOPE: { name: 'Does tutoring help stronger pupils more?', help: 'Low: tutoring helps every pupil the same. High: it helps stronger pupils much more than weaker ones.', lo: 'Helps everyone equally', hi: 'Helps stronger pupils much more', evidence: 'Not well measured, so we test the whole range.' },
      BOARD_HOME: { name: 'How much contact boarders keep with home', help: 'Boarders live at school most of the week. This is how much of day pupils’ family support they still get.', lo: 'Almost none', hi: 'About half as much', fmt: 'Boarders get {v}% of what day pupils get', evidence: 'Not measured. This is one of the data gaps.' },
      BAN_RED: { name: 'How strictly the Double Reduction tutoring ban is enforced', help: 'How much the ban cuts tutoring before the high-school entrance exam.', lo: 'Barely enforced', hi: 'Cuts it by about 60%', fmt: 'Early tutoring cut by about {v}%', evidence: 'A survey found about half as many pupils tutoring after the ban, but spending fell much less, so the true cut is hard to pin down.' },
      NONHUKOU: { name: 'Share of pupils without local hukou', help: 'Pupils without a Guangzhou household registration face different school-place rules.', lo: '10 in 100 pupils', hi: '40 in 100 pupils', fmt: '{v} in 100 pupils', evidence: 'The real share is uncertain, so we test 10 to 40 in 100.' },
      ART_SHARE: { name: 'Size of the art-exam route', help: 'How many pupils reach university through the art-exam route instead of the ordinary exam. The much smaller Hong Kong joint-exam route varies freely in the saved runs.', lo: 'Almost nobody', hi: '6 in 100 pupils', fmt: '{v} in 100 pupils', evidence: 'We test 0 to 6 in 100 pupils.' }
    }
  }
});

Object.assign(window.GZ_I18N.zh, {
  desktopNote: '建议在电脑或平板上浏览；手机上同样可用。',
  modeDials: '自己动手调旋钮',
  skipToDials: '自己动手调旋钮 ↓',
  dialsKicker: '亲自试一试',
  heroDialsLink: '觉得我们的某项假设不对？主要的几项你可以自己改。',
  tabFindings: '探索模拟结果',
  tabAssumptions: '假设清单与页内调试',
  tabSources: '文献、DOI 与数据溯源',
  explorerDialsBtn: '自己动手调旋钮',
  topicHeadingDefault: '谁能进入重点大学名额',
  lblSlider: '已保存情境滑块',
  sweepNote: '点击任一已保存情境进行比较',
  mapLead: '主图一次切换一个已保存场景。这里可以在 342 组拟合设定中同时比较两个假设。每个方格显示落入两个区间的模拟结果平均值。',
  linkExplorerFiles: '在 342 组设定上重新运行的脚本与已保存输出（GitHub）',
  forResearchers: '研究者专用：代码名称',
  forResearchersNote: '这项假设在模型代码和已保存数据文件中的名称：',
  assumpSdNote: 'SD 即标准差，指学生之间的典型差距。',
  fairnessNote: '这张图显示 342 组拟合设定的中位数：分数相同时，富裕学生的机会 ÷ 贫困学生的机会为 1.05；分数和能力都相同时为 1.36；能力相同时为 1.72。第一个数字取决于早期优势消退得有多快：消退得快为 0.96，消退得慢为 1.10。',
  fairnessJumpFitted: '查看消退快与慢两种情形',
  fairnessJumpDials: '自己动手调旋钮',
  srcLeadPlain: '最终模型尝试了 20,480 组假设，每组有 4 万名虚拟学生。我们保留了与调查数据相符的 342 组，本页的每张图都来自这 342 组。所有实验用的都是虚拟学生，用来展示在既定假设下会得出什么。',
  citeLead: '数据集 DOI：',
  dlDataLabel: '全部 15 个主题与已保存情境',
  dlDialsLabel: '“旋钮”背后的 20,480 次已保存模拟',
  dlProvLabel: '实验范围与 SHA-256 指纹',
  provPlain: 'SHA-256 指纹是一长串代码，文件哪怕改动一个字符它就会变，所以你可以核对本页的数字与已保存文件是否一致。',
  flow: {
    title: '看看能力出众的学生如何通过两道关口',
    aria: '动画：每个圆点代表一名虚拟的优秀学生，青绿色来自较贫困家庭，橙色来自较富裕家庭。他们依次经过中考、高中分层班级和高考。较富裕家庭的学生最终进入重点大学名额的比例更高。',
    illustration: '示意图',
    legendPoor: '较贫困家庭',
    legendRich: '较富裕家庭',
    gate1: '第一关 · 中考',
    gate1sub: '高中阶段学校招生考试',
    gate2: '第二关 · 高考',
    gate2sub: '大学入学考试',
    band: '高中分层班级',
    spawn: '优秀学生',
    binUni: '重点大学名额',
    binOther: '其他路径',
    per100: '每 100 人',
    caption: (poor, rich, academic) => `每个圆点是一名虚拟的优秀学生。路径与时间只是示意。最终的数字来自已保存的模拟：家庭较贫困的优秀学生每 100 人约 ${poor} 人、家庭较富裕的约 ${rich} 人获得重点大学名额。在第一关，已保存的示例组中每 100 名优秀学生有 ${academic} 人进入了普通高中。`,
    pause: '暂停',
    play: '继续',
    replay: '重播'
  },
  dials: {
    title: '自己动手调旋钮',
    lead: '这里的每一个答案都来自我们已经算好的模拟；页面会找出与你的设置最接近的那些模拟。',
    sub: '移动旋钮，表达你认为什么是真的。你不动的旋钮，会对我们试过的所有取值取平均。浏览器里不会运行任何新的模拟。',
    notSet: '未设置（任意取值）',
    clear: '清除',
    groupMain: '主要旋钮',
    groupAsk: '大家常问的问题',
    presetsLabel: '试试这些情景',
    presets: [
      { id: 'tutoring', label: '补习比研究显示的有效得多', desc: '只把补习效果这个旋钮调到很高。' },
      { id: 'family', label: '家庭优势持续存在', desc: '家庭助力很大且消退很慢，学校带来的收益消退得较少。' },
      { id: 'luck', label: '考试更靠运气', desc: '只把“成绩里的运气成分”这个旋钮调到很高。' },
      { id: 'compound', label: '早期优势不断累积', desc: '只把“领先优势会自己越滚越大”这个旋钮调到很高：15 岁时领先的学生会越领先越多。' },
      { id: 'fade', label: '早期优势逐渐消退', desc: '领先优势慢慢消退，不会自己越滚越大。' }
    ],
    reset: '全部重置',
    toggle: '只用与真实调查数据相符的版本',
    toggleHint: (a, n) => `在已保存的 ${n.toLocaleString('en')} 次模拟中，有 ${a.toLocaleString('en')} 次在补习参与率和家庭背景对成绩差异的解释力上与调查相符。取消勾选则使用全部模拟。`,
    resultsTitle: '已保存的模拟显示了什么',
    loading: '正在载入已保存的模拟……',
    error: '无法载入已保存的模拟，请刷新页面。',
    setCount: (k, n) => `已设置 ${k} 个旋钮（共 ${n} 个）；其余取平均。`,
    noneSet: '尚未设置任何旋钮：这是对全部已保存模拟取平均的答案。',
    ess: (e, m) => `这个答案背后的有效模拟数：约 ${e.toLocaleString('en')}（候选池共 ${m.toLocaleString('en')} 个）。`,
    warnFew: '与这些设置接近的已保存模拟很少——请谨慎看待。',
    warnVeryFew: '与这些设置接近的已保存模拟极少，这个答案只依赖寥寥几次模拟，只能当作粗略的提示。',
    legend: '每根条上的深色短线是未设置任何旋钮时的答案。比值条上的虚线标出 1.00，即机会相同。',
    levels: ['很低', '较低', '中等', '较高', '很高'],
    lean: {
      low: '与调查相符的模拟偏向低端。',
      mid: '与调查相符的模拟覆盖整个范围。',
      high: '与调查相符的模拟偏向高端。'
    },
    plausible: '合理范围',
    vs: '较未设置旋钮时',
    same: '与未设置旋钮时基本相同',
    mini: { poor: '较贫困', rich: '较富裕', gap: '差距', runs: '有效模拟数' },
    rows: {
      poor: { label: '家庭较贫困的优秀学生中，获得重点大学名额的比例', fmt: (n) => `每 100 人中约 ${n} 人`, help: '指起始能力排前十分之一、且家庭财富处于本地最低 40% 的学生，每 100 人的情况。' },
      rich: { label: '能力同样出众、家庭较富裕的学生中，获得名额的比例', fmt: (n) => `每 100 人中约 ${n} 人`, help: '同样的统计，对象是本地家庭财富最高的 40%。' },
      gap: { label: '两者之间的差距', fmt: (n) => `${n} 个百分点`, help: '较富裕减去较贫困，单位是每 100 名优秀学生中的名额数。' },
      S: { label: '中考分数相同时，富裕学生的机会 ÷ 贫困学生的机会', fmt: (n) => String(n), help: '1.00 表示中考分数相同的学生机会相同；低于 1.00 表示较贫困学生的机会略高，高于 1.00 则表示较富裕学生更高。可以试试“领先优势会自己越滚越大”这个旋钮。' },
      Sstar: { label: '分数和起始能力都相同时，富裕学生的机会 ÷ 贫困学生的机会', fmt: (n) => String(n), help: '高于 1.00 表示较富裕学生更有可能获得名额；1.30 即高约 30%。' },
      T: { label: '起始能力相同时（不论分数），富裕学生的机会 ÷ 贫困学生的机会', fmt: (n) => String(n), help: '比较起点同样优秀的学生，不看他们后来的分数。' },
      tut: { label: '补习在差距中所占的份额', fmt: (n) => `${n}%`, help: '在每次模拟中把补习关掉，看有多大一部分差距随之消失。' }
    },
    summary: (res, base, nSet) => {
      const r = (x) => Math.round(x);
      return nSet
        ? `按你的设置，能力出众的较贫困学生每 100 人约 ${r(res.poor)} 人、较富裕学生约 ${r(res.rich)} 人获得重点大学名额，差距为 ${r(res.gap)} 个百分点。不设置任何旋钮时分别是 ${r(base.poor)} 和 ${r(base.rich)}。`
        : `不设置任何旋钮时，能力出众的较贫困学生每 100 人约 ${r(res.poor)} 人、较富裕学生约 ${r(res.rich)} 人获得重点大学名额，差距为 ${r(res.gap)} 个百分点。移动一个旋钮，看看会有什么变化。`;
    },
    how: {
      summary: '这个答案是怎么得出的',
      body: [
        '我们保存了 20,480 次假想城市的模拟，每次的假设组合都不同。你设置的每一个旋钮，都会让取值越接近你设置的模拟占越大的权重。这是一种钟形加权：取值与你的设置相差旋钮范围五分之一的模拟，权重约为 60%。你不动的旋钮会被忽略，也就是对我们试过的所有取值取平均。',
        '页面上的每个数字都是加权中位数，即加权后各次已保存模拟的中间值。“补习在差距中所占的份额”，是把每次模拟与关掉补习的同一次模拟相比得出的。',
        '“有效模拟数”表示这个答案相当于多少次权重相同的模拟。数字很小时，答案只依赖少数几次模拟，可能忽高忽低。',
        '勾选“只用与真实调查数据相符的版本”时，使用补习参与率和家庭背景影响与调查相符的 342 次模拟；取消勾选则使用全部 20,480 次。'
      ]
    },
    items: {
      DYN_COMP: { name: '早期的领先优势会自己越滚越大吗', help: '数值低：领先优势只会慢慢消退；数值高：15 岁时领先的学生之后学得更快，领先优势会不断扩大。', lo: '只会消退', hi: '不断累积', fmt: '后期增长中有 {v}% 建立在已有技能之上', evidence: '其他国家的研究认为早期技能可以自我累积，但对于从中考到高考的学生，还没有人测量过。' },
      GROW: { name: '15 岁以后天赋增长得有多快', help: '高中阶段，每一份天赋能带来多少额外的学习收益。', lo: '很慢', hi: '很快', evidence: '尚无实测数据，所以我们测试很宽的范围。它对答案的影响不大。' },
      DECAY: { name: '早期优势消退得有多快', help: '到高中阶段，早期教学、家庭和补习带来的领先优势已经消退了多少。', lo: '大部分保留', hi: '大部分消退', fmt: '{v}% 的领先优势已经消退', evidence: '关于学年收益的研究发现它们消退很快（偏高）；家庭优势消退多快尚不清楚。' },
      HOME: { name: '15 岁之前，家庭背景对学习的助力有多大', help: '中考之前，较富裕的家庭能带来多少额外的学习收益。', lo: '几乎没有', hi: '助力很大', evidence: '' },
      HOME_FADE_RATIO: { name: '家庭优势比学校带来的收益持续得更久吗', help: '数值低：家庭优势比教师和补习带来的收益消退慢得多；数值高：两者消退一样快。', lo: '家庭优势持续久得多', hi: '与学校收益一样快消退', fmt: '家庭优势的消退速度是学校收益的 {v}%', evidence: '数据上尚无定论，所以我们从“持续久得多”一直测试到“一样快”。' },
      TEACH_SD: { name: '教师质量的差别有多大', help: '一位较弱的教师和一位较强的教师之间差距有多大。', lo: '都差不多', hi: '差别很大', evidence: '' },
      TEACH_ZONE: { name: '不同社区之间教师质量的差距', help: '较富裕社区的初中教师比其他社区好多少。', lo: '没有差距', hi: '差距很大', evidence: '' },
      NOISE: { name: '一次考试成绩里有多少运气成分', help: '成绩有多少取决于当天的发挥，而不是真实的学习水平。', lo: '非常可靠', hi: '运气成分很大', evidence: '' },
      TUT_EFF: { name: '补习能让成绩提高多少', help: '一名学生靠补习能多得多少分，包括中考之前和之后。', lo: '几乎没用', hi: '提高很多', evidence: '多数研究（主要来自中国）：低。少数韩国研究：较高。' },
      TUT_TAL_SLOPE: { name: '补习对成绩更强的学生帮助更大吗', help: '数值低：补习对每个学生帮助相同；数值高：对较强的学生帮助大得多。', lo: '对所有人帮助相同', hi: '对较强学生帮助大得多', evidence: '测量不充分，所以我们测试整个范围。' },
      BOARD_HOME: { name: '住校生与家里保持多少联系', help: '住校生一周大部分时间住在学校。这里指他们仍能得到的、相当于走读生所得家庭支持的比例。', lo: '几乎没有', hi: '约为走读生的一半', fmt: '住校生得到走读生的 {v}%', evidence: '尚无实测数据，这是我们缺少的数据之一。' },
      BAN_RED: { name: '“双减”补习禁令执行得有多严', help: '禁令把中考前的补习减少了多少。', lo: '几乎没有执行', hi: '减少约 60%', fmt: '中考前补习减少约 {v}%', evidence: '一项调查发现禁令后补习的学生约少了一半，但花费降幅小得多，所以真实的减幅很难确定。' },
      NONHUKOU: { name: '没有广州户口的学生占多少', help: '没有广州户籍的学生，面临不同的学位规则。', lo: '每 100 人中 10 人', hi: '每 100 人中 40 人', fmt: '每 100 名学生中 {v} 人', evidence: '真实比例不确定，我们测试每 100 人中 10 到 40 人。' },
      ART_SHARE: { name: '艺考路线的规模', help: '通过艺术类考试路线升入大学、而不走普通高考的学生有多少。规模小得多的香港联合招考路线，在各次已保存的模拟中自由变化。', lo: '几乎没有', hi: '每 100 人中 6 人', fmt: '每 100 名学生中 {v} 人', evidence: '我们测试每 100 人中 0 到 6 人。' }
    }
  }
});

/* ---------------------------------------------------------------------------------------------
   Chinese wording for the saved cases that data.json stores in English, plus the remaining
   labels (skip link, accessible names, source links, copied notes) and the dials link button.
   explorer.js reads caseLabels / caption() when a topic has no hand-written Chinese case text.
   --------------------------------------------------------------------------------------------- */
Object.assign(window.GZ_I18N.en, {
  skipLink: 'Skip to content',
  ariaLanguage: 'Language',
  ariaMode: 'Reading mode',
  ariaHeadline: 'Headline results from the 342 fitted versions of the simulated city',
  ariaStorySteps: 'Storyboard steps',
  ariaSections: 'Explorer sections',
  ariaFilterTopics: 'Filter research questions by theme',
  ariaPrevCase: 'Previous saved case',
  ariaNextCase: 'Next saved case',
  ariaCaseSlider: 'Saved case slider',
  ariaChart: 'Saved result chart',
  ariaStoryChart: 'Storyboard saved result chart',
  linkEarlierArchive: 'GitHub working-paper archive (earlier revision)',
  linkZenodo: 'Zenodo Atlas of Education collection',
  noteTitle: 'Guangzhou Model Assumption Note (Rev 1.4 · Dr. Trey Menefee)',
  noteDefault: 'Default', noteRange: 'Range', noteSuggested: 'Suggested', noteRationale: 'Rationale', noteLink: 'Link',
  noteUnspecified: '(not specified)', promptCopy: 'Copy:'
});
Object.assign(window.GZ_I18N.zh, {
  skipLink: '跳到正文',
  ariaLanguage: '语言',
  ariaMode: '阅读方式',
  ariaHeadline: '与调查相符的 342 个模拟版本得出的主要结果',
  ariaStorySteps: '故事步骤',
  ariaSections: '浏览器分区',
  ariaFilterTopics: '按主题筛选研究问题',
  ariaPrevCase: '上一个已保存情境',
  ariaNextCase: '下一个已保存情境',
  ariaCaseSlider: '已保存情境滑块',
  ariaChart: '已保存结果图',
  ariaStoryChart: '故事步骤中的已保存结果图',
  linkEarlierArchive: 'GitHub 工作论文存档（早期修订版）',
  linkZenodo: 'Zenodo 上的“教育图集”合集',
  noteTitle: '广州教育模型假设反馈（修订版 1.4 · Dr. Trey Menefee）',
  noteDefault: '默认值', noteRange: '取值范围', noteSuggested: '建议取值', noteRationale: '理由', noteLink: '链接',
  noteUnspecified: '（未填写）', promptCopy: '请复制：',
  caseLabels: {
    'Reference': '基准情形',
    'Remove wealth-linked home inputs': '去掉与财富挂钩的家庭投入',
    'Remove neighborhood teacher gradient': '去掉社区之间的教师差距',
    'Remove pre-gate tutoring effects': '去掉中考前补习的效果',
    'Remove all three early inputs': '同时去掉三项早期投入',
    'Remove post-gate paid channels': '去掉中考后的付费渠道',
    'Turn off later class reassignment': '关闭高二重新分班',
    'Junior 0 · senior 0 score gain': '初中提分 0 · 高中提分 0',
    'Junior 0.05 · senior 0.025 score gain': '初中提分 0.05 · 高中提分 0.025',
    'Junior 0.075 · senior 0.05 score gain': '初中提分 0.075 · 高中提分 0.05',
    'Junior 0.15 · senior 0.1 score gain': '初中提分 0.15 · 高中提分 0.1',
    'Junior 0.3 · senior 0.2 score gain': '初中提分 0.3 · 高中提分 0.2',
    'Junior 0.5 · senior 0.4 score gain': '初中提分 0.5 · 高中提分 0.4',
    'No tutoring': '没有补习',
    '0.08 SD': '0.08 个标准差',
    '0.18 SD · central': '0.18 个标准差 · 中心情形',
    '0.39 SD': '0.39 个标准差',
    '0.75 SD · stress': '0.75 个标准差 · 压力测试',
    '1.00 SD · stress': '1.00 个标准差 · 压力测试',
    'Central post-policy case': '政策实施后的中心情形',
    'Forced no tutoring': '强制不补习',
    'No seller access': '没有补习机构可选',
    'Zero gain and public signal': '提分与公众预期均为零',
    '0.08 SD learning gain and signal': '提分与预期均为 0.08 个标准差',
    '0.39 SD learning gain and signal': '提分与预期均为 0.39 个标准差',
    '0.75 SD stress': '0.75 个标准差 · 压力测试',
    '1.00 SD stress': '1.00 个标准差 · 压力测试',
    'Zero gains with unchanged beliefs': '实际提分为零，家庭预期不变',
    'Grade 11 higher realized gains only': '仅高二实际提分更高',
    'Grade 11 higher expectations only': '仅高二家庭预期更高',
    'Post low': '政策后 · 参与率低',
    'Pre low': '政策前 · 参与率低',
    'Pre middle': '政策前 · 参与率中等',
    'Post high': '政策后 · 参与率高',
    'Pre high': '政策前 · 参与率高',
    'Part price low': '非全日制收费较低',
    'Part price high': '非全日制收费较高',
    'Larger group quality penalty': '大班质量打折',
    'Higher hours': '课时更多',
    'Access low': '补习机构较少',
    'Access high': '补习机构较多',
    'Boarder term window grows from one to three hours': '住校生学期内可用时间从 1 小时增至 3 小时',
    'Rank-linked senior boarding': '高二住校名额按排名分配',
    'Ses reverse': '家庭越富越不愿补习',
    'Ses neutral': '家庭财富不直接影响意愿',
    'Ses stronger': '家庭财富更强烈地推高意愿',
    'Budget 10': '补习预算为收入的 10%',
    'Budget 40': '补习预算为收入的 40%',
    'Budget 80': '补习预算为收入的 80%',
    'Full-time group 120k': '全日制小班年费 12 万元',
    'Full-time group 160k': '全日制小班年费 16 万元',
    'Premium quality high': '高端补习质量更高',
    'Premium 10 months budget80': '高端一对一按 10 个月计价 · 预算 80%',
    'Premium 1600k budget80': '高端一对一年费 160 万元 · 预算 80%',
    'Premium quality budget80': '高端补习质量更高 · 预算 80%',
    'Decay 10': '初三提分消退 10%',
    'Decay 80': '初三提分消退 80%',
    'None decay 10': '无补习对照 · 消退 10%',
    'None decay 80': '无补习对照 · 消退 80%',
    'Stylized school design': '简化的学校设计',
    '216-campus design': '216 个校区的设计',
    'Additional skill weight 0': '额外能力权重 0',
    'Additional skill weight 0.125': '额外能力权重 0.125',
    'Additional skill weight 0.25': '额外能力权重 0.25',
    'Additional skill weight 0.375': '额外能力权重 0.375',
    'Additional skill weight 0.5': '额外能力权重 0.5',
    'Public academic': '公办普通高中',
    'Private academic': '民办普通高中',
    'Modeled exit': '模型中的退出',
    'Vocational': '职业教育',
    'Original lower effect': '原始模型 · 较低效果',
    'Original strong effect': '原始模型 · 较强效果'
  },
  /* Captions that data.json stores in English; digits are carried over unchanged. */
  caption(s) {
    const rules = [
      [/^Saved mechanism reference\.$/, () => '已保存的机制对照基准。'],
      [/^Median paired change for poorer pupils: ([+-]?)([\d.]+) percentage points\.$/, (m) => `较贫困学生的配对变化中位数：${m[1] === '-' ? '−' : m[1]}${m[2]} 个百分点。`],
      [/^Paired change for poorer local pupils in the top ability tenth\. Both arms use the same (\d+)% aggregate cut in expected early take-up\.$/, (m) => `能力最高十分之一的较贫困本地学生的配对变化。两组都使早期补习参与率的整体预期降幅为 ${m[1]}%。`],
      [/^Poorer local-hukou pupils in the top talent tenth, approximately ([\d,]+) per cohort\. Rank changes are calculated with school and track placements fixed\.$/, (m) => `起始能力最高十分之一的较贫困本地户籍学生，每个队列约 ${m[1]} 人。排位变化是在学校和分流去向固定不变的前提下计算的。`],
      [/^Mean group sizes per seed in chart order: ([\d, ]+)\. Household cap (\d+)% of annual income\. Common gain ([\d.]+) SD\. Public signal ([\d.]+) SD\. Part-time price ([\d.]+)× reference\. Usable boarding term window (\d+) h\.$/,
        (m) => `各随机种子的平均人数（按图中顺序）：${m[1].replace(/,\s+/g, '、')}。家庭补习开支上限为年收入的 ${m[2]}%。统一提分 ${m[3]} 个标准差，公众预期 ${m[4]} 个标准差。非全日制收费为参照价的 ${m[5]} 倍。住校生学期内可用的补习时间为 ${m[6]} 小时。`],
      [/^Counts per ([\d,]+)-pupil cohort\. Offer counts include only academic pupils whose synthetic annual budget covered premium tuition\.$/, (m) => `每个 ${m[1]} 人队列中的人数。可负担的邀约数只统计模拟年度预算能够支付高端学费的学术方向学生。`],
      [/^Multiple institutional and school inputs differ\. Campus plans and bed counts are provisional, and (\d+) school cutoffs were imputed\.$/, (m) => `制度与学校层面的多项输入都不相同。校区招生计划和床位数是暂定的，其中 ${m[1]} 个学校分数线是估算补齐的。`],
      [/^The principal design uses zero extra weight\. Here pupils selected for high measured inputs gain as those same inputs receive more weight\.$/, () => '主设计中额外能力的权重为零。此处，随着这项能力的权重提高，凭这些可测投入入选的学生获益更多。'],
      [/^Denominator is pupils without local hukou in the simulated cohort\. Separate medians across settings can sum to a number other than (\d+)\.?$/, (m) => `分母是模拟队列中没有本地户籍的学生。各路径在各设定中的中位数分别计算，相加后不一定等于 ${m[1]}。`],
      [/^Tutoring-only score contribution\. Wealth, ability and placement definitions follow the original rank-band experiment\.$/, () => '只计入补习带来的分数。财富、能力和名额分配的定义沿用原始的排位档次实验。']
    ];
    for (const [re, fn] of rules) { const m = s.match(re); if (m) return fn(m); }
    return null;
  }
});

Object.assign(window.GZ_I18N.en.dials, {
  copyLink: 'Copy link to this scenario',
  copied: 'Link copied. Anyone who opens it sees your dial settings.',
  copyPrompt: 'Copy this link:'
});
Object.assign(window.GZ_I18N.zh.dials, {
  copyLink: '复制本情景的链接',
  copied: '链接已复制。打开它的人会看到你设置的旋钮。',
  copyPrompt: '请复制此链接：'
});
