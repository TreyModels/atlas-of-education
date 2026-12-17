# Atlas Worlds Revamp, Phase 1: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A private preview of the redesigned site. It has per-experiment URLs, a beginner-first project template with animated scenario comparisons, and new pages for Guangzhou, Pinnacle Point and Blue Lightning (About). It also has a new home, navigation and shelves, unlisted-page support, and run-it-yourself kits. No existing URL breaks.

**Architecture:** Keep the React 19 + Vite app. Projects live in `src/projects/<slug>/`:
- a `meta.json` (read both by the Vite build and the app)
- a `project.ts` (the page data)
- an optional `Hero.tsx` (the animation)

A registry, built with `import.meta.glob`, lazy-loads them. A Vite `closeBundle` step writes `dist/<slug>/index.html` for each project, with its own head tags, `<base href>` and `<meta name="atlas-route">`.

**Tech Stack:** React 19, TypeScript 5.9, Vite 7, Tailwind 3, lucide-react. Tests are plain Node scripts plus `node --experimental-strip-types --test` for unit tests, and Playwright (preinstalled locally) for the browser checks. No new runtime dependencies.

**Spec:** `docs/superpowers/specs/2026-12-17-atlas-revamp-design.md` (read section 9b first; it overrides sections 7 and 8).

## Global Constraints

- Copy rules:
  - US English.
  - No em dashes; a spaced en dash, sparingly.
  - Attribution "Dr. Trey Menefee".
  - No more than about 120 words between visuals.
  - Every claim carries a tag: `data` | `sim` | `ruled-out` | `open` | `method`.
- Every displayed number is a `Num` with `source {repo, commit, path, locator}`. Superseded figures are denied: `9.1%`, `61/64`, `76%`, `2–5×` (Pinnacle P8), `68.75%`, `0/0/0 certified`.
- Guangzhou numbers come from the 13–14 Dec circulation papers (six-mechanism split: home 63%, teachers 19%, tutoring 5%) and are shown as a spread across 342 settings. The 3.5× academic-track wealth-gradient miss goes on the scenario card. Nothing comes from v1.4, and no CFPS microdata is touched.
- Pinnacle numbers come from the main branch plus the `exploratory` branch (the 12 Dec reruns and E1–E3c). Use mechanism-only scenario mode. Time is labeled "model years (uncalibrated)".
- Unlisted pages:
  - `listed: false` drives every exclusion.
  - `noindex,nofollow` meta, and no global footer, name or DOI.
  - Their strings never appear in the main bundle.
  - Committed text never names the unlisted project or the reason it is unlisted.
- Animation:
  - Each one declares `stored-trajectory` | `stored-endpoint-reveal` | `schematic` and shows it as a caption.
  - Each one has a text equivalent, honors `prefers-reduced-motion`, and has a pause control if it runs longer than 5 s.
  - Particle shares equal the stored shares.
  - No new JS model re-implementations.
- Base path comes from the env `ATLAS_BASE`, defaulting to `/atlas-of-education/`. Cited files are never renamed or overwritten.
- Commits are made in the worktree `~/code/atlas-wt-revamp`, on `claude/site-revamp` or a builder branch off it. Never push to `main`. Nothing deploys without Trey's yes.

## Review Focus

1. **Old hash on a slug URL.** Opening `/guangzhou/#catalogue` shows the catalogue (hash wins), and `/guangzhou/#main-content` stays on Guangzhou. Pinned in Task 2.
2. **Reduced motion.** With reduced motion on, every animated block shows its static end state with all numbers readable, and nothing moves until the visitor presses play. Pinned in Task 9.
3. **375 px phone.** Scenario worlds stack, there is no horizontal scroll, and canvases reserve their height (no layout shift). Pinned in Task 9.
4. **Chinese selected on a new page with no `zh` text.** Chrome is in Chinese, body is in English, and a one-line note appears. Pinned in Task 8.
5. **An unlisted page is reached.** No footer, name or DOI, and the root bundle contains none of its strings. Pinned in Task 5.

