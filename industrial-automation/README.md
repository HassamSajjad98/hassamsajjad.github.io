# Automated automotive washing & drying system
Independent conceptual portfolio case study. The scope is dryer mechanical and controls integration; wash and inspection are interfaces. Not a commissioned installation, detailed wiring design or validated safety system.

## Design basis
60 vehicles/h; 8 m pitch; 5.2 m vehicle; 8 m/min conveyor; 8 m tunnel. A point travels through in 60 s, complete vehicle passage is 99 s. Three point zones each serve two blowers, with 65% occupancy in steady flow. Side / overhead / side. No drying quality claim: the 35 m/s minimum velocity is illustrative.

Per blower: 2.2 m³/s, 0.055 m² effective area, 40 m/s, 1.2 kg/m³ air, 960 Pa dynamic pressure + assumed 440 Pa losses = 1400 Pa, 68% fan efficiency, 4.529 kW shaft. 20% margin gives 5.435 kW; candidate 7.5 kW motor. Nameplate total 45 kW, not operating demand. Illustrative motor nameplate current 14 A at 400 V, efficiency 0.91, PF 0.85; not VFD input current or protection sizing.

## Energy model
Six blowers at design shaft load / 0.90 combined efficiency = 30.196 kW input. At 4000 h/y baseline 120784 kWh. Active speed 90%, idle 50%, duty 65%; ideal cubic scaling gives 62518 kWh, 58266 kWh saved (48.24%), EUR 10488 at 0.18 EUR/kWh; 2913 kg CO2e at illustrative 0.05 kg/kWh. Excludes auxiliary loads and transients, assumes constant efficiency and equal drying quality (unvalidated). Full-speed baseline is a hypothetical comparator. No investment cost or ROI claimed.

## Run
Open index.html in any modern browser; Start, Pause, Inject drive fault, Acknowledge, explicit Start. Slider changes affect simulated speed and annual scenario. Simulation clock 10x; cars continue entering every 60 simulated seconds, and exit after rear clears tunnel. Three zone commands, two blowers per zone. Energy integrates simulated running time only. Steady annual model differs from startup transient. No automatic restart after fault acknowledgment in browser. Reset clears simulation only.

`python analysis.py` regenerates metrics.json (standard library). `python generate_cad.py` regenerates gantry.step (CadQuery required). CAD is a simplified envelope model of conveyor, posts, crossbeams, blowers and nozzles, no structural sizing, fasteners, shaft, detailed ducting or fabrication geometry. Layout and architecture SVGs are conceptual. sequence.st is illustrative IEC-style Structured Text, not compiled or deployed; it is a simplified counterpart to browser simulation, not identical source. Real logic needs edge detection, diagnostics, timers, safe restart, validated safety functions, communication and commissioning design.

## FAT / SAT proposal
FAT: verify sensor mapping, speed commands, normal start/stop, fault latch, reset without automatic restart, conveyor handshakes, loss of signals and drive diagnostics in a suitable test environment. SAT: verify actual clearances, vibration, noise, electrical installation, independent safety validation, measured airflow/pressure, drying quality across vehicle types, takt and measured energy. No physical FAT/SAT performed. FMEA scores are illustrative, not a safety risk assessment.
