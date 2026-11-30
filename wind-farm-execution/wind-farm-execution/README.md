# Wind Farm Project Execution & Logistics

**Independent simulated 100 MW Canadian onshore wind farm case study. Not a SEGULA or actual client project.**

## Relevant academic foundation — actual completed work

Bachelor's final year project, **3Ds — Design, Development, and Deployment of a Vertical Axis Wind Turbine Prototype for Sustainable Urban Energy Generation** (Jan–Jun 2020). Designed in AutoCAD, repurposed steel drum blades, adjusted blade positions and deployed a prototype that produced a reported **12 V output**. Voltage is not an output-power or efficiency measurement; no unverified energy yield is claimed. This real project is distinct from the simulated utility-scale horizontal-axis wind farm below.

## Case study scenario

- 20 horizontal-axis turbines × 5 MW = **100 MW** installed nameplate capacity.
- Illustrative 24-month delivery programme.
- **CAD 210 million** total assumed CAPEX, allocated across engineering, equipment, construction, transport and commissioning.
- 35% illustrative capacity factor -> **306,600 MWh/year** before additional yield adjustments.
- Equipment trips: 60 blades + 60 tower sections + 20 nacelles + 20 hubs = **160 oversized / heavy deliveries**.
- Nominal erection workload: 20 turbines × 5 days/turbine ÷ 2 independent crews = **50 days** absent weather, access or sequencing losses.

## Financial screening

At CAD 85/MWh and CAD 4.5M annual O&M:
- Annual gross revenue: CAD 26.061M.
- Annual operating margin before financing/tax: CAD 21.561M.
- Simple capex/operating-margin ratio: ~9.74 years. This is **not** a project-finance NPV or true payback model.

## Deliverables

- `index.html`: interactive scheduling, logistic risk and scenario analysis dashboard.
- `transport_manifest.csv`: indicative shipment demand and technical route checks.
- `milestones.csv`: phase-level schedule / assumed budget.
- `risk_register.csv`: risks, likelihood, severity and mitigation.
- `analysis.py`: reproducible annual yield and financial calculations.

## Limitations

No GIS route assessment, OEM mass/dimensions, turbine power curve, wind resource model, energy-yield certification, structural checks, heavy-lift permit, safety certification or grid connection engineering. All cost, duration, capacity factor and transport assumptions are illustrative.

## External context

- SEGULA wind project logistics roles in Canada: https://emplois.ca.indeed.com/viewjob?jk=d94c7ba753882c82
- SEGULA Canadian engineering activities: https://canada.segulatechnologies.com/en/
