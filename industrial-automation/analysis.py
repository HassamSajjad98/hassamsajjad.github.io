"""Conceptual sizing and energy model; standard library only."""
import json, math
from pathlib import Path
Q=2.2; area=.055; rho=1.2; losses=440; eta=.68; drive=.90
velocity=Q/area; pressure=.5*rho*velocity**2+losses
shaft=Q*pressure/eta/1000; motor=7.5
pitch=8; length=5.2; takt=60; hours=4000; active=.9; idle=.5
fraction=length/pitch; base=6*shaft/drive*hours
optimized=base*(fraction*active**3+(1-fraction)*idle**3)
results=dict(flow_per_blower_m3s=Q,nozzle_velocity_ms=velocity,pressure_pa=pressure,shaft_kw=shaft,motor_rating_kw=motor,shaft_with_20pct_margin_kw=1.2*shaft,conveyor_m_min=pitch*60/takt,vehicle_rate_h=3600/takt,zone_occupancy=fraction,point_residence_s=takt,whole_vehicle_passage_s=(8+length)/(pitch/takt),reference_kwh=base,controlled_kwh=optimized,saved_kwh=base-optimized,saving_pct=100*(1-optimized/base),saved_eur=(base-optimized)*.18,avoided_kg=(base-optimized)*.05,estimated_motor_current_a=motor*1000/(math.sqrt(3)*400*.91*.85),active_nozzle_velocity_ms=velocity*active)
assert shaft*1.2<motor and length<pitch and velocity*active>=35
if __name__=='__main__':
 print(json.dumps(results,indent=2)); Path(__file__).with_name('metrics.json').write_text(json.dumps(results,indent=2))
