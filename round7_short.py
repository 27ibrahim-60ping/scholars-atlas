
import json,re
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
s=s.replace(' "Saladin"','')
i=s.index('const D:'); j=s.index('\n',i); line=s[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
a=s.index('const ALIAS: Record<string, string> = {')
b=s.index('};',a)
merged={}
for m in re.finditer(r'^\s*"?([a-z0-9-]+)"?:\s*"(.*)",?$',s[a:b],re.M):
    merged[m.group(1)]=m.group(2)
added=0
for x in E['S']:
    n=x['n']
    # last two words if starts with ibn, or last word nisbah
    words=n.split()
    short=[]
    for w in words:
        wl=w.replace('al-','').replace('ʿ','').replace('ʾ','')
        if w.startswith('al-') and len(wl)>3: short.append(w[3:])
    if 'ibn' in [w.lower() for w in words]:
        idx=[k for k,w in enumerate(words) if w.lower()=='ibn']
        if idx and idx[-1]+1<len(words):
            short.append(' '.join(words[idx[-1]:]))
    if short:
        merged[x['i']]=' '.join(dict.fromkeys((merged.get(x['i'],'')+' '+' '.join(short)).split()))
        added+=1
body=',\n'.join('  %s: %s'%(json.dumps(k),json.dumps(v,ensure_ascii=False)) for k,v in merged.items())
s=s[:a]+'const ALIAS: Record<string, string> = {\n'+body+',\n}'+s[b+1:]
open(p,'w').write(s)
print(added,len(merged))
