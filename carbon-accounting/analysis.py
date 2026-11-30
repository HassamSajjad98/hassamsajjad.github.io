import csv,json,pathlib
P=pathlib.Path(__file__).parent
def read(name):
    with (P/name).open() as f:return list(csv.DictReader(f))
factors={r['id']:r for r in read('factors.csv')}
rows=read('activity.csv'); totals={}; suppliers=[]
for r in rows:
    f=factors[r['factor']]; assert r['unit']==f['unit']; e=float(r['quantity'])*float(f['kgco2e_per_unit'])/1000
    r['tonnes']=e; totals[r['scope']]=totals.get(r['scope'],0)+e
    if r['category']=='1':suppliers.append(r)
actions=read('actions.csv'); byid={r['id']:r for r in rows}
for a in actions:
    a['abatement']=byid[a['activity_id']]['tonnes']*float(a['reduction_pct'])/100
    a['macc']=float(a['annual_net_cost_eur'])/a['abatement']
assert len({a['activity_id'] for a in actions})==len(actions)
base=sum(totals.values()); abatement=sum(a['abatement'] for a in actions)
result=dict(totals=totals,baseline=base,abatement=abatement,remaining=base-abatement,rows=rows,suppliers=suppliers,actions=actions,category1=sum(r['tonnes'] for r in suppliers))
(P/'metrics.json').write_text(json.dumps(result,indent=2)); print(json.dumps({k:v for k,v in result.items() if k not in ('rows','suppliers','actions')},indent=2))