---

## Phase A: Foundations (lead; sequential)

### Task 1: Absolute base path, slug pages, 404, service worker

**Files:**
- Modify: `vite.config.ts`, `src/main.tsx`, `public/sw.js`
- Create: `scripts/slug-pages.mjs`, `scripts/check-dist.mjs`, `src/projects/_example/meta.json` (deleted in Task 10)
- Modify: `package.json` (scripts)

**Interfaces:**
- Produces: `meta.json` schema:
  `{ "slug": string, "listed": boolean, "title": string, "description": string, "ogImage"?: string, "legacyRoutes": string[] }`
- Produces: `writeSlugPages(distDir: string, projectsDir: string, base: string): string[]`. It returns the slugs it wrote and throws on a collision with an existing `dist/` path, and on the reserved names `assets`, `research`, `reference`, `guangzhou-explorer`, `kits`.
- Produces: each `dist/<slug>/index.html` is a copy of `dist/index.html` with:
  - `<base href="${base}">` as the first child of `<head>`
  - `<title>${title} · Atlas Worlds</title>`
  - `meta description`, `og:title`, `og:description`, `og:image` (when present), `<link rel="canonical" href="https://treymodels.github.io${base}${slug}/">`
  - `<meta name="atlas-route" content="${slug}">`
  - `<meta name="robots" content="noindex,nofollow">` when `listed` is false
- Produces: `dist/404.html`, equal to `dist/index.html` with `<base href="${base}">`.
- Produces: `dist/sitemap.xml`, listing the root plus listed slugs only.

- [ ] **Step 1: Write `scripts/check-dist.mjs`.** It asserts, for every `src/projects/*/meta.json`:
  - `dist/<slug>/index.html` exists
  - it contains `<base href="/atlas-of-education/">`, the `atlas-route` meta and the canonical link
  - unlisted pages contain `noindex`, listed ones don't
  - `sitemap.xml` contains every listed slug and no unlisted slug
  - `dist/404.html` exists
  - the reserved-name collision throws (call `writeSlugPages` on a temp dir with slug `research`)
- [ ] **Step 2:** Run `npm i && npm run build && node scripts/check-dist.mjs`. Expected: FAIL (no slug pages yet).
- [ ] **Step 3: Implement.**
  - `base: process.env.ATLAS_BASE ?? '/atlas-of-education/'`.
  - Call `writeSlugPages` at the end of the existing `closeBundle` hook, after the public copy loop.
  - `main.tsx` registers `` `${import.meta.env.BASE_URL}sw.js` ``.
  - In `sw.js`, set `CACHE = 'atlas-static-v2'` and make the install URLs relative to `self.registration.scope`.
- [ ] **Step 4:** `npm run build && node scripts/check-dist.mjs`. Expected: PASS.
- [ ] **Step 5:** Add `"check:dist": "node scripts/check-dist.mjs"` and `"build:check": "npm run build && npm run check:dist && npm run check:urls && npm run check:numbers"` (the scripts arrive in later tasks). Add `npm run check:dist` to `.github/workflows/pages.yml` after the build. Commit.

### Task 2: Boot rule and in-page hash handling under `<base>`

**Files:**
- Modify: `src/lib/navigation.ts`, `src/App.tsx`
- Test: `tests/unit/navigation.test.ts`

**Interfaces:**
- Produces: `resolveRoute(hash: string, metaRoute: string | null): { route: string; section: string }`.
  - If the hash's page part is non-empty and is not in `sections`, the hash wins.
  - If the hash is empty, or names only a section, the route is `metaRoute ?? ''` and the section comes from the hash.
- Produces: `localHash(hash: string): string`, which returns `location.pathname + location.search + hash`. Every `history.pushState`/`replaceState` in the app uses it, so the slug path is kept.

