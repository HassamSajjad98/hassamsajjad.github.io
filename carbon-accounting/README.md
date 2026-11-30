# Corporate Carbon Accounting & Supplier Decarbonisation
Independent synthetic engineering portfolio case study. French impeller plant, 50,000 units/year, 2026 base year, operational control. Not a verified GHG inventory or a claim of actual employer results.

## Run
Open index.html in a browser (no server required). Edit activity.csv, factors.csv and actions.csv, run `python analysis.py` then `python build_dashboard.py` to regenerate the dashboard. Python standard library only.

## Accounting
Emissions = activity × kg CO2e per unit / 1000. Scope 1 combustion and leakage; Scope 2 location-based generation; selected Scope 3 categories 1–7, 9 and 12. Category 1 uses synthetic supplier PCFs, physical average factors and a spend proxy for services. No actual hybrid implementation. Category 4 inbound and category 9 customer-paid outbound separated from cradle-to-gate goods factors. Category 3 upstream energy excludes direct combustion and generation. All factors are illustrative, not extracted official values; GWP basis and factor vintages require validation. Scope 2 market-based data unavailable. Categories 8, 10, 11, 13, 14, 15 not quantified: applicability and materiality require screening. Sold impellers are intermediate motor-driven products; indirect use phase may be material and is explored separately, not silently treated as zero. End-of-life proxy excludes recycling credits. No offsets or avoided emissions deducted. Capital equipment is counted in purchase year, not depreciated. Baseline assumes all equipment purchased in 2026; 2030 comparison holds capital purchases constant for like-for-like illustration.

## Data and supplier strategy
Steel input 1,054,882 kg; purchased hubs 50,000; steel scrap 158,232 kg. Maturity scores 1–5 synthetic: 1 no inventory, 2 basic awareness, 3 inventory, 4 product data/action plan, 5 verified progress. High impact threshold 250 t, mature threshold 4. High impact/low maturity: workshops and data collection; high impact/high maturity: joint reductions; lower impact/low maturity: scalable questionnaires; lower impact/high maturity: monitor. Synthetic supplier PCF coverage by emissions is (1540+275)/2435.8348 = 74.51%; actual verified coverage is zero. Supplier questionnaire: product ID, reporting year, kg CO2e/unit, functional unit, boundary, geography, energy mix, allocation, GWP method, verification, uncertainty, reduction plan and evidence. Validate against procurement quantities and reconcile units. No supplier corporate totals used as product factors.

## Scenario and MACC
Each action targets a distinct activity row, reduction fraction times baseline emissions. Net annual cost is an illustrative annualised cost minus savings; MACC = net annual cost / annual t CO2e avoided. Negative cost denotes savings. No interactions assumed; cross-category effects (including upstream energy) not credited. Scenario is constant activity, not a forecast or SBTi target. Target 30% by 2030; gap remains after all listed actions. Factor changes require evidence. No claim of actual savings.

## Use-phase sensitivity
Illustrative indirect use-phase attribution: 50,000 sold impellers × 3 kW associated system electricity × 2,000 h/year × 10 years × 0.05 kg CO2e/kWh × attribution share. Default 10% gives 15,000 t CO2e over lifetime of annual sales cohort, separately from screened inventory. Attribution, duty, lifetime and geography are unvalidated; no claim of correct allocation.

## References (methodology and candidate factor sources, not numerical provenance)
- https://ghgprotocol.org/corporate-standard
- https://ghgprotocol.org/scope-3-calculation-guidance-2
- https://ghgprotocol.org/scope-2-guidance
- https://base-empreinte.ademe.fr/
- https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2025
