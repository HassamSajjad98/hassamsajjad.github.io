# Railway Depot Engineering & Commissioning Management

**Independent simulated engineering case study — not a SEGULA, client, or Pakistan Railways project.**

## Professional context

The author previously worked in Pakistan Railways locomotive and carriage workshops, with exposure to maintenance and commissioning activities. This prior experience motivates the scope, but no employer drawings, production data or confidential documents were reused.

## Scenario

Design and deliver an illustrative light rail depot for a 40-vehicle fleet, 6 maintenance bays, **CAD 15 million** investment and 18-month project programme.

## Model

- 4 routine inspections per vehicle/year × 10 bay-hours
- 2 corrective visits per vehicle/year × 18 bay-hours
- 1 major service per vehicle/year × 40 bay-hours
- Total 116 bay-hours per vehicle/year; **4,640 bay-hours/year** for 40 vehicles.
- 6 bays × 250 days × 7 productive hours = **10,500 nominal bay-hours/year**.
- Nominal average utilisation = **44.19%**. This aggregate calculation does not represent bay-specific loads, equipment failures or actual dispatch reliability.
- Separately illustrated RAM formula: MTBF/(MTBF+MTTR) for MTBF=1,200h and MTTR=5h = **99.59% intrinsic availability**. Not a fleet availability claim.

## Deliverables

- `index.html` interactive depot planning and project management dashboard (no external dependencies)
- `maintenance_plan.csv`, `milestones.csv`, `risk_register.csv`, `commissioning.csv`
- `analysis.py` reproducible baseline calculations

## Methodological boundaries

Conceptual RAMS consideration inspired by EN 50126-1; no compliance, safety case, approval, commissioning, or formal railway certification is claimed. Layout geometry, maintenance intervals, CAPEX and test gates are simulated assumptions. Do not use for operation or safety design.

## Relation to recruiting

The case study demonstrates multidisciplinary coordination relevant to rail workshop, fleet maintenance, testing and industrial project delivery. It is not affiliated with SEGULA Technologies.

## References

- SEGULA rail careers / expansion: https://germany.segulatechnologies.com/en/news/rail-industry-segula-technologies-launches-three-global-centres-of-excellence/
- EN 50126 RAMS reference (Metrolinx hosted): https://assets.metrolinx.com/image/upload/v1737990540/Documents/Engineering/BSI_Standard_Railway_Acpplications_-_The_Specification_and_Demonstration_of_RAMS.pdf
