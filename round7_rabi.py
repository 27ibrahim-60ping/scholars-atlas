
import json
CP='/workspace/scholars-atlas/canvas_round3.tsx'
src=open(CP).read()
i=src.index('const D:'); j=src.index('\n',i); line=src[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
new='Source is al-Muʿjam al-Jāmiʿ, an online compilation. A question put to him on 8 Jumādā al-Ākhirah 1424 is recorded as asked “in his house in Makkah”, so Makkah is marked as a place where he lived for a period.'
for s in E['S']:
    if s['i']=='rabi': s['nt']=new
newline=line[:line.index('=')+1]+' '+json.dumps(E,ensure_ascii=False,separators=(',',':'))+(';' if line.rstrip().endswith(';') else '')
src=src[:i]+newline+src[j:]
open(CP,'w').write(src)
SP='/workspace/scholars-atlas/scholars.json'
S=json.load(open(SP))
for s in S:
    if s['id']=='rabi': s['notes']=new
json.dump(S,open(SP,'w'),ensure_ascii=False,indent=1)
print('ok')
