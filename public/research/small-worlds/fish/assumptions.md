# Model ledger

## Reported observations

- First betta: bought from a street vendor with a small container. It lived roughly three months. The cause of death is unknown; small water volume, waste, water changes, infection and thermal stress are plausible explanations, not diagnoses.
- Replacement betta in a complete tank with a heater. The tank's exact size, maintenance and water chemistry are unknown. Algae developed, and an intervention was sought.
- Snails were not available; a local fish shop offered an algae eater instead. The seller assured compatibility with the betta. Research after purchase identified adult size and aggression risks, and chasing was observed. The fish was removed. The shop was closed when a return was attempted.
- Flushing was considered and rejected. The fish was carried to a familiar waterway and released from a bridge, and was seen swimming after impact. The betta remained home.
- The exact release point, depth, water chemistry, fish identity beyond a presumed Chinese algae eater, drop height, predators and later fate are unknown. The common name does not establish that the species belongs in local waters. Aquarium release can introduce disease or cause ecological harm, and should not be treated as best practice.

## Computational boundaries

The model is conditional on the vendor encounter and prior history. It uses an invented preference policy rather than assigning probabilities to personal history. Availability gates determine which pets enter the perceived choice set. The prior budget was ¥50 in the first version; the current model.js uses an initial budget of ¥350 (`initialBudget`). The rest of this paragraph describes the first version: the post-loss budget default ¥120 is an invented willingness-to-spend parameter, and the observed aquarium price is ¥95. Shrimp setup cost ¥180 is invented. Independent research changes perceived compatibility risk before purchase. Seller trust, offer rate, liquidation pressure and probability of closure are assumptions. Closure and liquidation are separate scenario inputs, not statistically identified from a single observed shop.

The buyer and removal policy use softmax over alternatives. In the seller module, perceived risk is prior risk times (1 - assurance × trust × .85), overridden to .90 for pre-purchase research. These scores are illustrative, not reported risk estimates. Sequential probabilities are conditional on reaching earlier gates. The fish model uses local neighboring habitat cells, a hunger state, cover/flow/exposure weights, activity by day/night, an encounter hazard and a random escape calculation. The simulator knows the complete grid; the fish does not. The fish's burst speed, sensory warning time and latency are scenario variables, not measurements of this individual. Temperature modifies burst speed and direct mortality. Competing causes are assigned in code order; event order and hazard specification affect cause shares.

Weather is synthetic: an autoregressive daily anomaly plus a seasonal cycle, an optional severe spell and lagged water temperature. The historical severe cold-spell count (14 over 65 years) is used as a simplified seasonal event prior. Air temperature does not equal water temperature. The +1.5°C warming default is hypothetical, not a verified ECMWF forecast or ENSO observation. Actual December 2026 weather, winter outlook, local hydrology and species thermal tolerance would require verification before publishing numerical claims. All other biological and economic coefficients are invented. The model cannot tell whether this individual survived.

## Optional research priority

1. Verify identification and native range, local bird records and fish community.
2. Verify the historical cold-spell definition/count and current ENSO/ECMWF forecasts; obtain local water temperature if ever pursuing a real forecast.
3. Seek species-specific cold tolerance, shelter use, nocturnal behavior and escape performance.
4. Separate shop closure hazard from perceived liquidation, and estimate customer decision behavior only if collecting data.

For the Substack demonstration, none of these additional data collections is required if the work is clearly described as toy mechanism exploration.
