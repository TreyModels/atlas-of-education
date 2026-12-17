# Atlas Worlds revamp: design and launch outline

Date: 17 December 2026 · Owner: Dr. Trey Menefee · Branch `claude/site-revamp` (from `origin/main` acabc2b9)
Inputs: `_inputs/project-inventory.md` (31 projects, ranked findings, contradictions), `_inputs/url-index.md` (every live URL and inbound link; git-ignored), the essay *My Computational Turn* (6 Dec 2026) and the `atlas-small-worlds-fish` bundle (both git-ignored in `_inputs/`).

## 1. Intent

Atlas Worlds is meant to be *Wikipedia crossed with GitHub, for explanations of the social world*. Every explanation comes with executable models that anyone can download, run, dispute and improve. The case for it is in Trey's essay: talk is cheap and AI is sycophantic, but a model either runs or it doesn't. You check a social theory the way you check a proof.

Today the site doesn't say this. It is 65 entries in nine topic families, opens into slider workbenches, and gives no signal of which projects found something. Several strong findings aren't on the site at all, and some pages show results that later work superseded.

The revamp makes the site:

- **Beginner-first.** Every page answers: What's the question? Why is it a question? What do others say? What does our model show? Why does it matter?
- **Show, don't tell.** Pages lead with animation and pictures, and the text stays short. Animation is preferred over sliders, and a slider stays only when moving it reveals an important result. Results are framed as "if you assume X you get this; if you assume Y you get what we see in the real world".
- **Shareable.** Every experiment has its own stable URL that Trey can send to someone, with a proper title and link preview.
- **Reproducible.** Every experiment has a "Run it yourself" kit: download the code and data, then paste one prompt into ChatGPT, Claude, Kimi or DeepSeek to rerun and modify it.
- **Honest.** Graded effects and near-misses are shown, not made-up pass/fail bars. There is a page for what didn't work, and corrected results replace superseded ones.

## 2. Goals

1. **Home.** A newcomer gets the point in 30 seconds. The hero gives the mission in one line, with an animated motif. Then come the featured Guangzhou and Pinnacle Point, then the shelves.
2. **Shelves**, assigned from the inventory:
   - **Research with results:** Guangzhou (lead), Pinnacle Point (second), schooling and fertility, Out of Africa, fee abolition, archaeological sampling.
   - **Experimental:** Angkor, Release and Capture (folded into the Pinnacle story), credential floor, sequencing, massification, field schools, developmental jurisdiction, the fish small worlds, the biocomplexity index.
   - **Teaching:** the planning toolkit (IIEP/UIS), school-system futures, toy worlds, marriage intentions, "How models work".
   - **What didn't work:** the China youth forecast against a naive guess, Release and Capture rev16, and the fertility-policy nulls, each written up as a lesson.
3. **One project page template**, with an animated scenario comparison as its centerpiece.
4. **An About page, "Blue Lightning".** It tells the fish story (Bluey the betta, Bailei the algae eater) and the small experiments built around it. It explains why we model: sycophancy, verifiable computation, many-model thinking (Scott Page), and the invitation to contribute. The source is the essay, condensed and shown rather than pasted in.
5. **Per-experiment URLs and unlisted pages that are reachable but not listed.**
6. **Nothing breaks.** Every URL in the URL index either keeps working or redirects.

## 3. Non-goals

- Changing models or results. Pages report results that already exist in results files.
- Editing the Pinnacle Point repo or its public site.
- Deploying. Nothing reaches `main` or the live site without Trey's yes.
- Translating new pages into Chinese in phase 1. That happens in phase 2, and the English page shows a one-line note until then.

## 4. Anti-goals (a failure even if it "works")

