"""Dispatch simulated repair carts to joints, subject to travel and service time."""
import json,argparse
from pathlib import Path

def dispatch(d,source,fleet,travel,service):
    events=sorted((t,i,j) for i,row in enumerate(d[source]) for j,t in enumerate(row) if t is not None)
    carts=[(0,0)]*fleet
    miles=0
    done={}
    for tick,i,j in events:
        offers=[(max(tick,free)+abs(i-pos)*travel,abs(i-pos),c) for c,(free,pos) in enumerate(carts)]
        arrival,dist,idx=min(offers)
        miles+=dist
        carts[idx]=(arrival+service,i)
        done[i,j]=arrival+service
    faults={(i,j):t for i,row in enumerate(d['truth']) for j,t in enumerate(row) if t is not None}
    finish=[min(128,done.get(key,128))-t for key,t in faults.items()]
    return sum(max(0,v) for v in finish)/10, sum(done.get(k,999)<=128 for k in faults),miles,len(done.keys()-faults.keys())

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--carts',type=int,default=4)
    p.add_argument('--travel',type=int,default=1)
    p.add_argument('--service',type=int,default=10)
    a=p.parse_args()
    if a.carts<1 or min(a.travel,a.service)<0:p.error('invalid fleet parameters')
    for dataset in ['drift','mixed']:
        d=json.loads(Path(__file__).with_name(dataset+'.json').read_text())
        for mode in ['TabPFN','rule']:
            print(dataset,mode,'unserved seconds / repairs / travel / false work orders',dispatch(d,mode,a.carts,a.travel,a.service))