- [ ] **Step 1: Write tests.**
  - `resolveRoute('', 'guangzhou')` → `{route:'guangzhou', section:''}`
  - `resolveRoute('#catalogue', 'guangzhou')` → `{route:'catalogue', section:''}`
  - `resolveRoute('#main-content', 'guangzhou')` → `{route:'guangzhou', section:'main-content'}`
  - `resolveRoute('#home/method', null)` → `{route:'', section:'method'}`
  - `resolveRoute('#china', null)` → `{route:'china', section:''}`
- [ ] **Step 2:** `node --experimental-strip-types --test tests/unit/`. Expected: FAIL.
- [ ] **Step 3: Implement.**
  - Replace `parseLocation(window.location.hash)` calls in `App.tsx` with `resolveRoute(window.location.hash, document.querySelector('meta[name=atlas-route]')?.getAttribute('content') ?? null)`.
  - Route every `pushState(null,'',sectionHash(...))` through `localHash`.
  - Hash links to other routes from a slug page go to the root, which is the existing `<base>` behavior, so nothing needs changing there.
- [ ] **Step 4:** Unit tests PASS. Add `"test:unit": "node --experimental-strip-types --test tests/unit/"` to `npm test`.
- [ ] **Step 5:** Write `scripts/check-slug-boot.mjs` (Playwright against `npx vite preview --port 4173`). Load `/atlas-of-education/_example/`, then check:
  - there are no failed requests for `assets/`
  - a `research/` link's resolved href starts with `/atlas-of-education/research/`
  - pressing the skip link keeps `location.pathname` at `/atlas-of-education/_example/`
  - `/_example/#catalogue` renders the catalogue heading
  
  Run: PASS. Commit.

### Task 3: Code splitting and the project registry

**Files:**
- Create: `src/projects/types.ts`, `src/projects/registry.ts`, `src/projects/scenario.ts`
- Modify: `src/App.tsx`
- Test: `tests/unit/scenario.test.ts`, `scripts/check-bundle.mjs`

**Interfaces:**
- Produces `src/projects/types.ts` (frozen after Task 10):
  ```ts
  export type Text = { en: string; zh?: string }
  export type ClaimTag = 'data' | 'sim' | 'ruled-out' | 'open' | 'method'
  export type Source = { repo: string; commit: string; path: string; locator: string }
  export type Num = { value: number; display: string; unit?: string; source: Source }
  export type Shelf = 'featured' | 'findings' | 'experimental' | 'teaching' | 'didnt-work'
  export type AnimKind = 'stored-trajectory' | 'stored-endpoint-reveal' | 'schematic'
  export type World = { id: string; assumption: Text; result: Num; spread?: { low: Num; high: Num }; tag: ClaimTag; note?: Text }
  export type Scenarios =
    | { mode: 'observed-target'; outcome: Text; observed: Num; worlds: World[]; caveat?: Text }
    | { mode: 'mechanism-only'; outcome: Text; worlds: World[]; caveat?: Text }
  export type Project = {
    slug: string; shelf: Shelf; order: number
    question: Text; answer: Text            // one-line answer or status, used on shelves
    why: Text; literature: { who: string; year: string; claim: Text; href?: string }[]
    howItWorks: { steps: Text[]; anim: AnimKind }
    scenarios?: Scenarios
    matters: Text; unsure: Text[]
    kit?: { href: string; sha256: string; bytes: number; smoke: string; prompt: string }
    explore: { label: Text; href: string }[]; readMore: { label: Text; href: string }[]
    changelog: { date: string; text: Text }[]
    numbers: Record<string, Num>            // every figure the page or Hero shows, by key
  }
  export type ProjectMeta = { slug: string; listed: boolean; title: string; description: string; ogImage?: string; legacyRoutes: string[] }
  ```
- Produces `registry.ts`:
  - `metas: ProjectMeta[]` (eager, from `import.meta.glob('./*/meta.json', {eager:true})`)
  - `loadProject(slug): Promise<Project>` (lazy `./*/project.ts`)
  - `loadHero(slug): Promise<ComponentType | null>` (lazy `./*/Hero.tsx`)
  - `listedMetas()`
  - `metaForRoute(route): ProjectMeta | undefined`, which matches the slug or any `legacyRoutes` entry
