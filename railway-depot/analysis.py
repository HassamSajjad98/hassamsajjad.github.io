"""Illustrative rail depot project sizing: Python 3 standard library only."""
FLEET=40; BAYS=6; DAYS=250; PRODUCTIVE_HOURS=7
PLAN=[("Routine",4,10),("Corrective",2,18),("Major",1,40)]
annual_workload=sum(FLEET*events*hours for _,events,hours in PLAN)
annual_capacity=BAYS*DAYS*PRODUCTIVE_HOURS
utilization=annual_workload/annual_capacity
mtbf=1200; mttr=5
intrinsic_availability=mtbf/(mtbf+mttr)
phase_budgets=[900000,1200000,2400000,4600000,3100000,1300000,900000,600000]
assert sum(phase_budgets)==15_000_000
assert annual_workload==4640
print(f"Workload: {annual_workload:,} bay-hours/year")
print(f"Annual bay capacity: {annual_capacity:,} bay-hours")
print(f"Average nominal bay utilization: {utilization:.1%}")
print(f"Illustrative intrinsic asset availability: {intrinsic_availability:.2%}")
print("Note: fleet availability is not inferred from depot bay utilization.")
