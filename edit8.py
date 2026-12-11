
import re
p='canvas_round3.tsx'
s=open(p).read()
lines=s.split('\n')
F=1.13
def sc(num):
    v=round(float(num)*F,1)
    return ('%g'%v)
changed=0
for i,l in enumerate(lines):
    if i<4 and len(l)>10000: continue
    if 'base64' in l[:300]: continue
    def f1(m):
        global changed
        changed+=1
        return m.group(1)+sc(m.group(2))
    l2=re.sub(r'(fontSize: )(\d+(?:\.\d+)?)',f1,l)
    l2=re.sub(r'(fontSize=\{)(\d+(?:\.\d+)?)(\})',lambda m: m.group(1)+sc(m.group(2))+m.group(3),l2)
    # label size bases
    l2=l2.replace('const fs = (o.strong ? 14.5 : o.n >= 8 ? 13.5 : o.n >= 3 ? 12.5 : 11.5) * u;','const fs = (o.strong ? 16.4 : o.n >= 8 ? 15.3 : o.n >= 3 ? 14.1 : 13) * u;')
    lines[i]=l2
open(p,'w').write('\n'.join(lines))
print(changed)