- Produces `scenario.ts`:
  - `closestWorld(s: Scenarios): string | null`. Returns the id with the minimum `|result.value − observed.value|`, or `null` for `mechanism-only`.
  - `gapText(world: World, observed: Num): string`, for example `"0.4 points above observed"`.

- [ ] **Step 1: Tests.**
  - `closestWorld` picks the nearest world.
  - It returns `null` for mechanism-only.
  - On a tie, it returns the first world in order.
- [ ] **Step 2:** FAIL.
- [ ] **Step 3: Implement.**
  - In `App.tsx`, lazy-load `Workbench`, `Catalogue`, `AngkorJourney`, `Guangzhou`, `SchoolFutures` and `ScenarioTheatre` with `React.lazy` + `Suspense`.
  - A route that matches `metaForRoute` renders `<ProjectRoute slug>` (Task 7). Until then, use a placeholder `<main id="main-content">`.
  - Split translations: `lib/i18n.ts` loads `translations.json` and `ui-translations.json` with a dynamic `import()` only when the language is not `en`, and re-renders on load. English needs no dictionary.
- [ ] **Step 4:** Write `scripts/check-bundle.mjs`, which asserts:
  - the entry chunk in `dist/assets` is smaller than 50% of today's. Record today's size in the script header before changing anything.
  - the entry chunk does not contain the string `"中文"` from `translations.json`
  - there are at least 5 JS chunks
  
  Run: PASS. Commit.

### Task 4: URL index and number checks in CI

**Files:**
- Create: `data/url-index.json`, `scripts/check-urls.mjs`, `scripts/check-numbers.mjs`
- Modify: `package.json`, `.github/workflows/pages.yml`

**Interfaces:**
- Consumes: `_inputs/url-index.md` from the indexing agent (git-ignored), and `Project.numbers` (Task 3).
- Produces `data/url-index.json`: `[{ "path": string, "kind": "page"|"download"|"data"|"route", "mustKeep": boolean }]`.
  - Paths are relative to the base, and routes are written as `#id`.
  - No unlisted-page entries, no private paths.
- Produces `check-urls.mjs`. Every `page`/`download`/`data` path must exist in `dist/`, and every `#route` must be resolvable: it is in `worlds` ids, `schoolFutures` keys, the fixed routes (`catalogue`, `about`, `how-models-work`, `workflow`, `angkor-guide`, `story-*` families), or a `legacyRoutes` entry.
- Produces `check-numbers.mjs`. For every `numbers` entry whose `source.repo === 'atlas-of-education'` and whose file exists locally, the file must contain `locator`. The built `dist/assets/*.js` and `dist/**/index.html` must contain none of the denylist strings in Global Constraints.

- [ ] **Step 1:** Convert the index into `data/url-index.json`, dropping unlisted entries. Run `node scripts/check-urls.mjs` against the current build. Expected: PASS. If it fails, a URL is already broken: list it in the commit message and fix or mark it.
- [ ] **Step 2:** Rename a public file temporarily and confirm `check-urls` fails, then restore it.
- [ ] **Step 3:** Write `check-numbers.mjs`. Plant `9.1%` in a scratch build string and confirm it fails, then remove it.
- [ ] **Step 4:** Add both checks to `build:check` and to `pages.yml` after the build. Commit.

### Task 5: Unlisted pages

**Files:**
- Create: `src/projects/<unlisted-slug>/meta.json` (slug taken from `_inputs/PRIVATE-unlisted-notes.md`), `src/projects/<unlisted-slug>/project.ts`, which wraps the existing journey data moved from `src/data/` into this folder
- Modify:
  - `src/App.tsx`, `src/data/model-catalogue.ts` (remove that family and its entries)
  - `src/data/model-tags.ts`, `src/data/family-stories.ts`, `src/data/journey-models.ts`
  - `src/components/Navigation.tsx`, `src/components/ModelNavigator.tsx`, `src/components/Library.tsx`
  - `src/lib/navigation.ts` (the section id)
  - the translations that only those listings use
