'use strict';

window.GZ_I18N = {
  en: {
    htmlLang: 'en',
    pageTitle: 'Guangzhou Education Explorer · James W. Menefee III · Atlas of Education',
    brandTitle: 'Atlas of Education',
    githubRepo: 'Explorer source on GitHub',
    modeStory: "Guided story (9 short steps)",
    modeExplorer: 'Full Explorer & 140 Assumptions',
    skipToExplorer: 'Skip → Full Explorer',
    backToStory: "← Guided story",
    kicker: "A SIMULATION STUDY OF FAIRNESS IN SCHOOL ADMISSIONS · REVISION 2.1 DRAFT",
    heroTitle: "Is Guangzhou’s school system fair to talented children from poorer families?",
    heroLead: "I teach at a public high school in Guangzhou. My students board and are at school all day. When I asked about weekend tutoring, they said no. So I asked a bigger question: does the system find talented children, whatever their family, and lift them to where they belong? Is everyone, including my own students, getting a fair shot?",
    researchersSummary: "For researchers: working paper, code and data",
    storyHint: "New here? The guided story below has nine short steps. Each one explains an idea before it shows a number.",
    heroMethod: "We cannot follow real pupils from the high-school entrance exam to the university entrance exam, because those records are not open to researchers. So we built an imaginary city of 40,000 pupils and ran it through Guangzhou’s 2026 admission rules. We tried 20,480 different sets of plausible assumptions, kept the 877 that match what surveys observe, and looked at what holds in all of them.",
    bylineAuthor: 'James W. Menefee III',
    bylineMeta: 'Revision 1.4 simulation baseline · companion to Revision 2.1 draft · 1 December 2026',
    badgePrecomputed: 'Results from saved simulations',
    methodsLink: 'How we ran the study',
    heroAnswer: "What we found: the system does find talent. Places go overwhelmingly by ability. But family advantage gets through on top. Among talented pupils, about 62 in 100 from poorer families reach a selective university place, against about 83 in 100 from richer families.",
    heroEvidence: "This is a model, not a measurement. It is a tool for thinking and for deciding what data to collect, not a prediction for any real pupil or school. Starting ability is a model construct, not something we can observe directly.",
    downloadPaper: 'Read the working paper (Revision 2.1 draft)',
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
        "lead": "I teach at a public high school in Guangzhou. It is roughly a top-20% school. Strong pupils can be re-banded: moved up into what are, in effect, top-10% classes.",
        "paras": [
          "My students do not look wealthy. They board, and they are at school all day. When I asked about weekend tutoring, they said no.",
          "Then I found what the researcher Mark Bray calls the “timescapes” of tutoring. The tutoring had not gone. It had moved to the holidays.",
          "Underneath is the question parents care about. Is the system fair by its own terms? Does it find talented children, whatever their family, and raise them to where they belong? Is everyone, including my own students, getting a fair shot?"
        ],
        "subNote": "The blue dot is one imaginary pupil: talented, from one of the poorest tenth of families. The fainter trails are other pupils like her. Does she end up near the top? Press replay to watch."
      },
      {
        "kind": "gates",
        "tag": "STEP 2 · HOW THE SYSTEM SORTS PUPILS",
        "title": "The road from junior school to university",
        "lead": "Seven things decide who ends up at a selective university. Here they are in plain words.",
        "subNote": "A pupil can be sorted at the high-school entrance, again inside the school, and again at the university exam. Equal chances at one stage can still hide unequal chances at another."
      },
      {
        "kind": "choice",
        "tag": "STEP 3 · WHAT DOUBLE REDUCTION IS",
        "title": "Double Reduction: tutoring moved, it did not vanish",
        "lead": "In July 2021, China’s “Double Reduction” policy sharply restricted for-profit tutoring in school subjects for pupils in grades 1 to 9, the years of compulsory schooling.",
        "paras": [
          "Senior high school, grades 10 to 12, is covered only by reference, and enforcement is looser.",
          "Tutoring did not vanish. It shifted to the holidays, to one-to-one lessons and to formats that are harder to see. This is what Mark Bray calls the timescapes of tutoring: when it happens matters as much as whether it happens (Liu & Bray 2025).",
          "A national survey found about half as many pupils tutoring after the policy, but spending fell by much less (Wei 2026)."
        ],
        "subNote": "Each dot is a share of pupils out of 100. In the simulation, boarders almost never tutor during term, because the timetable leaves them no time. Holidays are different. Try the buttons.",
        "controlLabel": "Choose a case from the saved simulation:",
        "options": [
          {
            "label": "Boarders with 1 free hour a week",
            "topic": "calendar",
            "caseId": "main",
            "pill": "Central case",
            "caption": "Fewer than 1 in 1,000 boarders tutor during term, but about 28 in 100 buy tutoring in at least one holiday. Day pupils, who have free evenings, tutor during term far more often: about 25 in 100."
          },
          {
            "label": "Boarders with 3 free hours a week",
            "topic": "calendar",
            "caseId": "board_longer_term",
            "pill": "More free time for boarders",
            "caption": "With three usable hours a week, about 25 in 100 boarders tutor during term, and about 30 in 100 do so in a holiday."
          },
          {
            "label": "Over a whole year: central case",
            "topic": "grade",
            "caseId": "main",
            "pill": "Central case",
            "caption": "Over a whole year, about 24 in 100 pupils in Grade 9 and about 30 in 100 academic-track pupils in Grade 11 tutor at some point."
          },
          {
            "label": "If parents expect tutoring to work better",
            "topic": "grade",
            "caseId": "g11_belief_only_039",
            "pill": "Higher parental expectations",
            "caption": "If parents believe tutoring helps more, about 35 in 100 Grade 11 pupils tutor, even though what tutoring really does has not changed."
          }
        ],
        "callout": "These figures come from the model’s tutoring-choice runs. They show how the school calendar shapes tutoring, not how much tutoring there is in Guangzhou.",
        "source": {
          "label": "Read the 2021 directive (Chinese)",
          "href": "https://www.mee.gov.cn/zcwj/zyygwj/202107/t20210724_849863.shtml"
        }
      },
      {
        "kind": "text",
        "tag": "STEP 4 · WHY A SIMULATION",
        "title": "Why we built an imaginary city",
        "lead": "The best evidence would follow real pupils from the zhongkao to the gaokao, with their family background. Researchers cannot get those linked records. Surveys about tutoring are also hard to run.",
        "paras": [
          "So we built a synthetic city of 40,000 imaginary pupils. Each has an ability, a family, a neighbourhood and a school. We run them through Guangzhou’s 2026 admission rules and see who reaches a selective university.",
          "Many facts are uncertain. How much does tutoring help? How fast do early advantages fade? We do not pick one guess. We run the city thousands of times, each time with different plausible values. That is all “Monte Carlo” means: repeating an experiment many times with random draws.",
          "We tried 20,480 versions of the city. We kept the 877 that match what surveys observe: tutoring take-up of about 15% to 40% of pupils, depending on the stage, and family background explaining about 12% of the differences in 15-year-olds’ scores in PISA. Then we ask what holds across all 877.",
          "Why this way? It is the best approach available here. It lets us ask what follows from each assumption, and it shows which assumptions matter most. It is a tool for thinking and for deciding what data to collect. It is not a measurement of real pupils."
        ],
        "callout": "Monte Carlo in one line: run the same imaginary city again and again with different plausible settings, and report what stays true."
      },
      {
        "kind": "text",
        "tag": "STEP 5 · WHERE THE NUMBERS COME FROM",
        "title": "What we assumed, and why",
        "lead": "Every simulation rests on assumptions. Here are the main ones, and where each comes from.",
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
            "Surveys in Guangzhou (Liu et al. 2024) and nationally (Wei 2026). We kept versions with 15% to 30% tutoring before high-school entry and 20% to 40% of academic-track pupils after it."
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
            "How many pupils board",
            "Bed counts in the 2026 school list. Beds are not boarders: an empty or shared bed still counts, so the true share may be higher or lower."
          ]
        ],
        "subNote": "The Assumptions tab lists all 140 assumptions, with the range tested and the evidence for each.",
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
        "tag": "STEP 6 · HOW WE MEASURE FAIRNESS",
        "title": "Four ways to ask: is it fair?",
        "lead": "Fairness can mean different things. We use four measures. Each starts with an everyday question.",
        "items": [
          [
            "1 · Chances for talented pupils",
            "Take pupils who start in the top tenth for ability. How many in 100 from poorer families reach a selective university place? How many from richer families? “Poorer” means the lowest 40% of local families by wealth. “Richer” means the highest 40%."
          ],
          [
            "2 · Same score, same chance?",
            "Take two pupils with the same zhongkao score, one poorer and one richer. Do they have the same chance of a selective place? Here the system is about even. The richer pupil’s chance divided by the poorer pupil’s chance is 0.94, where 1.00 means equal."
          ],
          [
            "3 · Same talent, same chance?",
            "Now take two pupils with the same score and the same starting ability. The richer pupil is about a quarter more likely to get in: the ratio is 1.26. Why the difference? At the same score, a poorer pupil has usually started with more ability, because the richer pupil’s score was lifted by help at home and in neighbourhood schools."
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
              "label": "Same entrance score",
              "value": 0.94,
              "text": "0.94"
            },
            {
              "label": "Same score and same talent",
              "value": 1.26,
              "text": "1.26"
            }
          ],
          "note": "Middle values across the 877 versions. Across versions, the first ranges from 0.76 to 1.14 and the second from 1.10 to 1.47."
        }
      },
      {
        "kind": "choice",
        "tag": "STEP 7 · WHAT WE FOUND (1 OF 2)",
        "title": "The system finds talent. Family advantage gets through.",
        "lead": "Take talented pupils: those who start in the top tenth for ability. About 62 in 100 of those from poorer families reach a selective university place. For richer families it is about 83 in 100.",
        "paras": [
          "So the system does find talent. Places go overwhelmingly by ability. On a scale where 1 means places go strictly by ability, it scores 0.94.",
          "But family advantage gets through on top. About half of the concentration of places among richer families is what talent alone would produce. The other half is family advantage. The extra-concentration index is 0.12. It would be 0 if family made no difference beyond talent."
        ],
        "subNote": "Each dot is the middle result across versions of the city. The line shows the spread: 90 in 100 versions fall inside it.",
        "controlLabel": "Compare sets of versions:",
        "options": [
          {
            "label": "All 877 versions",
            "topic": "fitted",
            "caseId": 1,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "All 877 versions that match the surveys",
            "caption": "The middle result across all 877 versions: about 62 in 100 poorer pupils and 83 in 100 richer pupils reach a selective place."
          },
          {
            "label": "Home advantage fades slowly",
            "topic": "fitted",
            "caseId": 2,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "273 versions where home advantage fades slowly",
            "caption": "When the advantage from home fades slowly, poorer pupils do a little worse: about 60 in 100, against about 83 in 100 for richer pupils."
          },
          {
            "label": "Tutoring helps strong pupils much more",
            "topic": "fitted",
            "caseId": 3,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "277 versions where tutoring helps stronger pupils much more",
            "caption": "Even when tutoring helps strong pupils much more than others, the answer barely moves: about 62 in 100 poorer pupils and 83 in 100 richer pupils."
          }
        ]
      },
      {
        "kind": "text",
        "tag": "STEP 8 · WHAT WE FOUND (2 OF 2)",
        "title": "Where the gap comes from",
        "lead": "Most of the gap forms before and at the high-school entrance stage. It comes through home and neighbourhood schooling. Tutoring accounts for only a small part.",
        "paras": [
          "We ran each version of the city again with one thing switched off. Cutting the link between family wealth and help at home closed about half of the gap: 11 points of 21. Removing the neighbourhood differences in junior-school teachers closed about 3 points.",
          "Tutoring accounts for around 8% of the gap, under 2 points. Boarding limits how much family money can add later: if every pupil lived at home, the gap would be about 1.5 points wider.",
          "What about Double Reduction? For the question asked here, whether talented poorer pupils are pushed out of selective places, a ban on tutoring before high school has no detectable effect. Its other aims, such as reducing the burden on pupils, are outside this question."
        ],
        "bars": {
          "title": "How many points of the 21-point gap does each factor account for?",
          "max": 21,
          "rows": [
            {
              "label": "Family wealth shaping help at home",
              "value": 11.0,
              "text": "11.0"
            },
            {
              "label": "Neighbourhood differences in junior-school teachers",
              "value": 3.2,
              "text": "3.2"
            },
            {
              "label": "The learning effect of tutoring",
              "value": 1.7,
              "text": "1.7"
            }
          ],
          "note": "The gap is 21.0 points: 83.0 minus 62.2. Each factor is switched off on its own, and they overlap, so they do not add up."
        }
      },
      {
        "kind": "slider",
        "tag": "STEP 9 · WHAT WE DO NOT KNOW",
        "title": "What we don’t know, and the data that would settle it",
        "lead": "The model is only as good as its assumptions. Some of them we cannot yet pin down. One matters most: how fast early advantages fade.",
        "subNote": "Slide to compare. In our earlier set of 1,024 baseline runs, when little of the early advantage fades, about 58 in 100 talented poorer pupils reach a selective place. When most of it fades, about 70 do.",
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
          "How much contact boarders really have with their families.",
          "How much tutoring actually raises test scores in China.",
          "How much the biggest tutoring buyers spend.",
          "Real boarding shares, school by school."
        ],
        "callout": "The model is built so that other tier-one cities can be modelled the same way, once their own rules and data are plugged in. It does not yet describe any city other than Guangzhou. If you have data that could help, or you think we got an assumption wrong, please get in touch or contribute.",
        "ctas": [
          {
            "label": "Get in touch or contribute",
            "action": "github"
          },
          {
            "label": "Open the full explorer",
            "action": "explorer"
          },
          {
            "label": "Check all 140 assumptions",
            "action": "assumptions"
          },
          {
            "label": "Download data, code and DOI",
            "action": "sources"
          }
        ]
      }
    ],
    opening: {"chart": "One imaginary pupil, and others like her", "axis": "From starting ability to final rank", "cohort": "One example group", "scrub": "Scrub through the replay", "caption": "The bright trail follows one imaginary pupil from her starting rank in ability (91st percentile) to her final rank in the simulation (92nd percentile). The faint trails are other talented pupils from poorer families in the same example group. The curves between the two ends are drawn for illustration."},
    gates: {"steps": [["Zhongkao (中考) · the high-school entrance exam", "Around age 15, scores and the number of places decide who enters an academic high school and who goes to vocational school."], ["Quota places for each junior school (指标到校)", "Elite high schools reserve some places for every junior school in their area. A strong pupil at a weaker school can win one of these places without beating the whole city."], ["Hukou (户口) · household registration", "Local registration opens more routes into public high schools than non-local registration does. In the model, local and non-local pupils face different rules."], ["Elite high schools", "A small number of top schools take the highest scorers. Their graduates often go on to selective universities."], ["Banded classes and re-banding", "Inside a school, pupils are placed in classes by level. Strong pupils can later be moved up a band. In a school in the city’s top fifth, re-banding can put a pupil into what is in effect a top-10% class."], ["Gaokao (高考) · the university entrance exam", "Pupils compete again, this time for university places."], ["A selective university place", "In the model, the top 10% of the cohort counts as winning one. This is a stand-in for selective universities, not a list of real ones."]], "source": "Guangzhou Education Bureau admissions guide (Chinese)", "compare": "Same city, two gates", "academic": "Entered an academic high school", "university": "Reached a selective university place", "poor": "Talented · poorer family (lowest 10% by wealth)", "midRich": "Middling ability · richest 10% by wealth", "highRich": "Talented · richest 10% by wealth", "cohortNote": "One example group of imaginary pupils. Getting into high school and getting into a selective university are different gates. Everyone shown here passes the first. Far fewer pass the second."},
    beat2CompareOptions: [{"id": "rich10_p60", "label": "Richer pupil, middling ability"}, {"id": "rich10_top10", "label": "Richer pupil, equally talented"}],
    mapTitle: 'How do two assumptions change the result?',
    mapIntro: 'The main charts change one saved case at a time. Here you can compare two assumptions across the full 1,024-setting sweep. Each square averages the saved outcomes in that pair of ranges.',
    mapRows: 'Rows',
    mapColumns: 'Columns',
    mapOutcome: 'Outcome',
    mapLimit: 'The four bands divide each input’s sampled range into equal widths. Other assumptions vary within each square, so the colors show patterns across saved runs. An empty square had no sampled settings.',
    statPoor: "of talented pupils from poorer families reach a selective university place",
    statRich: "of equally talented pupils from richer families do",
    ratioLabel: "Richer pupils’ chance ÷ poorer pupils’ chance (1.00 = equal):",
    ratioScore: "at the same entrance score: about even",
    ratioJoint: "at the same score and the same talent: about a quarter higher",
    ratioMeaning: "A ratio of 1.00 would mean equal chances. 1.26 means richer pupils are about 26% more likely to win a place, not 26 percentage points more.",
    statNote: "Talented means starting in the top tenth for ability. Poorer and richer mean the lowest and highest 40% of local families by wealth. A selective university place is the model’s top 10% of the cohort, used as a stand-in for selective universities. Figures are middle values across the 877 versions of the simulated city. Across versions, the poorer rate runs from about 52 to 73 in 100 and the richer rate from about 75 to 91.",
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
    assumpTitle: 'Assumptions, parameters & in-page tinkering',
    assumpLead: 'Inspect the default, tested range, and empirical basis for all 140 documented parameters across both models. Parameters marked Tinkerable include an inline saved-run slider so you can test how changing that assumption shifts the outcome—or flag any row with a structured critique.',
    lblSearch: 'Search parameters',
    phSearch: 'Try boarding, decay, income, hukou, or gain',
    lblGroup: 'Category',
    optAllGroups: 'All categories',
    lblModel: 'Model',
    optAllModels: 'Both models',
    lblTinkerableOnly: 'Show only parameters with saved interactive comparisons',
    assumpCount: (shown, total) => `Showing ${shown} of ${total} documented assumptions`,
    pillTinker: 'Tinkerable',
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
    challengeTitle: (id) => `Challenge parameter: ${id}`,
    phSuggested: (val) => `Suggested value or range (current: ${val})`,
    phNote: 'Empirical source, Guangzhou context, or rationale for adjustment...',
    btnCopyNote: 'Copy structured note for Dr. Trey Menefee',
    noteCopied: 'Copied structured note to clipboard.',
    permalink: 'Permalink',
    srcTitle: 'Sources, citation & data provenance',
    srcLead: 'The principal admissions experiment spans 1,024 parameter settings with 40,000 synthetic pupils each (40.96M student-runs). The revised tutoring-choice experiment spans 40 settings plus 2 legacy benchmarks across 8 paired 40,000-pupil cohorts (seeds 2201–2208).',
    citeHeading: 'Cite this working paper & collection',
    citeDoiLabel: 'Collection DOI:',
    btnCopyApa: 'Copy APA citation',
    btnCopyBib: 'Copy BibTeX',
    apaCopied: 'APA citation copied.',
    bibCopied: 'BibTeX copied.',
    dlHeading: 'Download verified data snapshots',
    dlData: 'All 16 topics & saved cases',
    dlAssump: 'Full 140-parameter register',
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
      all: 'All questions (16)',
      core: 'Access & Equity',
      mech: 'Mechanisms & Restrictions',
      choice: 'Tutoring Choice & Timescapes',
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
    modeStory: "故事导览（9个简短步骤）",
    modeExplorer: '完整数据浏览器与140项假设',
    skipToExplorer: '跳过导览 → 完整浏览器',
    backToStory: "← 返回故事导览",
    kicker: "关于招生公平的模拟研究 · 修订版 2.1 草稿",
    heroTitle: "广州的教育体系，对家庭较贫困的优秀孩子公平吗？",
    heroLead: "我在广州一所公办高中任教。我的学生住校，一整天都在学校。我问起周末补习，他们说没有。于是我想问一个更大的问题：这套体系能不能发现有天赋的孩子，不论家庭出身，并把他们托举到应有的位置？包括我自己的学生在内，每个孩子都得到公平的机会了吗？",
    researchersSummary: "研究者专区：工作论文、代码与数据",
    storyHint: "初次来访？下面的导览共九个简短步骤，每一步先把一个概念讲清楚，再给出数字。",
    heroMethod: "我们无法追踪真实学生从中考一路走到高考，因为这类衔接起来的记录并不向研究者开放。所以我们造了一座假想的城市：4 万名虚拟学生，按广州 2026 年的招生规则走一遍。我们尝试了 20,480 组不同的合理假设，只保留与调查观察相符的 877 组，再看哪些结论在所有这些版本里都成立。",
    bylineAuthor: 'James W. Menefee III',
    bylineMeta: '修订版 1.4 模拟基线 · 修订版 2.1 草稿交互伴侣 · 2026年12月1日',
    badgePrecomputed: '展示已保存的模拟结果',
    methodsLink: '研究方法',
    heroAnswer: "我们的发现：这套体系确实能发现人才，名额绝大部分按能力分配。但在能力之外，家庭优势仍然起作用。在起点能力很高的学生中，家庭较贫困的每 100 人约有 62 人获得重点大学名额，家庭较富裕的约有 83 人。",
    heroEvidence: "这是模型，不是实测。它是帮助我们思考、并判断该去收集哪些数据的工具，不是对任何真实学生或学校的预测。起始能力是模型里的构造，我们无法直接观察。",
    downloadPaper: '阅读工作论文（修订版 2.1 草稿，英文）',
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
        "lead": "我在广州一所公办高中任教，大致是全市前 20% 的学校。成绩突出的学生可以通过重新分班升入实际上相当于前 10% 的班级。",
        "paras": [
          "我的学生看上去并不富裕。他们住校，一整天都在学校。我问起周末补习，他们说没有。",
          "后来我读到研究者 Mark Bray 所说的补习“时间景观”：补习并没有消失，只是转移到了假期。",
          "更深一层，是家长最关心的问题：这套体系按它自己的标准公平吗？它能不能发现有天赋的孩子，不论家庭出身，并把他们托举到应有的位置？包括我自己的学生在内，每个孩子都得到公平的机会了吗？"
        ],
        "subNote": "蓝点是一名虚拟学生：能力出众，家庭财富在最低的十分之一。较淡的轨迹是和她相似的其他学生。她最终能留在靠前的位置吗？点“重播结果”看看。"
      },
      {
        "kind": "gates",
        "tag": "第 2 步 · 体系如何给学生分流",
        "title": "从初中到大学的这条路",
        "lead": "七个环节决定谁最终进入重点大学。先用大白话讲清楚。",
        "subNote": "学生会在中考入学时被分流一次，进入学校后再分一次，到高考时又分一次。某一个环节机会均等，并不代表其他环节也均等。"
      },
      {
        "kind": "choice",
        "tag": "第 3 步 · 什么是“双减”",
        "title": "“双减”：补习转移了，没有消失",
        "lead": "2021 年 7 月，“双减”政策大幅限制面向义务教育阶段（1 至 9 年级）学生的营利性学科类校外培训。",
        "paras": [
          "高中阶段（10 至 12 年级）只是参照管理，执行也较宽松。",
          "补习并没有消失。它转到了假期、一对一辅导，以及更难被看见的形式。这就是 Mark Bray 所说的补习“时间景观”：补习发生在什么时候，与补不补同样重要（Liu 和 Bray，2025）。",
          "一项全国调查发现，政策出台后参加补习的学生约减少了一半，但花费的下降幅度小得多（Wei，2026）。"
        ],
        "subNote": "每个点表示每 100 名学生中的人数。在模拟中，住校生学期内几乎不补习，因为日程里没有空档；假期则不同。试试下面的按钮。",
        "controlLabel": "选择一个已保存的模拟情境：",
        "options": [
          {
            "label": "住校生每周有 1 小时空余",
            "topic": "calendar",
            "caseId": "main",
            "pill": "基准情境",
            "caption": "住校生在学期内补习的不到千分之一，但约有 28% 至少在一个假期购买补习。走读生晚上有空，学期内补习的比例高得多：约 25%。"
          },
          {
            "label": "住校生每周有 3 小时空余",
            "topic": "calendar",
            "caseId": "board_longer_term",
            "pill": "住校生空余时间更多",
            "caption": "每周有 3 小时可用时间时，约 25% 的住校生在学期内补习，约 30% 在假期补习。"
          },
          {
            "label": "全年来看：基准情境",
            "topic": "grade",
            "caseId": "main",
            "pill": "基准情境",
            "caption": "全年来看，初三约 24% 的学生、高二学术方向约 30% 的学生在某个时段参加补习。"
          },
          {
            "label": "如果家长认为补习更有效",
            "topic": "grade",
            "caseId": "g11_belief_only_039",
            "pill": "家长预期更高",
            "caption": "如果家长相信补习更有用，高二约 35% 的学生会补习，尽管补习的真实效果并没有改变。"
          }
        ],
        "callout": "这些数字来自模型中的补习选择模拟。它们说明校历如何影响补习，而不是广州实际有多少人补习。",
        "source": {
          "label": "阅读 2021 年政策原文",
          "href": "https://www.mee.gov.cn/zcwj/zyygwj/202107/t20210724_849863.shtml"
        }
      },
      {
        "kind": "text",
        "tag": "第 4 步 · 为什么要模拟",
        "title": "为什么我们造了一座假想的城市",
        "lead": "最好的证据，是追踪真实学生从中考到高考，并带上他们的家庭背景。研究者拿不到这样衔接起来的记录，补习的调查也很难做。",
        "paras": [
          "所以我们造了一座合成城市：4 万名虚拟学生，每人有能力、家庭、社区和学校。我们让他们按广州 2026 年的招生规则走一遍，看谁能进入重点大学。",
          "很多事实并不确定：补习到底能提多少分？早期优势消退得有多快？我们不去猜一个答案，而是把这座城市运行成千上万次，每次用不同的合理取值。这就是“蒙特卡洛”的全部含义：用随机抽取的取值，把一个实验重复很多次。",
          "我们尝试了 20,480 个版本的城市，只保留其中 877 个与调查观察相符的版本：按阶段不同，补习参与率在 15% 至 40% 之间；家庭背景约解释 15 岁学生 PISA 成绩差异的 12%。然后再看，哪些结论在这 877 个版本里都成立。",
          "为什么这样做？因为在目前条件下，这是最好的办法。它让我们能问：每一个假设会带来什么结果？哪些假设最关键？它是帮助思考、帮助决定该收集哪些数据的工具，不是对真实学生的测量。"
        ],
        "callout": "一句话讲蒙特卡洛：把同一座假想城市，用不同的合理设定反复运行，然后报告始终成立的结论。"
      },
      {
        "kind": "text",
        "tag": "第 5 步 · 数字从哪里来",
        "title": "我们做了哪些假设，依据是什么",
        "lead": "每一个模拟都建立在假设之上。下面是主要的假设，以及各自的来源。",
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
            "广州调查（Liu 等，2024）和全国调查（Wei，2026）。我们保留的版本是：进入高中前 15% 至 30% 的学生补习，入学后学术方向学生中 20% 至 40% 补习。"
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
            "多少学生住校",
            "来自 2026 年学校名单的床位数。床位不等于住校生：空床或共用的床也计入，所以真实比例可能更高，也可能更低。"
          ]
        ],
        "subNote": "“假设清单”页列出全部 140 项假设，以及各自测试的范围和依据。",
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
        "tag": "第 6 步 · 如何衡量公平",
        "title": "四种方式回答：公平吗？",
        "lead": "“公平”可以有不同含义。我们用四种衡量方式，每一种都先从一个日常的问题说起。",
        "items": [
          [
            "1 · 优秀学生的机会",
            "取起始能力排在前十分之一的学生。家庭较贫困的每 100 人中有多少人获得重点大学名额？家庭较富裕的又有多少？“较贫困”指本地家庭财富最低的 40%，“较富裕”指最高的 40%。"
          ],
          [
            "2 · 分数相同，机会相同吗？",
            "取两个中考分数相同的学生，一个较贫困，一个较富裕。他们获得重点大学名额的机会一样吗？在这里，体系基本持平：富裕学生的机会除以贫困学生的机会是 0.94，1.00 表示完全相同。"
          ],
          [
            "3 · 能力相同，机会相同吗？",
            "再取两个分数和起始能力都相同的学生。富裕学生被录取的可能性高约四分之一：比值为 1.26。为什么会不同？因为分数相同时，贫困学生通常起点能力更高，而富裕学生的分数是靠家里和所在片区学校的助力抬上去的。"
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
              "label": "中考分数相同",
              "value": 0.94,
              "text": "0.94"
            },
            {
              "label": "分数和能力都相同",
              "value": 1.26,
              "text": "1.26"
            }
          ],
          "note": "877 个版本的中间值。在不同版本之间，前者在 0.76 至 1.14 之间，后者在 1.10 至 1.47 之间。"
        }
      },
      {
        "kind": "choice",
        "tag": "第 7 步 · 我们的发现（1/2）",
        "title": "体系能发现人才，但家庭优势仍会渗入",
        "lead": "取能力出众的学生，也就是起始能力排在前十分之一的人。其中家庭较贫困的每 100 人约有 62 人获得重点大学名额，家庭较富裕的约有 83 人。",
        "paras": [
          "所以，体系确实能发现人才，名额绝大部分按能力分配。在“1 表示名额严格按能力分配”的尺度上，它得到 0.94。",
          "但在此之上，家庭优势仍然渗入。名额向富裕家庭集中的程度中，约一半是单凭能力就会产生的，另一半是家庭优势。“额外集中指数”为 0.12；如果家庭在能力之外毫无影响，它就是 0。"
        ],
        "subNote": "每个点是各版本城市的中间结果，横线表示离散程度：100 个版本中有 90 个落在线内。",
        "controlLabel": "比较不同组别的版本：",
        "options": [
          {
            "label": "全部 877 个版本",
            "topic": "fitted",
            "caseId": 1,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "与调查相符的全部 877 个版本",
            "caption": "877 个版本的中间结果：较贫困学生每 100 人约 62 人、较富裕学生约 83 人获得重点大学名额。"
          },
          {
            "label": "家庭优势消退较慢",
            "topic": "fitted",
            "caseId": 2,
            "metric": "Share reaching a selective university place (%)",
            "interval": "Dot: middle result. Line: the range holding 90 in 100 versions.",
            "pill": "273 个家庭优势消退较慢的版本",
            "caption": "家庭优势消退较慢时，较贫困学生的结果略差：约 60%，较富裕学生约 83%。"
          },
          {
            "label": "补习对强者帮助大得多",
            "topic": "fitted",
            "caseId": 3,
            "metric": "进入重点大学名额的学生比例（%）",
            "interval": "圆点：中间结果。横线：100 个版本中 90 个所在的范围。",
            "pill": "277 个补习对较强学生帮助大得多的版本",
            "caption": "即使补习对较强学生的帮助远大于其他人，结果也几乎不变：较贫困学生约 62%，较富裕学生约 83%。"
          }
        ]
      },
      {
        "kind": "text",
        "tag": "第 8 步 · 我们的发现（2/2）",
        "title": "差距从哪里来",
        "lead": "差距大部分形成于中考之前和中考入学阶段，来自家庭和所在片区的学校教育，补习只占很小一部分。",
        "paras": [
          "我们把每个版本的城市重新运行一遍，每次关掉一个因素。切断家庭财富与家庭助力之间的联系，差距缩小约一半：21 个百分点中的 11 个。去掉初中师资的片区差异，差距缩小约 3 个百分点。",
          "补习约占差距的 8%，不到 2 个百分点。住校限制了家庭财力在之后还能增加多少：如果所有学生都走读，差距会再大约 1.5 个百分点。",
          "那么“双减”呢？就本研究提出的问题，即优秀的贫困学生是否被挤出重点大学名额而言，限制中考前补习没有可检测到的影响。“双减”的其他目标，例如减轻学生负担，不在这个问题的范围之内。"
        ],
        "bars": {
          "title": "这 21 个百分点的差距，每个因素各占多少？",
          "max": 21,
          "rows": [
            {
              "label": "家庭财富塑造的家庭助力",
              "value": 11.0,
              "text": "11.0"
            },
            {
              "label": "初中师资的片区差异",
              "value": 3.2,
              "text": "3.2"
            },
            {
              "label": "补习带来的学习效果",
              "value": 1.7,
              "text": "1.7"
            }
          ],
          "note": "差距为 21.0 个百分点：83.0 减去 62.2。每个因素都是单独关掉的，彼此有重叠，所以相加不等于总差距。"
        }
      },
      {
        "kind": "slider",
        "tag": "第 9 步 · 我们不知道什么",
        "title": "我们不知道的，以及能解开疑问的数据",
        "lead": "模型的可靠程度取决于它的假设。有些假设我们目前还无法确定。其中最关键的一个是：早期优势消退得有多快。",
        "subNote": "拖动比较。在我们早先的 1,024 次基准模拟中，早期优势消退很少时，能力出众的贫困学生每 100 人约有 58 人获得重点大学名额；消退大半时，约有 70 人。",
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
          "住校生与家人之间到底有多少联系。",
          "补习在中国到底能把成绩提高多少。",
          "补习花费最高的那批家庭到底花了多少。",
          "各所学校真实的住校比例。"
        ],
        "callout": "这个模型的设计，使其他一线城市在填入各自的规则和数据后，也能用同样的方法建模。目前它只描述广州，并不描述其他城市。如果你手里有可能帮上忙的数据，或者认为我们的某个假设有误，欢迎联系我们或参与贡献。",
        "ctas": [
          {
            "label": "联系我们或参与贡献",
            "action": "github"
          },
          {
            "label": "打开完整浏览器",
            "action": "explorer"
          },
          {
            "label": "查看全部 140 项假设",
            "action": "assumptions"
          },
          {
            "label": "下载数据、代码与 DOI",
            "action": "sources"
          }
        ]
      }
    ],
    opening: {"chart": "一名虚拟学生，和与她相似的同学", "axis": "从起始能力到最终排名", "cohort": "一组示例学生", "scrub": "拖动查看回放", "caption": "亮蓝色曲线连接这名虚拟学生在能力上的起始排名（第 91 百分位）和她在模拟中的最终排名（第 92 百分位）。浅蓝色是同一示例组中，其他家庭较贫困的优秀学生。曲线中间部分仅用于示意。"},
    gates: {"steps": [["中考 · 高中阶段学校招生考试", "15 岁左右，分数和学位数量决定谁进入普通高中、谁进入职业学校。"], ["指标到校 · 分配给每所初中的名额", "优质高中会给辖区内每所初中留出一部分名额。薄弱学校里的优秀学生，不必在全市范围内竞争，也有机会拿到这样的名额。"], ["户口 · 户籍规则", "本地户籍比非本地户籍有更多进入公办高中的途径。在模型里，本地和非本地学生适用不同的规则。"], ["重点高中", "少数顶尖学校录取分数最高的学生，它们的毕业生往往升入重点大学。"], ["分层班级与重新分班", "学校内部按水平把学生分到不同的班。成绩突出的学生之后可以升入更高层级的班。在全市前 20% 的学校，重新分班可以让学生进入实际上相当于前 10% 的班级。"], ["高考 · 大学入学考试", "学生再次竞争，这一次争的是大学名额。"], ["重点大学名额", "在模型里，同龄人最终排名前 10% 视为获得名额。这只是重点大学的替代指标，不是真实大学名单。"]], "source": "广州市教育局招生指南", "compare": "同一座城市，两道关口", "academic": "进入普通高中", "university": "获得重点大学名额", "poor": "能力出众 · 家庭较贫困（财富最低 10%）", "midRich": "能力中等 · 财富最高 10%", "highRich": "能力出众 · 财富最高 10%", "cohortNote": "这是一组虚拟学生的例子。进入高中和进入重点大学是两道不同的关口：这里展示的学生都通过了第一道，通过第二道的要少得多。"},
    beat2CompareOptions: [{"id": "rich10_p60", "label": "较富裕 · 能力中等"}, {"id": "rich10_top10", "label": "较富裕 · 同样优秀"}],
    mapTitle: '两个假设如何共同影响结果？',
    mapIntro: '主图一次切换一个已保存场景。这里可以在全部 1,024 组设定中同时比较两个假设。每个方格显示落入两个区间的模拟结果平均值。',
    mapRows: '行变量',
    mapColumns: '列变量',
    mapOutcome: '结果指标',
    mapLimit: '每个输入的取样范围分成四个等宽区间。方格内的其他假设也有变化，颜色展示已保存结果的分布规律。空白表示该组合没有取样。',
    statPoor: "起点能力很高、家庭较贫困的学生获得重点大学名额",
    statRich: "同样优秀、家庭较富裕的学生获得重点大学名额",
    ratioLabel: "富裕家庭学生的机会 ÷ 贫困家庭学生的机会（1.00 表示相同）：",
    ratioScore: "中考分数相同：基本持平",
    ratioJoint: "分数和能力都相同：高出约四分之一",
    ratioMeaning: "比值 1.00 表示机会相同。1.26 表示富裕家庭的学生获得名额的可能性高约 26%，不是高 26 个百分点。",
    statNote: "“起点能力很高”指起始能力排在前十分之一。“较贫困”和“较富裕”分别指本地家庭财富最低和最高的 40%。重点大学名额指模型中同龄人最终排名的前 10%，用来代替重点大学。数字是 877 个模拟城市版本的中间值；在不同版本之间，较贫困组的比例约为每 100 人 52 至 73 人，较富裕组约为 75 至 91 人。",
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
    assumpTitle: '全部 140 项模型假设、参数与页内调试',
    assumpLead: '查看两套模型中每项参数的默认值、测试区间与经验依据。标注「可交互调试」的参数内置预计算滑块，可直接观察调整该假设后结果如何变化；您也可对任意一条假设填写修正建议并一键复制结构化反馈。',
    lblSearch: '搜索参数或关键词',
    phSearch: '如：寄宿 (boarding)、住校、消退 (decay)、收入 (income)、户籍 (hukou)',
    lblGroup: '参数类别',
    optAllGroups: '全部类别',
    lblModel: '所属模型',
    optAllModels: '全部模型',
    lblTinkerableOnly: '仅显示支持页内对比调试的参数',
    assumpCount: (shown, total) => `当前显示 ${shown} / ${total} 项已记录假设`,
    pillTinker: '可交互调试',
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
    challengeTitle: (id) => `针对参数提出建议：${id}`,
    phSuggested: (val) => `建议值或合理区间（当前默认：${val}）`,
    phNote: '请填写实证文献、广州一线经验或调整理由……',
    btnCopyNote: '复制结构化反馈发给 Dr. Trey Menefee',
    noteCopied: '已复制结构化反馈到剪贴板。',
    permalink: '固定链接',
    srcTitle: '文献锚点、引用格式与数据溯源',
    srcLead: '主升学模型涵盖 1,024 组参数设定（每组 40,000 人 = 4,096 万学生次）；修订后的补习选择模型涵盖 40 组设定与 2 个旧版基准，共 8 组配对样本（种子 2201–2208）。',
    citeHeading: '引用本工作论文与数据集',
    citeDoiLabel: '数据集 DOI：',
    btnCopyApa: '复制 APA 引文',
    btnCopyBib: '复制 BibTeX',
    apaCopied: 'APA 引文已复制。',
    bibCopied: 'BibTeX 已复制。',
    dlHeading: '下载已校验的数据快照',
    dlData: '全部 16 个主题与已保存情境数据',
    dlAssump: '完整 140 项假设与参数清单',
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
      all: '全部研究问题 (16)',
      core: '升学机会与公平性',
      mech: '作用机制与补习限制',
      choice: '补习选择与时间景观',
      sens: '制度与能力敏感性'
    },
    models: {
      'Original Guangzhou model': '主升学模拟模型（原始设计）',
      'Revised tutoring choice': '家庭补习选择扩展模型'
    },
    groups: {
      'Simulation design and sensitivity': '模拟设计与敏感性',
      'Population and household resources': '人口结构与家庭资源',
      'School access and hukou': '入学通道与户籍规则',
      'School learning': '校内教学与同伴投入',
      'Tutoring and household choices': '校外补习与家庭选择',
      'Alternative university routes': '多元升学通道（艺考/联考）',
      'Outcomes and comparisons': '结果指标与比较口径'
    },
    topics: {
      access: {
        label: '谁能进入重点大学通道？',
        description: '主模型显示，广州公办体系为贫困高能力本地生提供了可观的向上通道，但与富裕群体之间仍存在稳定的财富差距。',
        metric: '进入模拟重点大学通道的比例（%）',
        series: ['收入后40%本地家庭', '收入前40%本地家庭'],
        interval: '已保存参数设定下的中位数与第5–95百分位区间'
      },
      fairness: {
        label: '中考分数能反映全部公平性吗？',
        description: '当按学生已经考出的中考分数分组比较时，家庭优势显得很小；一旦前移至初始能力口径，差距立刻拉大。',
        metric: '富贫重点大学通道比率（1.0 为完全均等）',
        series: ['富贫比率'],
        interval: '已保存参数设定下的中位数与第5–95百分位区间'
      },
      fade: {
        label: '早期学习优势能持续多久？',
        description: '在早期优势消退更多的参数组中，贫困高能力学生的升学机会显著上升。',
        metric: '进入模拟重点大学通道的比例（%）',
        series: ['收入后40%本地家庭', '收入前40%本地家庭'],
        interval: '各消退区间内的中位数与第5–95百分位区间'
      },
      inputs: {
        label: '哪些投入对贫困学生影响最大？',
        description: '在150组配对反事实实验中，家庭资源与初中片区师资差异的解释力远高于基准设定下的中考前补习。',
        metric: '进入模拟重点大学通道的比例（%）',
        series: ['收入后40%本地家庭', '收入前40%本地家庭'],
        interval: '150组配对设定下的中位数与第5–95百分位区间'
      },
      restriction: {
        label: '如果限制校外补习会怎样？',
        description: '限制政策的效果高度取决于补习的真实提分幅度，以及富裕家庭是否能够通过其他渠道规避限制。',
        metric: '贫困高能力生重点大学通道率平均变化（百分点）',
        series: ['各群体均等削减', '富裕家庭基本规避'],
        interval: '已保存设定与队列下的均值'
      },
      ranks: {
        label: '谁会被挤落排位档次？（升级家庭选择模型）',
        description: '在学校与班级分配固定的前提下，扣除富裕家庭的模拟补习加分，观察贫困高能力生排位下滑的比例。',
        metric: '至少下滑一个排位档次的贫困高能力生比例（%）',
        series: ['至少下滑一档的比例'],
        interval: '8组配对队列种子的均值与最小–最大范围'
      },
      grade: {
        label: '按年级划分的年度补习参与率',
        description: '对比年度补习选择模型下的各已保存设定。每个阶段使用各自的分母，年度参与率按去重学生计算。',
        metric: '年度补习参与率（%）',
        series: ['初三（全部学生）', '高二（普通高中学术轨）'],
        interval: '8组配对队列种子的均值与最小–最大范围'
      },
      calendar: {
        label: '住校制度与补习“时间景观”',
        description: '对比住校生与走读生在学期内及寒暑假的补习参与率，观察作息窗口如何重塑校外补习的时间分布。',
        metric: '分时段补习参与率（%）',
        series: ['高二住校生（学期内）', '高二走读生（学期内）', '高二住校生（寒暑假）'],
        interval: '8组配对队列种子的均值与最小–最大范围'
      },
      wealth: {
        label: '哪些家庭在购买校外补习？',
        description: '比较本地户籍收入后40%与前40%家庭的高二年度补习参与率。',
        metric: '高二年度补习参与率（%）',
        series: ['本地收入后40%高二学生', '本地收入前40%高二学生'],
        interval: '8组配对队列种子的均值与最小–最大范围'
      },
      fulltime: {
        label: '家庭会购买全日制替代补习吗？',
        description: '合成市场中存在少量全日制小班买家，但年费120万元的高端一对一买家为零（受合成收入尾部分布与无借贷假设制约）。',
        metric: '每40,000人队列中的平均人数',
        series: ['全日制小班买家', '高端一对一买家', '预算可负担的高端邀约数'],
        interval: '8组配对队列种子的均值与最小–最大范围'
      },
      fitted: {
        label: '拟合观察到的补习参与率与成绩梯度',
        description: '重新抽取设定，只保留能复现观察到的补习参与率以及家庭财富与中考成绩梯度的设定。在拟合设定中，贫困与富裕家庭进入模拟重点大学通道的差距依然很大，补习只解释其中一小部分。',
        metric: '进入模拟重点大学通道的比例（%）',
        series: ['收入后40%本地家庭', '收入前40%本地家庭'],
        interval: '各情境内设定的中位数与第5–95百分位区间'
      },
      'boarding-home': {
        label: '高中阶段家庭支持是否仍然重要？',
        description: '主模型只让家庭资源在中考前影响学习。这些模拟让家庭投入延续到高中。多数学生住校时结果几乎不变；若所有学生都走读，较贫困群体会进一步落后。',
        metric: '进入模拟重点大学通道的比例（%）',
        series: ['收入后40%本地家庭', '收入前40%本地家庭'],
        interval: '1,024 组已保存参数设定下的中位数与第5–95百分位区间'
      },
      schools: {
        label: '引入216所真实校区清单是否改变结论？',
        description: '对比简化学校设定与基于广州216所校区招生计划的稳健性设计，贫困高能力群体的中位数结果非常接近。',
        metric: '进入模拟重点大学通道的比例（%）',
        series: ['收入后40%本地家庭', '收入前40%本地家庭'],
        interval: '已保存参数设定下的中位数与第5–95百分位区间'
      },
      skills: {
        label: '如果纳入第二项非认知能力权重会怎样？',
        description: '主模型对额外非认知能力赋予零权重；此处展示逐步提高其权重后的敏感性变化。',
        metric: '贫困本地生进入重点大学通道的比例（%）',
        series: ['认知能力前10%', '双项能力均在前10%'],
        interval: '已保存参数设定下的中位数与第5–95百分位区间'
      },
      hukou: {
        label: '非本地户籍学生的升学分流去向',
        description: '户籍名额限制影响公办普高录取，此处展示模型中非本地户籍学生在四类路径间的分布。',
        metric: '占非本地户籍学生的比例（%）',
        series: ['非本地户籍学生'],
        interval: '已保存参数设定下的中位数与第5–95百分位区间'
      },
      'ranks-legacy': {
        label: '早期简化模型排位挤出（对比基准）',
        description: '此前常被引用的“六分之一”（16.2%）来自早期简化强效压力测试；升级为家庭选择菜单后量级明显收窄。',
        metric: '至少下滑一个排位档次的贫困高能力生比例（%）',
        series: ['至少下滑一档的比例'],
        interval: '早期参数设定下的均值与第5–95百分位区间'
      }
    }
  }
};
