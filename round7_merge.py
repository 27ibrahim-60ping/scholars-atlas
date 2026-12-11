
import re
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
a=s.index('const ALIAS: Record<string, string> = {'); b=s.index('};',a)+2
m={}
for k,v in re.findall(r'^\s*"?([a-z0-9-]+)"?:\s*"(.*)",?$',s[a:b],re.M):
    m[k]=' '.join(dict.fromkeys((m.get(k,'')+' '+v).split()))
m['ibn-qayyim']=(m['ibn-qayyim']+' Ibn Qayim Qayyim').strip()
body=',\n'.join('  %s: "%s"'%(k,v) for k,v in m.items())
s=s[:a]+'const ALIAS: Record<string, string> = {\n'+body+',\n};'+s[b:]
open(p,'w').write(s)
print(len(m)); print(body)