- Test: `scripts/check-unlisted.mjs`

**Interfaces:**
- Consumes: `metas`, `metaForRoute` (Task 3), `writeSlugPages` (Task 1).
- Produces: App rule. When `metaForRoute(route)?.listed === false` and `location.pathname` is not `${BASE_URL}${slug}/`, call `location.replace(BASE_URL + slug + '/')`. When rendering an unlisted project, omit `<footer className="site-footer">`.

- [ ] **Step 1: Write `check-unlisted.mjs`.** It reads the unlisted slug(s) from the metas and builds a term list from each unlisted `project.ts`: its title, plus three distinctive phrases stored in the private notes file and passed in through the env var `UNLISTED_TERMS` (for local runs only; CI checks only the slug and title). It asserts:
  - (a) the entry JS chunk and `dist/index.html` contain none of the terms
  - (b) `sitemap.xml` does not contain the slug
  - (c) the catalogue module source contains no entry linking to the slug
  - (d) Playwright: on `/<slug>/` the page has no `.site-footer`, and none of `Menefee`, `doi.org` or `zenodo` appears in `document.body.innerText`
  - (e) Playwright: `/#<legacy-route>` lands on `/<slug>/`
- [ ] **Step 2:** FAIL.
- [ ] **Step 3: Implement.** Do the moves and removals listed under Files. Keep the old zips in place, since they are cited files.
- [ ] **Step 4:** PASS. `npm test` still passes. Commit with the message "Unlisted page support" and nothing more specific.

### Task 6: Kit builder

**Files:**
- Create: `scripts/build-kit.mjs`, `kits/README.md`
- Test: `tests/unit/kit-scan.test.ts`

**Interfaces:**
- Produces: `node scripts/build-kit.mjs kits/<slug>/manifest.json`.
  - Manifest: `{ "slug", "version", "sourceRepo", "sourceCommit", "files": [{ "from": string, "to": string }] }`. `from` paths are absolute or repo-relative, and the list is an allowlist: there is no globbing.
  - Output:
    - `public/kits/<slug>-<version>.zip` (reproducible: sorted entries, mtime 2026-01-01T00:00:00Z, `zip -X`)
    - `public/kits/<slug>-<version>.sha256`
  - It fails if the output already exists, so cited files are never overwritten.
- Produces: `scanText(text: string): string[]`, which returns violations. It matches:
  - `/Users/` and `/root/`
  - emails other than `noreply`
  - private names (servers, tools, reviewers, assistants), read at runtime from the git-ignored `_inputs/scan-terms.txt` so the list never lands in the public repo. CI runs only the generic patterns.
  - `sk-` key patterns
  - `.docx` with tracked changes (a `w:ins` or `w:del` inside `word/document.xml`)
  - `.DS_Store`, `.git/`
- Every kit must contain `README.md`, `AI_PROMPT.md`, `EXPECTED.json`, `verify.py`, `requirements.txt` (pinned), and a smoke configuration that runs in under 60 s.

- [ ] **Step 1: Test `scanText`.**
  - It flags `/Users/x`, `me@gmail.com`, `sk-abc123…` and a term from a temp `scan-terms.txt`.
  - It passes `noreply@anthropic.com`-free clean text.
- [ ] **Step 2:** FAIL. Implement. PASS.
- [ ] **Step 3:** Write `kits/README.md`, the shared `AI_PROMPT.md` template, with this exact core instruction: "Run `python verify.py` and paste its raw output. Do not summarize or claim a result you did not run." Add per-harness notes:
  - ChatGPT and Claude: upload the zip and run.
  - DeepSeek and Kimi: read and explain, or run locally.
  
  Commit.

---

## Phase B: Template, animation kit and the Guangzhou slice

### Task 7: `ProjectPage` and blocks

