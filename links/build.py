import json,re,sys,importlib
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import decisions as D
ROOT='/workspace/scholars-atlas'
S={s['id']:s for s in json.load(open(ROOT+'/scholars.json'))}
C=json.load(open('/workspace/scholars-atlas/links/cands2.json'))
FLAG={i for i,s in S.items() if re.match(r"Outside the atlas['’]s strict Athar",s.get('notes') or '')}
txt={}
def T(x):
    if x not in txt: txt[x]=re.sub(r'\s+',' ',open(f'{ROOT}/sources/ent_{x}.txt',encoding='utf-8').read())
    return txt[x]
def clip(s):
    s=s.strip(' ،,-')
    if len(s)>300:
        s=s[-298:]; s='… '+s[s.find(' ')+1:]
    return s
links={}
def widen(e):
    # re-locate the extracted passage and give it the words before the marker and the end of the list item
    t=T(e['found_in']); core=e['ctx']; i=t.find(core)
    if i<0: return clip(core)
    a=max(0,i-70); a=t.rfind(' ',0,a)+1 if t.rfind(' ',0,a)>=0 else a
    b=i+len(core)
    other=e.get('other')
    if other:
        from pats import P
        ends=[mm.end() for pp in P[other] for mm in re.finditer(pp,core)]
        if ends: b=i+max(ends)
    m=min([x for x in [t.find('،',b),t.find('.',b),b+60] if x>=0])
    if m==b+60: m=t.rfind(' ',b,m) if t.rfind(' ',b,m)>b else m
    
    return clip(t[a:m])
for i in D.V:
    c=C[i]; e=dict(c['ev'][0]); e['other']=c['student'] if e['found_in']==c['teacher'] else c['teacher']
    links[(c['teacher'],c['student'])]=dict(found_in=e['found_in'],ar=widen(e))
for i,a,b in D.FLIP:
    e=dict(C[i]['ev'][0]); e['other']=a if e['found_in']==b else b; links[(a,b)]=dict(found_in=e['found_in'],ar=widen(e))
miss=[]
for a,b,f,rx in D.ADD:
    t=T(f); m=re.search(rx,t)
    if not m: miss.append((a,b,f,rx)); continue
    s0=max(0,m.start()-120); s0=t.rfind(' ',0,s0)+1 if s0>0 else 0
    e0=min(len(t),m.end()+60); e1=t.find(' ',e0); e0=e1 if e1>0 else len(t)
    links[(a,b)]=dict(found_in=f,ar=clip(t[s0:e0]))
assert not miss, miss
XC={}
for a,b,f,c,rx in getattr(D,'ADDX',[]):
    t=re.sub(r'\s+',' ',re.sub(r'PageV\d+P\d+|ms\d+|~~|#+','',open(f'{ROOT}/{f}',encoding='utf-8').read())); m=re.search(rx,t); assert m,(a,b)
    s0=max(0,m.start()-120); s0=t.rfind(' ',0,s0)+1 if s0>0 else 0
    e0=min(len(t),m.end()+80); e1=t.find(' ',e0); e0=e1 if e1>0 else len(t)
    links[(a,b)]=dict(found_in=b,ar=clip(t[s0:e0])); XC[(a,b)]=c
import json as _j, os as _o
WEB=_j.load(open(f'{ROOT}/links/web_links.json',encoding='utf-8')) if _o.path.exists(f'{ROOT}/links/web_links.json') else []
XW={}
for w in WEB:
    k=(w['teacher'],w['student'])
    if k in links: continue          # keep the classical/entry-based evidence when it exists
    links[k]=dict(found_in='x:web:'+w['key'],ar=w['quote_ar']); XC[k]=w['source']+' — '+w['url']; XW[k]=w.get('note')
for k in getattr(D,'DROP',set()): links.pop(k,None)
out=[]
for (a,b),v in sorted(links.items()):
    assert a in S and b in S and a not in FLAG and b not in FLAG and a!=b,(a,b)
    src=S[v['found_in']]['source'] if v['found_in'] in S else {'citation':XC[(a,b)]}
    cite=XC.get((a,b)) or re.sub(r'\s*\((not accessed)\)','',src['citation'])
    out.append(dict(teacher=a,student=b,found_in=v['found_in'],cite=cite,evidence_ar=v['ar'],note=D.NOTE.get((a,b)) or XW.get((a,b))))
# reciprocal / sanity
pairs={(o['teacher'],o['student']) for o in out}
mut=[p for p in pairs if (p[1],p[0]) in pairs]
print('links',len(out),'mutual',mut)
json.dump(out,open(ROOT+'/links.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
deg=Counter([o['teacher'] for o in out]+[o['student'] for o in out])
print('scholars with links',len(deg),'of',len([s for s in S if s not in FLAG]))
print('no links:',sorted(s for s in S if s not in FLAG and s not in deg))
