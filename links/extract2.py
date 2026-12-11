import json,re,sys
sys.path.insert(0,'/home/claude/work/links'); from pats import P
ROOT='/home/claude/scholars-atlas'
d=json.load(open(ROOT+'/scholars.json')); S={s['id']:s for s in d}
FLAG={'abd-al-razzaq','ibn-hazm','bayhaqi','qadi-iyad','ibn-al-jawzi','nawawi','ibn-hajar','suyuti'}
STU=r'(حدث عنه\s*:|حدث عنه|روى عنه\s*:|وعنه\s*:|أخذ عنه|أخذوا عنه|تفقه به|تفقه عليه|تخرج به|تخرج عليه|\[?تلاميذه\]?|تلامذته|من تلاميذه|طلابه|قرأ عليه|تتلمذ عليه|تتلمذ له|درس عليه|انتفع به)'
TEA=r'(حدث عن\s*:|سمع\s*:|سمع من\s*:|روى عن\s*:|وسمع من|سمع من(?=\s)|أخذ عن(?!ه)|أخذ العلم عن|تفقه على(?!ه)|قرأ على(?!ه)|قرأ الفقه على|لازم(?!ه)|تتلمذ على(?!ه)|درس على(?!ه)|\[?مشايخه\]?|\[?شيوخه\]?:|من مشايخه|من شيوخه\s*:|على يد)'
CAVEAT=re.compile(r'^\s*[-،,]?\s*(?:-\s*)?(?:وهم|وهو|وهما|وهؤلاء)?\s*(?:من شيوخه|من أقرانه|أكبر منه|رفيقه|فيما قيل|ولم يصح|ولم نظفر)')
comp=[(k,re.compile(p)) for k,ps in P.items() for p in ps]
def segs(t):
    ms=[(m.start(),m.end(),'student' if m.group(1) else 'teacher',m.group(0)) for m in re.finditer(STU+'|'+TEA,t)]
    out=[]
    for i,(a,b,kind,mk) in enumerate(ms):
        end=len(t)
        dot=t.find('.',b+15)
        if dot!=-1: end=dot
        if i+1<len(ms): end=min(end,ms[i+1][0])
        end=min(end,b+2500)
        out.append((kind,a,b,end,mk))
    return out
cands={}
for x in S:
    if x in FLAG: continue
    try: t=open(f'{ROOT}/sources/ent_{x}.txt',encoding='utf-8').read()
    except FileNotFoundError: continue
    t=re.sub(r'\s+',' ',t)
    for kind,ms,st,end,mk in segs(t):
        seg=t[st:end]
        hits=[]
        for k,rx in comp:
            if k==x or k in FLAG: continue
            for m in rx.finditer(seg): hits.append((m.start(),m.end(),k))
        hits.sort(key=lambda h:(h[0],-(h[1]-h[0])))
        used=[]
        for a,b,k in hits:
            if any(not(b<=ua or a>=ub) for ua,ub,_ in used): continue
            used.append((a,b,k))
        for a,b,k in used:
            after=seg[b:b+40]
            # names followed by a caveat in the same list item
            nxt=seg[b:]; stop=re.search(r'[،,]',nxt)
            item_tail=nxt[:stop.start()] if stop else nxt[:40]
            cav=bool(CAVEAT.match(item_tail)) or bool(re.match(r'\s*-\s*(?:وهم|وهو|وهما)?\s*(?:من شيوخه|من أقرانه|فيما قيل)',nxt))
            t_,s_=(k,x) if kind=='teacher' else (x,k)
            ctx=t[max(st+a-110,ms):st+b+35]
            cands.setdefault((t_,s_),[]).append(dict(found_in=x,marker=mk,ctx=ctx,cav=cav))
rows=[]
for (t_,s_),ev in cands.items():
    dt,ds=S[t_]['death']['ah'],S[s_]['death']['ah']
    chron='?'
    if dt and ds: chron='ok' if (ds-dt)<=110 and (dt-ds)<=60 else 'BAD'
    evs=sorted(ev,key=lambda e:e['cav'])
    rows.append(dict(teacher=t_,student=s_,chron=chron,n=len(ev),allcav=all(e['cav'] for e in ev),ev=evs[:2]))
keep=[r for r in rows if r['chron']!='BAD' and not r['allcav']]
keep.sort(key=lambda r:(r['teacher'],r['student']))
json.dump(keep,open('/workspace/scholars-atlas/links/cands2.json','w'),ensure_ascii=False,indent=1)
print(len(rows),'->',len(keep))
with open('/workspace/scholars-atlas/links/review2.txt','w') as f:
    for i,r in enumerate(keep):
        e=r['ev'][0]
        f.write(f"{i:3d} {r['teacher']}>{r['student']} n{r['n']} [{e['found_in']}|{e['marker']}] …{e['ctx']}…\n")