**Files:**
- Create:
  - `src/projects/ProjectPage.tsx`, `src/projects/ProjectRoute.tsx`
  - `src/projects/blocks/{Question,WhyItMatters,Literature,HowItWorks,ScenarioCompare,Unsure,RunItYourself,Explore,ReadMore,Changelog,ClaimTag}.tsx`
  - `src/projects/project.css`

**Interfaces:**
- Consumes: `Project`, `ProjectMeta`, `closestWorld`, `gapText`, `loadProject`, `loadHero`.
- Produces:
  - `<ProjectRoute slug={string} language={Language} />`, which loads the data and the Hero and renders `ProjectPage`.
  - `<ProjectPage project meta Hero language />`, whose section order is fixed:
    1. Question + Hero
    2. Why it's a question
    3. What others found
    4. How it works
    5. Scenarios
    6. Why it matters
    7. What we're unsure about
    8. Run it yourself
    9. Explore
    10. Read more
    11. Changelog
- `ScenarioCompare` in `observed-target` mode shows the observed value on the same scale in every world, the gap, and a "Closest to what we see" badge on `closestWorld`. If every gap is above 50% of the observed value, the block says "None of these worlds reproduces what we see" instead of showing a badge. It always shows the fixed sentence "Matching the real numbers does not prove an assumption is true; other assumptions might match too." In `mechanism-only` mode it shows no observed value and no badge.

- [ ] **Step 1:** Write `scripts/check-project-page.mjs` (Playwright) against a fixture project, `src/projects/_example/project.ts`, which has two observed-target worlds whose values are 10 and 14 against an observed 13. Assert:
  - the section headings appear in order
  - the badge is on world 2
  - the caveat sentence is present
  - claim tags render
- [ ] **Step 2:** FAIL. Implement. PASS. Commit.

### Task 8: Language fallback for project pages

**Files:**
- Modify: `src/projects/ProjectPage.tsx`
- Create: `src/projects/text.ts`

**Interfaces:**
- Produces: `pick(text: Text, language: Language): { value: string; fallback: boolean }`.
- When any picked field falls back, `ProjectPage` shows one note under the title: 本页暂只有英文版。 / "This page is in English for now." Chrome strings go through `t()`.

- [ ] **Step 1:** Unit test `pick({en:'a'}, 'zh-Hans')` → `{value:'a', fallback:true}`. Playwright (Review Focus 4): with `?lang=zh-Hans` on `/_example/`, the navigation is in Chinese, the body is in English, and the note is visible. FAIL → implement → PASS. Commit.

### Task 9: Animation kit

**Files:**
- Create:
  - `src/components/anim/{useReducedMotion.ts,usePlayback.ts,AnimFrame.tsx,AgentFlow.tsx,SyncedWorlds.tsx,Reveal.tsx,StepDiagram.tsx}`
  - `src/components/anim/anim.css`

**Interfaces:**
- `<AnimFrame kind={AnimKind} aspect={number} caption={Text} textEquivalent={ReactNode} durationMs={number}>`:
  - reserves its height through `aspect-ratio`
  - shows the kind as a caption
  - offers a play/pause button when `durationMs > 5000`
  - pauses when offscreen, via IntersectionObserver
  - under reduced motion, renders the end state and a play button
  - always renders `textEquivalent` in a `<details>` labeled "Numbers as text"
- `<AgentFlow gates={{label:Text; share:Num}[]} particles={number} seed={number} />`: a canvas in which the share of particles exiting gate i equals `gates[i].share.value` to within 1/particles.
- `<SyncedWorlds worlds={World[]} render={(w, progress) => ReactNode} />`: one shared clock. It lays out side by side at 768 px and above and stacks below that.
- `<Reveal value={Num} max={number} />`: an animated bar that settles on the exact value.
- `<StepDiagram steps={Text[]} />`: steps through on scroll, and shows all steps at once under reduced motion.

