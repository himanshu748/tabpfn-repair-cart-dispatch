"""Read a completed Tabby Senses replay, then rebuild the two first-alarm simulations."""
from pathlib import Path
import argparse
import json
import numpy as np

def extract(root,tag):
    out={}
    for name,source in [('TabPFN','replay'),('rule','threshold')]:
        with np.load(root/f'probs_{source}{tag}.npz',allow_pickle=False) as z:
            for key,field in [(name,'probs'),('truth','labels')]:
                rows=z[field].reshape(124,30 if tag else 40,6)>=.5
                alarms=np.where(rows.any(axis=0),rows.argmax(axis=0)+5,None).tolist()
                if key in out and out[key]!=alarms:raise ValueError('Fault labels differ')
                out[key]=alarms
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('replay',type=Path)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    for tag,file in [('-creep','drift.json'),('','mixed.json')]:
        obj=extract(a.replay,tag)
        if a.out:
            a.out.mkdir(exist_ok=True,parents=True)
            (a.out/file).write_text(json.dumps(obj))
        else:
            for directory in ('.',):
                expected=json.loads((Path(__file__).parent/directory/file).read_text())
                if obj!=expected:raise ValueError(directory+'/'+file+' differs')
                print(directory+'/'+file,'verified')
