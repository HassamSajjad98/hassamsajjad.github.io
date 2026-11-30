"""Illustrative Canadian onshore wind farm feasibility and logistics model.
No external libraries. Not a validated power production or lifting engineering tool.
"""
TURBINES=20
TURBINE_MW=5
CF=0.35
HOURS=8760
CAPEX_CAD=210_000_000
PRICE_CAD_PER_MWH=85
OPEX_CAD_YEAR=4_500_000
TRIPS=TURBINES*(3+3+1+1)
annual_mwh=TURBINES*TURBINE_MW*HOURS*CF
revenue=annual_mwh*PRICE_CAD_PER_MWH
operating_margin=revenue-OPEX_CAD_YEAR
crews=2; install_days_per_unit=5
minimum_erection_days=TURBINES*install_days_per_unit/crews
assert TRIPS==160
assert annual_mwh==306_600
print('Installed capacity:',TURBINES*TURBINE_MW,'MW')
print('Annual energy (simplified):',f'{annual_mwh:,.0f}','MWh')
print('Oversize/heavy loads:',TRIPS)
print('Minimum erection days (ignoring weather/precedence):',minimum_erection_days)
print('Annual gross revenue: CAD',f'{revenue:,.0f}')
print('Annual operating margin before financing & tax: CAD',f'{operating_margin:,.0f}')
print('Gross simple CAPEX / operating margin: ',f'{CAPEX_CAD/operating_margin:.2f}','years')
