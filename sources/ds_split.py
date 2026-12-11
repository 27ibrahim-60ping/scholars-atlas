import re,json,sys
sys.path.insert(0,'/workspace/scholars-atlas/sources')
from shf import get
ents=[];cur=None
for i in range(7650,7842):
    p,t=get(3055,i)
    for line in t.split('\n'):
        l=line.strip()
        if not l: continue
        if len(l)<75 and re.search(r'(رحمه|رحمهما|رحمهم) الله( تعالى)?\]?$|حفظه الله\]?$',l) and not l.startswith('هو'):
            cur=dict(head=l,page=int(p),text=''); ents.append(cur); continue
        if cur: cur['text']+=l+'\n'
json.dump(ents,open('/workspace/scholars-atlas/sources/ds_ents.json','w'),ensure_ascii=False,indent=0)
for k,e in enumerate(ents): print(k,e['page'],e['head'],len(e['text']))
