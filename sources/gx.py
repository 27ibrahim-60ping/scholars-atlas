
import re,sys,json
sys.path.insert(0,'/workspace/scholars-atlas/sources')
from srctool import load,page,clean
spec=json.load(open('/dev/fd/3'))
for id,f,q,n in spec:
    t,pm,st=load(f)
    m=re.search(q,t)
    if not m: print('##',id,'NOTFOUND'); continue
    # entry ends at next numbered entry
    e=re.search(r'\n[^\n]{0,15}\d+ ?- ',t[m.end():m.end()+40000])
    body=t[m.start():m.end()+(e.start() if e else 6000)]
    cb=clean(body)
    open('/workspace/scholars-atlas/sources/ent_%s.txt'%id,'w').write(cb)
    d=[x.group(0)[:120] for x in re.finditer(r'(مات|توفي|وفاته|توفى|ولد|مولده)[^.]{0,70}?سنة ?[^.،]{0,30}',cb)]
    seen=[];[seen.append(x) for x in d if x not in seen]
    print('##',id,page(f,m.start()),'len',len(cb),'|',cb[:n]); print('  D:',' / '.join(seen[:3]))