- [ ] **Step 1:** Write `scripts/check-anim.mjs` (Playwright, fixture page) covering Review Focus 2 and 3:
  - With `reducedMotion: 'reduce'`, there is no `requestAnimationFrame` activity for 2 s after load, every `Num.display` from the fixture appears in the DOM text, and a play button exists.
  - At 375×812 there is no horizontal scroll (`scrollWidth <= clientWidth`), the worlds stack (each world's `offsetTop` differs), and CLS is below 0.05 (PerformanceObserver `layout-shift`).
  - `AgentFlow` with shares `[0.25, 0.75]` and 400 particles ends with exactly 100/300 at the gates (exposed through `data-counts`).
- [ ] **Step 2:** FAIL. Implement. PASS. Commit.

### Task 10: Guangzhou vertical slice (Builder A)

**Files:**
- Create: `src/projects/guangzhou/{meta.json,project.ts,Hero.tsx}`, `kits/guangzhou/manifest.json`, the kit's `verify.py`, `EXPECTED.json` and smoke config
- Delete: `src/projects/_example/` (move its fixtures to `tests/fixtures/project-example/`, and point Tasks 7–9's checks there)
- Modify: `src/App.tsx`, so that `story-shadow` maps to the Guangzhou project via `legacyRoutes` and the old view moves to `#story-shadow-classic`

**Interfaces:**
- Consumes: everything in Tasks 1–9.
- `meta.json`: slug `guangzhou`, listed, `legacyRoutes: ["story-shadow"]`.
- Scenarios: `observed-target`. The builder proposes two to four worlds from the circulation papers (for example, tutoring as the main driver vs home resources as the main driver), each shown with its spread across the 342 settings. The observed target is the national CFPS aggregate. The 3.5× academic-track miss goes in `caveat` on the card. Every number is in `numbers` with its paper, section and table locator.
- Hero: `AgentFlow` of pupils through the zhongkao → senior high → university-place gates. The shares come from stored results (`stored-endpoint-reveal`).

- [ ] **Step 1:** List every number the page will show, with its source. The lead checks each one against the source before any UI is written.
- [ ] **Step 2:** Write `project.ts`. Run `npm run build:check`. Expected: PASS, with the number checks covering the local sources.
- [ ] **Step 3:** Write the Hero. Run `check-anim.mjs` and `check-project-page.mjs` against `/guangzhou/`. PASS.
- [ ] **Step 4:** Build the kit. The smoke config reproduces one stored setting in under 60 s, and `verify.py` prints PASS. Run `build-kit.mjs`, and the scan reports no violations. Commit.
- [ ] **Step 5: Schema freeze.** The lead tags the commit `schema-freeze-1`. After this, only the lead changes `types.ts` or `anim/`.

---

## Phase C: Parallel builders (start after `schema-freeze-1`; B's step 1 can start right away)

### Task 11: Pinnacle Point (Builder B)

**Files:** `src/projects/pinnacle-point/{meta.json,project.ts,Hero.tsx}`, `kits/pinnacle-point/*`

**Interfaces:**
- Scenarios: `mechanism-only`. The headline world set is E3: the teaching boost needed for 4, 5 and 6 hidden steps (2.5 → 19 → about 100), set against the measured 2–3.3×.
- Release and Capture is folded into "What others found" and the changelog: its rev16 null, plus "we reversed P7/P8/P9/P14 after earning food from real tides on 12 Dec".
- `readMore` links to the exploratory RESULTS files, not to the Pinnacle site.
- The Hero is schematic (tides and foragers) or a stored-trajectory if one exists.

- [ ] **Step 1 (now):** Extract every number into a draft `numbers` table, with the repo commit and path, from main plus exploratory. The lead verifies it.
- [ ] **Step 2:** Write `project.ts` and the Hero. Run `build:check` and the Playwright checks. PASS.
- [ ] **Step 3:** Build the kit: an E3 smoke run in under 60 s, plus `verify.py`. Run the scan. Commit on branch `claude/site-revamp-pinnacle`.

### Task 12: Site shell (Builder C)

**Files:**
- Create: `src/components/Home.tsx`, `src/components/Shelf.tsx`
- Modify:
  - `src/components/Navigation.tsx`, `src/components/Library.tsx` (Home replaces it at route `''`)
  - `src/data/model-catalogue.ts` (add `shelf: Shelf` to `CatalogueItem`, and assign it per spec 7.6/9b)
  - `src/components/Catalogue.tsx` (filter by shelf, then topic)
  - `src/data/ui-translations.json` (new chrome strings with `zh-Hans`)

**Interfaces:**
- Consumes: `listedMetas()`, `loadProject` (for `question` and `answer`), and `Shelf`.
- Home order:
  1. the mission line ("Questions about schools, families and the deep past, answered with models you can run and check")
  2. Guangzhou (large, using its Hero)
  3. Pinnacle Point
  4. the shelves Findings, Experimental, Teaching and What didn't work
  5. "Run any of these yourself"
  6. Blue Lightning
- Navigation: Home · Guangzhou · Pinnacle Point · Findings · Experimental · Teaching · What didn't work · Everything · About.

- [ ] **Step 1:** Write `scripts/check-shell.mjs` (Playwright). Assert:
  - the home sections appear in order
  - every catalogue item has a shelf
  - no unlisted slug appears anywhere in the navigation, home, catalogue or search results (search for its title)
  - every old navigation route still resolves (reuse `check-urls`)
- [ ] **Step 2:** FAIL. Implement. PASS. Commit on branch `claude/site-revamp-shell`.

### Task 13: Blue Lightning About page (lead, or Builder A after Task 10)

**Files:**
- Create: `src/projects/blue-lightning/{meta.json,project.ts,Hero.tsx}`
- Copy the fish labs into `public/research/small-worlds/fish/`. These are new files, from `_inputs/fish-complete/` after the privacy scan.

**Interfaces:**
- `meta.json`: slug `blue-lightning`, listed, `legacyRoutes: ["about"]`. The old About article moves to `#about-classic`.
- Content, condensed from the essay and shown rather than pasted:
  - the bridge in Longdong
  - Bluey's jar (99-day median against his actual lifespan, as a retrospective explanation)
  - Bailei's release
  - "why model": sycophancy, verifiable computation, Page's many-model thinking, Wikipedia × GitHub
  - how to contribute
- The scenario block is mechanism-only, taken from the fish README table: researching before purchase drops releases from 108 to 6 in 5,000 trials, and knowing the species is non-native drops them to 74. Label these as invented-assumption runs.
- Explore links to `research/small-worlds/fish/labs.html`.
- The Hero is schematic: the fish's sensory radius in the creek.

- [ ] **Step 1:** Run the privacy scan on the fish files. They contain no paths or private names; the photos stay as they are (Trey's own).
- [ ] **Step 2:** Write `project.ts` and the Hero. Run `build:check` and the Playwright checks. PASS. Commit.

---

## Phase D: Merge, quality gate and preview

### Task 14: Integrate and gate (lead)

- [ ] Merge `claude/site-revamp-pinnacle` and `claude/site-revamp-shell` into `claude/site-revamp`.
- [ ] Run `npm test && npm run build:check`, plus every Playwright check: `check-slug-boot`, `check-unlisted`, `check-project-page`, `check-anim`, `check-shell`. All must PASS.
- [ ] Copy review of every project file: each number traced to its source, US English, no em dashes (`grep -n '—' src/projects` returns nothing), about 120 words or fewer between visuals, and claim tags present.
- [ ] Screenshots at 375, 768 and 1280 px of the home page and every project page. Check them by eye.
- [ ] Fresh Opus review of the branch diff and the screenshots. Fix what it finds.
- [ ] Preview: run `ATLAS_BASE=/ npm run build` and serve `dist/` locally. Then publish a slim artifact preview (home + Guangzhou + Pinnacle + Blue Lightning, with `public/` trimmed) for Trey's phone.
- [ ] Post a status note to the Atlas Bridge. Ask Trey for review. Do not merge to `main`.
