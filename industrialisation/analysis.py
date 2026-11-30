import csv, json, random, heapq, statistics
from pathlib import Path
ROOT=Path(__file__).parent
with (ROOT/'stations.csv').open() as f: stations=list(csv.DictReader(f))
T=225000; demand=50000

def simulate(config, seed, arrival=4.5):
    rng=random.Random(seed); warm=4500; end=18000
    servers=[[0.0]*int(s[config]) for s in stations]; [heapq.heapify(x) for x in servers]
    completed=0; flow=[]; waits=[0.0]*len(stations); count=0; arrivals=0
    events=[(k*arrival,k,0,k*arrival,[]) for k in range(int(end/arrival))]; heapq.heapify(events)
    while events:
        t,k,i,entry,ww=heapq.heappop(events)
        if t>=end: break
        if i==0 and warm<=entry<end: arrivals+=1
        if i==len(stations):
            if t>=warm:
                completed+=1; flow.append(t-entry); count+=1
                for j,w in enumerate(ww): waits[j]+=w
            continue
        free=heapq.heappop(servers[i]); start=max(t,free)
        finish=start+float(stations[i]['minutes'])*rng.uniform(.8,1.2)
        heapq.heappush(servers[i],finish); heapq.heappush(events,(finish,k,i+1,entry,ww+[start-t]))
    return {'annual_output':completed/(end-warm)*T,'completed':completed,'arrivals':arrivals,'mean_flow_min':statistics.mean(flow),'mean_wait_min':[w/count for w in waits]}

def summary(config):
    caps=[T*int(s[config])/float(s['minutes']) for s in stations]
    runs=[simulate(config,k) for k in range(20)]
    return {'capacity':min(caps),'bottleneck':stations[caps.index(min(caps))]['station'],'station_capacities':caps,'annual_output':statistics.mean(r['annual_output'] for r in runs),'output_min':min(r['annual_output'] for r in runs),'output_max':max(r['annual_output'] for r in runs),'mean_flow_min':statistics.mean(r['mean_flow_min'] for r in runs),'waits':[statistics.mean(r['mean_wait_min'][i] for r in runs) for i in range(len(stations))]}

def cost(volume=50000,steel=1.5, scrap=.15, wage=28):
    net=19.336-1.403; raw=net/(1-scrap); material=raw*steel+8-(raw-net)*.25
    variable=material+sum(float(s['minutes']) for s in stations)/60*wage+4+2.5
    fixed=180000; capex=sum(int(s['improved'])*float(s['equipment_eur']) for s in stations)+90000
    return {'material':material,'variable':variable,'fixed':fixed,'capex':capex,'cash_unit':variable+fixed/volume,'full_unit':variable+(fixed+capex/7)/volume,'annual_cash':variable*volume+fixed,'annual_depreciation':capex/7}
if __name__=='__main__':
    m={'baseline':summary('baseline'),'improved':summary('improved'),'cost':cost()}; (ROOT/'metrics.json').write_text(json.dumps(m,indent=2)); print(json.dumps(m,indent=2))