- A number with no results file behind it, or one from a superseded run. Examples: Pinnacle P7/P8/P9/P14 as stated before the 12 Dec reruns; Guangzhou 27 Nov figures; the withdrawn 61/64.
- Overclaiming. Every claim carries one of the existing tags: `data`, `sim`, `ruled-out`, `open`, `method`.
- Walls of text. The rough rule is no more than about 120 words between visuals.
- Decorative animation that carries no information, or motion that ignores `prefers-reduced-motion`.
- Templated "AI look": purple gradients, identical card grids, emoji icons, filler copy.
- Any unlisted-page link, teaser, tag, search hit or sitemap entry on the main site.
- A broken inbound link: DOI, paper, README, Substack or another repo.

## 5. Constraints

- **Writing.** US English. No em dashes; use a spaced en dash, sparingly. Define terms on first use. Attribution is "Dr. Trey Menefee".
- **Guangzhou.** Use the circulation version: the 2026a/b/c papers (13–14 Dec) on `claude/guangzhou-v2`, under `research/guangzhou-final/f15_papers/`. Use the papers' Table F1 decomposition (mean Shapley shares at the frozen settings): home 60.5%, teachers 20.3%, tutoring 9.1% ("about a tenth"). The F14 run (home 63%, teachers 19%, tutoring 5%) is a median at zero pre-zhongkao tutoring effect and differs by construction; show it only as a sensitivity (tutoring 5–12% at 0–0.15 SD, 17% at 0.3 SD). State the open issue that the academic-track wealth gradient is about 3.5 times national CFPS. The v1.4 recalibration is parked. No agent opens CFPS microdata.
- **Pinnacle Point.** Read the Pinnacle Point repo (main and `exploratory` branches (12 Dec reruns, E1–E3c). Tell the corrected story, and make the reversals part of it ("we were wrong, here's how we found out"). Copy numbers into `src/data/projects/pinnacle.ts` with the repo, commit hash and repo-relative path. Don't push to that repo.
- **Unlisted pages.** No name, byline, global footer or DOI on an unlisted page. It is `noindex`, and it is excluded from the sitemap, search and catalogue.
- **Privacy.** No private paths, machine names, emails or assistant names on pages or in kits. Commits use the no-reply identity.
- **Stack.** Keep the React 19 + Vite + Tailwind app. Keep the static labs in `public/` and link or embed them. Any new dependency must justify itself; prefer CSS, SVG and `requestAnimationFrame` over animation libraries.

## 6. Approaches considered

1. **Restyle in place.** This keeps the topic families and the sliders-first design Trey wants gone.
2. **New static HTML5 site.** It throws away the working app, translations, search and 24 workbenches.
3. **Rebuild the structure inside the existing app, with static per-experiment entry pages generated at build time (chosen).** It keeps what works and replaces what doesn't. The build-time entry pages give each experiment a real URL with its own title, preview card and robots rules, which hash routes can't do.

## 7. Design

### 7.1 URLs

- Each experiment gets `/<site>/<slug>/` as a real `index.html`, generated by a Vite build step from `src/data/projects/*.ts`. Each one has its own `<title>`, description, Open Graph and WeChat preview image, and canonical link. The page boots the same app straight onto that project.
- Example slugs: `/guangzhou/`, `/pinnacle-point/`, `/blue-lightning/`, `/fertility-and-schooling/`, `/out-of-africa/`, plus unlisted slugs.
- Old hash routes (`#story-shadow`, `#china`, and so on) and old static paths keep working. The URL index lists every one, and each maps to its new home or keeps serving as is. A build-time check fails if any indexed URL no longer resolves.
- **The repo and domain stay `treymodels.github.io/atlas-of-education/` for this launch.** A move is planned in phase 3: Guangzhou to its own repo and site, and Atlas Worlds possibly to `atlas-worlds` or a custom domain. Redirect stubs are generated from the URL index (meta refresh plus JS that keeps the hash), so old links survive the move.

### 7.2 Project page template (`ProjectPage`, data in `src/data/projects/<slug>.ts`)

Each step is a data field, and the text is kept short.

1. **The question.** One sentence, set large, over an animated hero that shows the system (pupils flowing through Guangzhou's sorting gates, tides and foragers at Pinnacle Point).
2. **Why it's a question.** The puzzle in two or three sentences, plus one real-world fact or chart.
3. **What others have found.** Three to five named positions (author, year), shown as a compact "who says what" strip.
4. **What our model shows.**
   - **How it works:** a five-step animated diagram of the mechanism.
   - **Scenario comparison:** two to four worlds run side by side as synchronized animations. Each shows the assumption in plain words, the outcome, and the real-world value on the same scale with the gap written out. "Closest to what we see" goes only on the nearest world, and if none is close the page says so. No tolerance threshold is used.
5. **Why it matters.** Its relevance to policy or theory, in two or three sentences.
6. **What we're unsure about.** The honest limits.
7. **Run it yourself.**
   - A download kit (zip): code, data, results and `README`, plus `AI_PROMPT.md`, a ready-to-paste prompt ("You are helping me reproduce and extend this model. Unzip, run `X`, confirm you get `Y`, then try changing `Z`…").
   - Tabs explain how to do it in ChatGPT, Claude, Kimi or DeepSeek.
   - Links to the repo and to "send us your version" (how to contribute).
8. **Explore** (optional). The existing workbench, lab or explorer, opened in place. Sliders live only here, unless one is the result itself.
9. **Read more.** The paper, the repo, and the DOI where there is one.

### 7.3 Animation kit (`src/components/anim/`)

Shared pieces built on SVG and canvas:

- an agent-flow (particles through gates or paths)
- a side-by-side synced runner (worlds driven by stored results or a light JS re-implementation, never invented numbers)
- an animated bar/line reveal
- a timeline scrubber
- a step-through mechanism diagram

All of them respect `prefers-reduced-motion` (static end state plus a "play" button), pause offscreen, and stay at 60 fps on a mid-range phone.

### 7.4 Home and navigation

- **Home:** mission line → featured Guangzhou (large, animated) → Pinnacle Point → shelves (question, one-line answer or status, status chip) → "Run any of these yourself" → "Blue Lightning: why I model".
- **Navigation:** Home · Guangzhou · Pinnacle Point · Research · Experimental · Teaching · What didn't work · Everything · About (Blue Lightning).
- **Everything:** the catalogue, filtered by shelf then topic. Each entry gets a `shelf` field. Entries without a new page keep their current link until phase 2.

### 7.5 Unlisted pages

- An unlisted page stays reachable at its own slug, and its old route and downloads keep working. It is not linked from anywhere on the main site.
- It is `noindex,nofollow`, out of the sitemap, search, catalogue, tags, `family-stories`, `journey-models` and navigation.
- The page carries no name, byline, global footer or DOI.

### 7.6 Calls made by the lead (after the builder check)

1. Scenario cards show the gap to observed data, with "closest" computed rather than authored. There is no tolerance bar.
2. Builders propose the scenarios from the papers and results files. The lead checks every number against its source, and Trey reviews the phase 1 preview before deploy. Numbers taken from .docx prose cite the paper, section and table.
3. The new Guangzhou page takes over `#story-shadow` and `/guangzhou/`. The old view moves to `#story-shadow-classic`. `public/guangzhou-explorer/` stays and is linked from Explore.
4. New chrome strings get `zh-Hans` in `ui-translations.json`. French and Vietnamese fall back to English. Project text is `{ en, zh? }` fields in each project file.
5. The schema (`ProjectPage`, `ScenarioCompare`, `projects/types.ts`, the anim kit API) is written and frozen by the lead before the builders start. Any later schema change is the lead's job.

### 7.7 Quality gate (every page)

- **Design checklist:**
  - semantic HTML
  - keyboard and screen-reader access
  - layout at 375, 768 and 1280 px
  - contrast
  - no layout shift
  - reduced motion respected
  - Lighthouse performance of at least 85 on mobile
  Trey's agent-mistakes inventory is added to this checklist if it turns up.
- `npm test` and `npm run build` pass, there are no console errors, and the URL-index check passes.
- Playwright screenshots at three widths, checked by eye.
- **Copy review:** every number traced to its source, US English, no em dashes, no walls of text, claim tags present.

## 8. Work split (phase 1)

- **Lead.** Schema, template, anim kit, the per-experiment URL build step, the URL-index check, merging, review and the quality gate.
- **Builder A (Opus): Guangzhou.**
- **Builder B (Opus): Pinnacle Point**, with Release and Capture folded in.
- **Builder C (Opus): site shell.** Home, navigation, shelves, catalogue `shelf` fields, unlisted-page exclusion, redirects for old routes.
- **Builder D (lead, or A once Guangzhou is done): Blue Lightning About page and the fish small-worlds experiment page.** The fish labs go in `public/research/small-worlds/fish/`.
- **Reviewer (Opus, fresh).** Reviews this plan before build and the preview before Trey sees it.
- Each builder has its own branch off `claude/site-revamp`, in separate files, and the lead merges.

## 9. Launch outline

**Phase 0: groundwork (now)**
- Project inventory (done)
- URL index (running)
- This design
- Opus review
- Implementation plan

**Phase 1: soft launch (preview for Trey)**
- Template, anim kit, per-experiment URLs, URL-index check
- Guangzhou, Pinnacle Point, Blue Lightning (About), and the fish small worlds
- New home, navigation and shelves; catalogue re-shelved; unlisted-page support
- Run-it-yourself kits for the four pages above
- A private preview build: a local server, plus an artifact link for Trey's phone
- Trey's review, then fixes

**Phase 2: fill the shelves**
- Research pages: schooling and fertility, Out of Africa (with the post-12 Nov results), fee abolition, archaeological sampling
- The What didn't work page
- Stale fixes: the China workbench label; the Angkor 1.441 multiplier note; the Release and Capture rev7 → rev16 note; withdrawn numbers checked across pages
- Run-it-yourself kits for every research page
- Chinese translations of the new pages

**Phase 3: public launch**
- Merge to `main` on Trey's yes, and verify GitHub Pages
- The URL-index diff shows zero breaks
- Link previews checked: WeChat, X, Slack
- Unlisted-page `noindex` is verified live
- New Zenodo release
- Guangzhou moves to its own repo and site with redirects, if Trey wants that
- A contribution guide: how to send a better coefficient, model or dataset (issues and PRs, plus the AI-harness workflow)
- An announcement: a Substack post built on *My Computational Turn*, with the Blue Lightning page as its landing page

## 9b. Amendments from the Opus review (17 Dec), which override sections 7 and 8 where they conflict

1. **Base path and links (blocker).**
   - Set `base` from the `ATLAS_BASE` environment variable, defaulting to `/atlas-of-education/`. Preview builds set their own.
   - Add a `site(path)` helper on `import.meta.env.BASE_URL`, codemod all of the roughly 85 bare `research/…` and `reference/…` hrefs to use it, and add a test that bans bare ones.
   - Register the service worker at `${BASE_URL}sw.js` and bump its cache name.
2. **Slug pages.**
   - A `closeBundle` step, run after the public copy, emits `dist/<slug>/index.html` with its own head tags and `<meta name="atlas-route">`.
   - The build fails if a slug collides with a path already in `dist/`. This is why the shelf is named "Findings", not "Research": `research/` is already taken.
   - Boot rule: the hash route wins, and the meta route applies when the hash is empty or names a section.
   - Links from slug pages to other routes go to the root (`BASE_URL#…`).
   - Add a `404.html` that hands unknown paths to the app.
3. **Unlisted pages (author's choice: own page, unlisted).**
   - An unlisted page is a lazily loaded chunk with its own strings, outside the shared translations, served only at its slug.
   - Its old root hash route redirects there.
   - A single `listed: false` field drives exclusion from the catalogue, search, tags, navigation and sitemap, and a test enforces it. The page is not blocked in `robots.txt`, because a blocked page's noindex can't be read.
4. **URL index in CI.** Commit a cleaned `url-index.json` (no unlisted pages, no private paths), and the build checks every entry against `dist/`. Cited files (PDFs and zips) are never renamed or overwritten; new versions get new filenames.
5. **Kits that verify themselves.**
   - Each kit ships a smoke configuration that runs in under 60 s on numpy and pandas, plus `EXPECTED.json` with tolerances and `verify.py`, which prints PASS or DIFF and an output hash. The prompt asks for verify.py's raw output, never for "confirm you got Y".
   - Pinned Python and requirements, seeds and the source commit, with full-run steps for running locally.
   - Each kit is under 10 MB, with SHA-256 sums.
   - The ChatGPT and Claude tabs say "run". The DeepSeek and Kimi tabs say "read and explain", unless a test shows they can run the code.
   - Kits are built from an allowlist and pass a privacy scan: no paths, hosts, emails, assistant or Bridge names, keys, or tracked-changes .docx. They contain aggregates only, never CFPS or DHS microdata.
6. **Honest numbers.**
   - Every number is stored as `{value, repo, commit, path, locator}`, and a test re-reads local sources.
   - A CI denylist blocks superseded figures: 61/64, 76%, P8 "2–5×", 68.75%, "0/0/0 certified".
   - Corrections show as a visible changelog line on the page.
   - The scenario block gets a "mechanism result, no observed target" variant for Pinnacle.
   - Guangzhou is shown as a spread across the 342 settings, and the 3.5× miss sits on the card itself.
   - The template says once that fitting the data does not prove an assumption true.
7. **Animation guardrails.**
   - Each animation declares `stored-trajectory`, `stored-endpoint-reveal` or `schematic`, and shows that as a caption. Schematic animations carry no numbers.
   - Particle shares equal the stored shares.
   - Nothing is animated along a time axis without a stored trajectory. Pinnacle time is labeled "model years (uncalibrated)".
   - No new JS re-implementations of models without a golden test against the stored results.
   - Every animation has a text or table equivalent, a pause control for motion longer than 5 s, stacked small multiples at 375 px, and reserved aspect ratios.
8. **Performance first.**
   - Lazy-load routes, and split the translations by language and project. Today there is no code splitting, and 680 KB of translation JSON sits in the main bundle.
   - A project registry built with `import.meta.glob` means builders never edit `App.tsx`, and each project has its own i18n file.
9. **New order.**
   1. The lead does the base path, the link codemod, code splitting, the registry, slug pages and the URL check.
   2. Guangzhou is built as the vertical slice that proves the template and the animation kit.
   3. Then the schema is frozen.
   4. Then B (Pinnacle page) and C (shell) start.
   - B begins extracting numbers and building its kit straight away, since that work needs no template.
   - Moved to phase 2: the separate fish-labs page and its kit (Blue Lightning links to the existing labs instead), the timeline scrubber, and the WeChat preview image.
10. **No repo rename, ever.** The only real 301 is a custom domain on the user site (`treymodels.github.io`), which forwards every project path. That is the phase 3 option.
11. **Small items.** Preview images go outside `/icons/`. `sitemap.xml` is generated from `listed`. Each page gets "how to cite", with version and date. The preview build is a slim one with its own base, because `public/` is 101 MB. WeChat and mainland access to github.io get tested early.

## 10. Open items for Trey

- Pinnacle's own site and README still show the claims the 12 Dec reruns reversed. Two options: add a correction banner there (his yes needed, since that site is off-limits without it), or have Atlas link only to the exploratory RESULTS files. The default is the latter.

- The Amelia Earhart example of AI-assisted research that he wants to model the run-it-yourself flow on. He'll send the link.
- The rest of his message, which was cut off at "If you have a…", probably about contributors.
- Whether to buy a custom domain before the public launch. It's optional and affects phase 3 only.
