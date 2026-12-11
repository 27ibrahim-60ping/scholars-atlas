import json,re,sys
sys.path.insert(0,'.'); from pats import P; import decisions as D
ROOT='/home/claude/scholars-atlas'
d=json.load(open(ROOT+'/scholars.json')); S={s['id']:s for s in d}
FLAG={'abd-al-razzaq','ibn-hazm','bayhaqi','qadi-iyad','ibn-al-jawzi','nawawi','ibn-hajar','suyuti'}
C=json.load(open('cands2.json'))
decided={(C[i]['teacher'],C[i]['student']) for i in range(len(C))}  # all reviewed (V or X)
decided|={(a,b) for a,b,_,_ in D.ADD}|{(a,b) for _,a,b in D.FLIP}
comp=[(k,re.compile(p)) for k,ps in P.items() for p in ps]
out=[]
for x,s in S.items():
    if s['source']['key']!='siyar' or x in FLAG: continue
    t=re.sub(r'\s+',' ',open(f'{ROOT}/sources/ent_{x}.txt',encoding='utf-8').read())
    for kind,rx in [('student',r'(حدث عنه|روى عنه|وعنه)\s*(?:من شيوخه)?\s*:'),('teacher',r'(حدث عن|سمع من|سمع|روى عن)\s*:')]:
        m=re.search(rx,t)
        if not m: continue
        seg=t[m.end():m.end()+3500]
        # stop at a full stop followed by narrative (not a continuing list)
        cut=len(seg)
        for mm in re.finditer(r'\.\s',seg):
            nxt=seg[mm.end():mm.end()+14]
            if not re.match(r'(ومن |وب|وفي |وسمع|وارتحل|ثم |وحدث|ومن:)',nxt): cut=mm.start(); break
        seg=seg[:cut]
        peer=None
        pm=re.search(r'ومن أقرانه\s*:',seg)
        hits=[]
        for k,rr in comp:
            if k==x or k in FLAG: continue
            for h in rr.finditer(seg): hits.append((h.start(),h.end(),k))
        hits.sort(key=lambda h:(h[0],-(h[1]-h[0])))
        used=[]
        for a,b,k in hits:
            if any(not(b<=ua or a>=ub) for ua,ub,_ in used): continue
            used.append((a,b,k))
        for a,b,k in used:
            pair=(k,x) if kind=='teacher' else (x,k)
            if pair in decided: continue
            dt,ds=S[pair[0]]['death']['ah'],S[pair[1]]['death']['ah']
            if dt and ds and not((ds-dt)<=110 and (dt-ds)<=60): continue
            tag=' [after ومن أقرانه]' if pm and a>pm.start() else ''
            out.append(f"{pair[0]}>{pair[1]} [{x}|{kind}]{tag} …{seg[max(0,a-90):b+25]}…")
            decided.add(pair)
open('review3.txt','w').write('\n'.join(f'{i:3d} {l}' for i,l in enumerate(out)))
print(len(out))
