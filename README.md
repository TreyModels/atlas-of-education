# Atlas Worlds · Model Lab


Formerly **Atlas of Education**; old addresses (`treymodels.github.io/atlas-of-education/…`) forward to the same page here. Renamed **Atlas Worlds** on 19 November 2026: the project now covers education, history, political economy and human evolution, and every model builds a small world you can run.
Research experiments, literature and contribution guidance are in [research/README.md](research/README.md). The research revision supplies code and unrun production protocols, distinguishing toy mechanism exploration from descriptive, forecasting and policy claims. Historical numerical outputs retain their version labels.

DOI: [10.5281/zenodo.24369167](https://doi.org/10.5281/zenodo.24369167) (concept DOI; always resolves to the latest release).

## Find the projects

This repository contains several education research projects, rather than one model. The [education project index](research/PROJECTS.md) links their code, research records, and public tools.

| Project | Start here |
| --- | --- |
| Massification and credentials | [Massification project](https://github.com/TreyModels/education-massification) (private); [workbench](public/research/massification/index.html); [credential-floor research](research/credential-floor/README.md) |
| Education and work | [China youth labour research](https://github.com/TreyModels/china-youth-labour) (private); [forecast ledger](research/china-forecast-ledger/README.md) |
| Shadow education | [Tutoring research](research/shadow-education/README.md) |
| School systems and education planning | [Comparative cases](docs/engine/comparative_cases/README.md) and [education planning tools](public/reference/education/index.html) |
| Farmer field schools | [Field-school research](public/research/field-schools/) |
| Statistical battery | [Research record and results](research/statistical-battery/PROJECT_INDEX.md) |
| DHS education analysis | [Survey-experiment record](https://github.com/TreyModels/atlas-worlds/tree/9a5e8009ab633dd7f4483cac9e6649ba73cdc42c/experiments/dhs_v1) |

### Independent projects

The historical Atlas Worlds site still includes these projects while their independent homes are being prepared. The new repositories are private during preparation; their existing public pages and downloads remain available through Atlas.

| Project | Repository | Current public material |
| --- | --- | --- |
| Angkor historical systems | [Angkor research](https://github.com/TreyModels/angkor-research) (private) | [Original Angkor Atlas](public/reference/angkor/index.html) |
| CCP bus | [CCP bus](https://github.com/TreyModels/ccp-bus) (private) | [Archived model downloads](public/research/ccp-bus/) |
| Fertility and family formation | [Fertility research](https://github.com/TreyModels/fertility-family-research) (private) | [Fertility lab](public/research/fertility.html) |
| Marriage intentions | [Marriage intentions](https://github.com/TreyModels/marriage-intentions) (private) | [Original research record](research/marriage-gap/README.md) |
| Farmer field schools and food politics | [Farmer field schools](https://github.com/TreyModels/farmer-field-schools) (private; public subset) | [Field-school research](public/research/field-schools/) |
| Human dispersal | [Out of Africa](https://github.com/TreyModels/ooa-coast-vs-herds) | [Research page](public/research/out-of-africa.html) |

Guangzhou remains in its existing location. A project, a model, an experiment, and a downloadable bundle are not interchangeable units.

## Current public release

The default branch, [`main`](https://github.com/TreyModels/atlas-worlds/tree/main), is the source for the public GitHub Pages build. Branches and open pull requests contain work in progress or historical experiments.

| Project | Live | Source on main |
| --- | --- | --- |
| Atlas Worlds | [Open Atlas Worlds](https://treymodels.github.io/atlas-worlds/) | [Application source](src/) |
| Guangzhou Education Explorer | [Open the explorer](https://treymodels.github.io/atlas-worlds/guangzhou-explorer/) | [Explorer source and saved results](public/guangzhou-explorer/) |

The Guangzhou explorer reads saved simulation results. Its main experiment covers 40.96 million simulated pupil-runs. The data and provenance manifest sit alongside the page source. [How we ran the study](https://treymodels.github.io/atlas-worlds/guangzhou-explorer/methods.html). Working paper: [Revision 2.0 draft](https://treymodels.github.io/atlas-worlds/guangzhou-explorer/paper.html); the Revision 1.6 family-support and boarding sweep is in [research/guangzhou-revision-1.6-home-input](research/guangzhou-revision-1.6-home-input/).

A unified catalogue of 65 entries across the nine research families: Education & work (8),
Population & school systems (9), the IIEP/UIS planning collection (12), Historical systems:
Angkor (13), Fertility (11), Shadow education (2), Political economy (4), Deep history (2) and
Farmer field schools (4). Entries include 24 interactive Atlas workbenches, 17 classic lab
tools, 19 downloadable code-and-data bundles, 3 research write-ups and 2 narrated journeys;
they are not 65 distinct simulation engines. Three standalone laboratory implementations are
listed separately. English and Simplified Chinese are supported in the shared interface;
classic workbenches retain their original language.

A single responsive navigation system provides a desktop rail, mobile drawer and
bottom shortcuts. Global search, collection filters and the model switcher all use
the same 65-entry inventory in `src/data/model-catalogue.ts`. Classic entries open
specific tools or worlds through `reference/education/index.html#tool=...` and
`#world=...`, rather than dropping users at an archive homepage.

All simulations run locally; live simulations execute in Web Workers. Stored
experiments are labelled separately. The language query `?lang=zh-Hans` opens directly
in Simplified Chinese and the selection persists locally. A web manifest and service worker
support installation and static font/icon caching; navigation remains network-only.

    npm ci
    npm run dev
    npm run build

Model definitions and research downloads are retained in public/. React adapters
in src/models reproduce those engines (run `python3 scripts/sync-react-models.py`
after editing public/worlds.js). The institutional data is serialized as a JSON
string in its adapter to avoid processing millions of numeric AST nodes in the
build; its actual adapter SHA-256 is recorded. No engine equations changed.

Checks:

    node test-worlds.cjs
    node check-translations.cjs
    node scripts/check-react.cjs
    npm run build
    node scripts/check-worker.cjs

The worker test executes the built worker in a browser-like context in a Node
worker thread, verifies all 22 default outputs and changed inputs, and exercises
view/CSV generation. It is not a browser rendering or iOS installation test.

One React entry point serves all 22 modules. Historical controller fixtures are used only by tests. Sources and
results from the Python institution models remain downloadable, including the
maintenance repair and separate accounting extension. See REACT_INTERFACE_CREDITS.md
and CHANGES.md.

## Run the checks

Node 22 or later.

```bash
npm ci
npm test                                   # unit tests, model worlds, translations, links
npm run build && npm run check:dist        # pages, bundle size, old URLs, every number against its source
```

`check:dist` traces each number on the project pages to its source file at a fixed commit. It needs full git history (`git fetch --unshallow`) and a clone of [pinnacle-point-models](https://github.com/TreyModels/pinnacle-point-models) at `PPM_REPO`. Set `ATLAS_REQUIRE_SOURCES=1` to fail instead of skipping a source it cannot read.

The browser checks (`npm run check:browser`) are not part of `npm ci`. Install Playwright and a browser first: `npm install --no-save playwright && npx playwright install chromium`.

## Attribution and reuse

Credit and cite **Dr. Trey Menefee** when using, reproducing, sharing, or adapting his material. Licensed under [CC BY-NC 4.0](LICENSE): reuse and adaptation with attribution for noncommercial purposes; commercial use requires prior permission. Cite via [CITATION.cff](CITATION.cff) (DOI: [10.5281/zenodo.24369167](https://doi.org/10.5281/zenodo.24369167); details: [docs/DOI.md](docs/DOI.md)). Third-party materials retain their own terms.
