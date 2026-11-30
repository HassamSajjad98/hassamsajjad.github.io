# CF-560 Industrialisation — Project 05
Independent simulated case study for the 560 mm steel impeller from Project 03. Not a validated production plan.

## Define and plan
Demand 50,000 gross units/year; 250 days, two 450-minute net shifts, 225,000 scheduled minutes. Takt 4.5 min. Purchase machined hubs; cut, form, weld, finish, balance and inspect internally. No housing or motor included. Times are assumed per impeller, including batch-equivalent processing; no separate setup, transport, breakdowns, rejects or rework. All costs illustrative, EUR excluding VAT.

## Capacity and simulation
Baseline one machine per stage; improved parallel forming, welding and balancing. Each stage has dedicated identical servers, unlimited FIFO buffers and deterministic arrivals every 4.5 minutes. Processing times independent uniform ±20% of nominal. Python models completion events using server availability heaps; 20 seeds, 20 net production days per run, first 5 days excluded. Output annualised over remaining 15 days; lead times include queueing. Baseline is overloaded, so lead time is horizon-dependent and not steady-state. Improved theoretical capacity 53,571/year; simulated throughput approximately 49,998/year, demand-limited. No yield or downtime beyond scheduled breaks: a 95% good yield would reduce theoretical good capacity to about 50,893 before unscheduled downtime; verify margin before committing.

## Economics
Steel net mass excluding purchased hub 17.933 kg; 15% input scrap, steel €1.50/kg, scrap credit €0.25/kg, purchased hub €8. Direct labour €28/hour at one active operator per station, 33.5 work minutes per unit; energy and consumables €4, packaging €2.50. Fixed cash overhead €180k/year; CAPEX €600k including €90k installation and tooling. Seven-year straight-line depreciation, zero residual; no financing, taxes or working capital. Direct labour is productive time allocation, not full shift payroll; validate staffing and idle-time absorption. Default 50k units costs €64.59 cash/unit and €66.30 including depreciation. No claimed payback without a comparison investment or selling price; illustrative make-or-buy analysis uses a like-for-like outsourced finished impeller price of €82, assumed, not a quotation. Annual cash saving vs buying = (82 − cash unit cost) × volume; simple payback CAPEX / savings, excluding transition and financing. Baseline is not a viable 50k line.

## Layout and control
See layout.svg, pfmea.csv and control_plan.csv. Layout is schematic, not to scale; buffers, guarding, extraction, utilities and pedestrian routes require detailed design. Validate cycle times, weld procedure, balancing acceptance, gauge R&R, supplier capacity, prototype qualification, actual equipment quotations, labour staffing and run-at-rate before launch. The PFMEA scores are illustrative; severity must also be considered independently of RPN.

## Reproduce
Run `python analysis.py` (standard library only) to regenerate metrics.json. Open index.html locally or publish all files to GitHub Pages. Dashboard embeds the initial simulation metrics; capacity and economics controls recalculate analytically, not a new stochastic simulation. To refresh after changing stations, run `python build_dashboard.py` after analysis.py.
