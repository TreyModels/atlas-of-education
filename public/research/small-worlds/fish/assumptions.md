# Model ledger

## Reported observations and recollections

- Childhood: father's large marine aquarium with coral, anemones and tropical fish. In Hong Kong: dog during relatively stable residence, aquarium experience, and a successful planted shrimp system around 2020 after moving into a smaller home. Shrimp reproduced over roughly two generations. Preference for shrimp remains high.
- Guangzhou: initially a one-year contract and uncertain stay; concern about abandoning a reproducing colony; local store did not have the desired shrimp and online live-animal supply was not yet apparent. Original pet budget roughly ¥50.
- Street vendor, near McDonald's, bicycle and roughly twenty bettas. Blue fish plus miniature container roughly ¥10. The package appeared to promise little effort and no upfront tank investment. First betta lived roughly three months. Exact cause of death unknown; small water volume, waste, water changes, infection and thermal stress are plausible explanations, not diagnoses.
- Replacement betta, complete tank roughly ¥95 on Taobao; ¥25 thermostatic heater; ¥30 cleaner visit with a feeding during a Cambodia trip. The tank's exact size, stocking density, maintenance and water chemistry are unknown. Long lighting hours partly for warmth; algae developed. An intervention was sought.
- Snails were not found on Taobao during the search; the neighborhood fish shop offered an algae eater instead. Buyer asked whether another fish could be housed with a betta. Seller assured compatibility, reportedly citing speed. Research after purchase identified adult size and aggression risks. Chasing observed. The fish was removed. The shop was closed and appeared to be converting to a lottery outlet. Seller's intent to liquidate is the buyer's interpretation, not independently established.
- Initial low affection for algae eater (slightly above a cockroach in the buyer's analogy), contemplation of flushing, moral discussion, attempted return, e-bike, container with hole, familiar waterway, avoided extra travel/stairs, selected bridge release point, fish seen swimming after impact. Betta remained home.
- Likely Longdong/Chebei Yong vicinity; exact release point, depth, water chemistry, fish identity beyond presumed Chinese algae eater, actual drop height, predators at the bridge and later fate unknown. The name does not establish that it belongs in Guangzhou. Aquarium release can introduce disease or cause ecological harm, and should not be treated as best practice.

## Computational boundaries

The model is conditional on the vendor encounter and prior history. It uses an invented preference policy rather than assigning probabilities to childhood or marriage. Availability gates determine which pets enter the perceived choice set. The prior budget is ¥50, the post-loss budget default ¥120 is an invented willingness-to-spend parameter, and the observed aquarium price is ¥95. Shrimp setup cost ¥180 is invented. Independent research changes perceived compatibility risk before purchase. Seller trust, offer rate, liquidation pressure and probability of closure are assumptions. Closure and liquidation are separate scenario inputs, not statistically identified from a single observed shop.

The buyer and removal policy use softmax over alternatives. In the seller module, perceived risk is prior risk times (1 - assurance × trust × .85), overridden to .90 for pre-purchase research. These scores are illustrative, not reported risk estimates. Sequential probabilities are conditional on reaching earlier gates. The fish model uses local neighboring habitat cells, a hunger state, cover/flow/exposure weights, activity by day/night, an encounter hazard and a random escape calculation. The simulator knows the complete grid; the fish does not. The fish's burst speed, sensory warning time and latency are scenario variables, not measurements of this individual. Temperature modifies burst speed and direct mortality. Competing causes are assigned in code order; event order and hazard specification affect cause shares.

Weather is synthetic: an autoregressive daily anomaly plus a seasonal cycle, an optional severe spell and lagged water temperature. The historical severe cold-spell count (14 over 65 years) is used as a simplified seasonal event prior. Air temperature does not equal water temperature. The +1.5°C warming default is hypothetical, not a verified ECMWF forecast or ENSO observation. Actual December 2026 weather, winter outlook, local hydrology and species thermal tolerance would require verification before publishing numerical claims. All other biological and economic coefficients are invented. The model cannot tell whether this individual survived.

## Optional research priority

1. Verify identification and native range, local bird records and fish community.
2. Verify the historical cold-spell definition/count and current ENSO/ECMWF forecasts; obtain local water temperature if ever pursuing a real forecast.
3. Seek species-specific cold tolerance, shelter use, nocturnal behavior and escape performance.
4. Separate shop closure hazard from perceived liquidation, and estimate customer decision behavior only if collecting data.

For the Substack demonstration, none of these additional data collections is required if the work is clearly described as toy mechanism exploration.
