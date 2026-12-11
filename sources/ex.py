
import json,re,sys
which=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
sel=json.load(open('/workspace/scholars-atlas/sources/siyar_sel_%s.json'%which))
for id in list(sel)[a:b]:
    s=open('/workspace/scholars-atlas/sources/ent_%s.txt'%id).read()
    s=re.sub(r'\(\d+\)|\(ع\)|\*','',s)
    s=re.sub(r'^\$ \d+ - ','',s)
    head=s[:190]
    d=[m.group(0)[:110] for m in re.finditer(r'(مات|توفي|وفاته|توفى|مولده|ولد)[^.]{0,60}?سنة [^.،]{0,40}',s)]
    seen=[];[seen.append(x) for x in d if x not in seen]
    print('##',id,'|',head); print('  D:',' / '.join(seen[:3]))

