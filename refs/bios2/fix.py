import json
f='out_M1.json'
def fix(i,reps,**kw):
    L=json.load(open(f))
    for o in L:
        if o['id']==i:
            for a,b in reps:
                assert a in o['bio'],a[:40]
                o['bio']=o['bio'].replace(a,b)
            o.update(kw)
    json.dump(L,open(f,'w'),ensure_ascii=False,indent=1)
