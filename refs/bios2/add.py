import json,sys,os
f='/home/claude/scholars-atlas/refs/bios2/out_M1.json'
def add(o):
    L=json.load(open(f)) if os.path.exists(f) else []
    L=[x for x in L if x['id']!=o['id']]+[o]
    order=json.load(open('/home/claude/scholars-atlas/refs/bios2/batches.json'))['M1']
    L.sort(key=lambda x:order.index(x['id']))
    json.dump(L,open(f,'w'),ensure_ascii=False,indent=1)
