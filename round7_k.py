
import json
SP='/workspace/scholars-atlas/scholars.json'
S=json.load(open(SP))
for s in S:
    if s['id']=='abu-dawud': s['kunyah']='Abū Dāwūd'
json.dump(S,open(SP,'w'),ensure_ascii=False,indent=1)
CP='/workspace/scholars-atlas/canvas_round3.tsx'
src=open(CP).read()
i=src.index('const D:'); j=src.index('\n',i); line=src[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
for s in E['S']:
    if s['i']=='abu-dawud': s['k']='Abū Dāwūd'
    if s['i']=='rabi': print('rabi places', s['pl'])
newline=line[:line.index('=')+1]+' '+json.dumps(E,ensure_ascii=False,separators=(',',':'))+(';' if line.rstrip().endswith(';') else '')
src=src[:i]+newline+src[j:]
open(CP,'w').write(src)
