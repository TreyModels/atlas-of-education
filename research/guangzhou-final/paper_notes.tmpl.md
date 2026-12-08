## Notes

[^bray1999-pages]: Page numbers are read from the 1999 UNESCO-IIEP edition held in the project's full-text corpus. The studies reviewed there are Polydorides (1986) for Greece, Sawada and Kobayashi (1986) for Japan, and Fergany (1994) for Egypt, as cited by Bray.

[^2010]: This is my recollection of a conversation, reported because it shaped the question this article asks. It is not evidence about any person or programme, and the speaker is not identified.

[^new-refs]: Four references are new in this draft and have not yet been through the two-reviewer citation audit described in Section 4.3: Stevenson and Baker (1992), Bourdieu (1986) and Latour (2005), whose bibliographic details were checked but whose full texts are not in the project's corpus, and Kang and Park (n.d.), whose full text is. Baker et al. (2001), Bray (2017), Ryu and Kang (2013) and Zhang and Bray (2018) were read in full text from the corpus; their bibliographic details were checked against publisher or repository records.

[^kg-share]: By institutions rather than children, 316 of Guangzhou's 2,161 kindergartens (14.6%) were non-inclusive in 2025 (same source). The model uses the share of children. A figure of 23% for fee-charging kindergartens circulated in earlier project notes; no source for it was found, and it is not used.

[^foreign-teachers]: This rests on an informant estimate, not a published count: of the roughly fifty foreign teachers employed by the language-education company I work with, an estimated 80–90% teach in kindergartens. I found no published figure for Guangzhou.

[^kg-persistence]: The model's range for a kindergarten advantage still present at 15 (0–0.10 SD) is therefore an open guess bounded by these two studies, not an estimate. I found no study that follows Chinese preschool cohorts to age 15.

[^xuequfang]: Families also buy homes in particular catchments to reach particular junior schools, and through them particular quota places. The model holds neighbourhoods fixed and does not represent this market; I found no Guangzhou estimate of how much of the quota system's benefit residential sorting captures.

[^wei-samples]: Wei (2026) reports two series that should not be mixed. The abstract, on the full analysis sample, gives academic tutoring participation of 38.1% in 2017 and 20.1% in 2025; table 2, on an effective sample, gives 37.0% and 17.9%, with a low of 14.4% in 2023. This article quotes the abstract for 2017 and 2025 and table 2 for 2023, the only year the abstract does not report. Wei (2024, table 8) gives 38.0% for 2017 on its full sample, consistent with the first series. Wei (2026) is a research brief without a DOI; the copy used is held by the author.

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

[^ai]: DeepSeek, working through an agent harness, was particularly effective at finding Guangzhou and Guangdong policy documents and statistical releases; Gemini and ChatGPT also searched. Claude and ChatGPT/Codex translated stated assumptions into Python; the model is one function of about 280 lines. Cross-review between systems caught real errors, including a boarding flag applied to the wrong pupils and two bonuses measured in the wrong units; each was corrected and its effect reported in the project record. No survey microdata were given to any AI system.

[^verification]: In December 2026 every number in the draft was checked against the saved output files by two independent reviewers, and every reference was checked for its bibliographic details and for whether the cited passage supports the sentence that cites it. Corrections are recorded in the audit file listed in Appendix C. Items confirmed only from secondary copies are marked in these notes. Numbers that entered with the unified run in Appendix C are written into the text by a script from the saved files, and a token log records each one.

[^audit]: The audits found transcription and labelling errors in earlier drafts, which have been corrected; the audit file lists them. Filling numbers into the text by script removes that source of error for the numbers it covers.

[^income]: The median household income of ¥163,000 is my derivation, not a published figure: an estimated 2026 per-capita mean of about ¥84,356 (from the 2025 communiqué and official growth for the first three quarters of 2026), a lognormal spread of about 0.53, and 2.22 persons per household. Families with a 15-year-old are not the average household, and non-hukou families are probably poorer than the survey suggests because many rent. Income enters the model only through affordability rules (private places, full-time preparation, one-to-one tutoring).

[^elite]: "Elite" here means the provincial- and city-run senior highs, which held 14,260 places in 2026, 14.0% of the plan and 9.5% of candidates. The broader category of "model" (示范性) schools holds about 54% of the plan and is not what the model means.

[^home-fade]: `HOME_FADE_RATIO` is drawn from 0 to 1, so in the main results the home advantage fades at most as fast as school advantages. For boarders that reasoning is weak, and Section 6.5 tests the alternative. I found no study that measures separately how fast home and school advantages fade in Chinese adolescence.

