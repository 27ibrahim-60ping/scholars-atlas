
import json
for path,key in (('/workspace/scholars-atlas/scholars.json','notes'),):
    S=json.load(open(path))
    for s in S:
        if s['id'] in ('aqil','qurtubi') and s.get(key):
            s[key]=s[key].replace("Added at the user's request (round 7). ","").replace("Added at the user's request (round 7).","")
            print(s['id'],s[key])
    json.dump(S,open(path,'w'),ensure_ascii=False,indent=1)
CP='/workspace/scholars-atlas/canvas_round3.tsx'
src=open(CP).read()
i=src.index('const D:'); j=src.index('\n',i); line=src[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
for s in E['S']:
    if s['i'] in ('aqil','qurtubi') and s.get('nt'):
        s['nt']=s['nt'].replace("Added at the user's request (round 7). ","").replace("Added at the user's request (round 7).","")
        print('page',s['i'],s['nt'])
newline=line[:line.index('=')+1]+' '+json.dumps(E,ensure_ascii=False,separators=(',',':'))+(';' if line.rstrip().endswith(';') else '')
src=src[:i]+newline+src[j:]
open(CP,'w').write(src)
