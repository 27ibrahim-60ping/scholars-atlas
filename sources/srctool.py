
import re,sys,bisect,json
cache={}
def load(n):
    if n not in cache:
        t=open('/workspace/scholars-atlas/sources/%s.md'%n,encoding='utf8').read()
        pm=[(m.start(),int(m.group(1)),int(m.group(2))) for m in re.finditer(r'PageV(\d+)P(\d+)',t)]
        cache[n]=(t,pm,[x[0] for x in pm])
    return cache[n]
def page(n,pos):
    t,pm,st=load(n); i=bisect.bisect_left(st,pos)
    return (pm[i][1],pm[i][2]) if i<len(pm) else None
def clean(s):
    s=re.sub(r'PageV\d+P\d+|ms\d+|~~|#','',s); s=re.sub(r'\s+',' ',s); return s.strip()
def find(n,q,maxhits=3,ctx=300):
    t,pm,st=load(n); out=[]
    for m in re.finditer(q,t):
        out.append((page(n,m.start()),clean(t[max(0,m.start()-40):m.start()+ctx])))
        if len(out)>=maxhits: break
    return out