[^u-shape]: The four-to-one ratio between the tails and the middle is a design choice based on informant reports of tutoring for both pushing ahead and catching up. I found no Chinese study that measures senior-high tutoring demand by a pupil's rank within their school.

[^peers]: The share of each school in the top band (one-eighth) is an open guess. The model has no peer effect that depends on the average ability of classmates.

[^pisa]: Read from the full text of OECD (2019, table II.1, p. 17). The figure is for reading, for Beijing-Shanghai-Jiangsu-Zhejiang rather than Guangzhou, and for the PISA index of economic, social and cultural status rather than wealth; the fit window (8–17%) is wide for these reasons.

[^nonhukou]: The non-local share is swept from 10% to 40%, although the official 2026 figure is 21.2%. Keeping only kept settings with a share of 16–26% changes nothing material: {{FN/nonhukou_16_26/n|i}} settings, able poorer and richer pupils at {{FN/nonhukou_16_26/poor40/median|p1}}% and {{FN/nonhukou_16_26/rich40/median|p1}}%, S = {{FN/nonhukou_16_26/S/median|f2}}, S\* = {{FN/nonhukou_16_26/Sstar/median|f2}}. Adding the US fade-out anchor (`DECAY` of at least 0.67) leaves {{FN/nonhukou_16_26_decay_ge_0.67/n|i}} settings, in which S falls to {{FN/nonhukou_16_26_decay_ge_0.67/S/median|f2}} and richer pupils are ahead at equal score in only {{FN/nonhukou_16_26_decay_ge_0.67/share_S_gt1|p0}}%, while S\* stays above 1 in all of them.

[^no-comp-lit]: I searched for evidence that something after 15 works in favour of poorer pupils in China—greater effort or motivation among low-income pupils who reach the same score, or targeted support from teachers and schools—and found no study that gives a size. The only such channel with an estimate is the delayed boarding gain from a French lottery (Behaghel et al., 2017), tested in Section 6.8.

[^design]: The main design is 20,480 settings screened to 342 by four fit targets and a local-demand screen. Every comparison in Section 6 (switching a source off, the extensions, the stress tests, the regressions, the sensitivity analysis and the cohort repeats) was run on that design with the final code; Appendix C lists the scripts and files. The project went through several earlier designs while evidence was added; they are recorded in the repository and are not used for any result here.

[^home-size]: The home contribution (`HOME`, 0–0.3 SD per SD of wealth) has no Guangzhou source. It is constrained only indirectly, through the fit to the PISA figure, and the fit barely narrows it. It is the largest single open guess in the model.

[^luck-def]: This is a first-order definition: the selective cut-off is held at its realised value when one pupil's luck is removed.

[^decay-threshold]: The filter uses a fade of at least two-thirds, slightly looser than Jacob et al.'s "three-quarters or more". Their estimates are for teacher effects in US elementary schools over one year, not for all advantages over three years of Chinese senior high; applying them here is an assumption.

[^board-fade]: The switch sets a boarder's home fade to the larger of the home fade and the school fade. It rests on my observation of the boarding week, not on a measurement; the true rate is unknown. With the switch off, the model reproduces the main results exactly (checked on 100 settings).

[^comp-size]: The functional form, a gain that falls linearly from its full size for the poorest family to zero for the richest, was chosen for simplicity; there is no evidence on its form either.

[^selection]: A "true effect" can be known only in synthetic data; that is the point of the exercise.

[^ft]: The share in full-time preparation rests on one practitioner's estimate of "about 5%", with an unclear denominator; the model draws it from 0 to 5%. The rule that a family can pay ¥140,000 a year only if it is no more than half its income is a design choice.

[^hurun]: Hurun's count is its own estimate, not an official statistic, and it covers Guangdong, not Guangzhou.

[^behaghel]: The French study's gains came mostly from stronger students and appeared after two years; the model's version applies the delayed gain to able poorer boarders, and transferring it to Guangzhou is an assumption.

[^jiang]: A Rasch person reliability measures internal consistency within one sitting, not agreement between two sittings, so it is only a rough guide to examination-day luck. The model's range for luck (0.25–0.5 SD) is an open guess informed by it.

[^teach-sd]: No single study gives this range. US studies (Nye, Konstantopoulos & Hedges, 2004; Rivkin, Hanushek & Kain, 2005) motivate it; Chinese value-added estimates of 0.15–0.25 SD appear in secondary notes that I have not traced to primary sources.

---

