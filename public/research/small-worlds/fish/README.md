# Small Worlds: From a Ten-Yuan Fish to El Niño

A computational biography for Trey Menefee's Atlas Worlds and accompanying Substack essay. Exploratory mechanism demonstration, December 2026. No empirical survival forecast, psychological assessment, or aquarium-release recommendation is claimed.

## Run the models

Extract the ZIP. Open `index.html` in a browser for the integrated biography, or `labs.html` for five independent toy models. No installation, libraries, API keys or server required. The engines are also CommonJS-compatible: `node test.js` checks the main conservation identities and standalone mechanisms. The browser rendering has not been independently tested in a real browser. The model is single-threaded and larger runs can briefly block the interface.

- `model.js`: upstream pet choice and sequential events, seller signal, removal decision (including the `nativeAssumption` / `invasionPenalty` misnomer gate), local fish behavior (`sensoryRadius` Umwelt), coupled synthetic weather (`warming`, `thermalInertia`), Mauthner-cell C-start escape (`neuralLatency`, `coldConfusion`), and competing mortality hazards.
- `toy-models.js`: independent demonstrations of pet choice, aquarium dynamics, retailer cash flow, seller assurance and escape latency. These illustrate mechanisms separately; their equations are not all identical to, or directly wired into, the integrated engine.
- `index.html`, `labs.html`: interactive interfaces, counterfactual presets, synthetic temperature chart, seeded results and JSON export on the main page.
- `assumptions.md`: observed history, evidence status, unknowns, and equations.
- `substack-outline.md`: proposed article structure and narrative material.
- `sources.md`: verified biology, neuroethology, invasion-ecology, ENSO, and literary/philosophical references.
- `assets/original-container.jpeg`: user-provided photograph of the small betta container.

## Experimental modes

The upstream switch starts the simulation conditional on the street-vendor encounter, with prior life history represented by preference weights. When off, every trial begins at the attempted return. The observed-closure switch fixes the shop as closed; it does not force the release decision. Conditional river survival is reported among the simulated releases, alongside `bridgeAlive` (the Zhuangzi bridge-observer count of fish seen swimming away on Day 0). The fish's actual release and immediate swimming are observed, while its later outcome is unknown. The code stops all alternative biographies when they leave the modeled path; it does not simulate their full futures.

## Example results (seed 6971; 5,000 trials)

> Update, 17 December 2026: the table below came from an earlier version of the code. The model.js in this folder, at its default settings (seed 6971, 5,000 trials), gives 159 releases by default, 12 when the buyer researches first and 116 when the buyer knows the fish is not native. See `results-2026-12-17.json`.

| Scenario | Algae eater purchased | Releases | Winter survivors |
|---|---:|---:|---:|
| Default, all upstream gates sampled | 493 | 108 | 56 |
| Research before purchase (`researchFirst=1`) | 52 | 6 | 1 |
| Knows species is non-native (`nativeAssumption=0`) | 493 | 74 | 41 |
| Online supply known, 36-month stay | 462 | 97 | 53 |
| Start at attempted return, closure fixed | not sampled | 3,805 | 2,107 |

These are actual model-run counts under invented assumptions. They are not estimates of real event frequencies. Small conditional samples can produce unstable proportions. The example with 6 releases is particularly noisy; use more trials to reduce sampling error, not structural uncertainty.

## Atlas Worlds integration

Suggested placement: `public/research/small-worlds/fish/` in `TreyModels/atlas-of-education`. Add a catalogue entry using the repository's existing `src/data/model-catalogue.ts` convention. A new collection would also require updating the family metadata, tags, translations and navigation as appropriate. No repository file has been modified. This bundle is a standalone prototype rather than a tested integration patch.
