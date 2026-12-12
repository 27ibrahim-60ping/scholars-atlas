import re,json,pickle,sys
sys.path.insert(0,'.')
from locate import Work,rx
from match import N,key,extra
from arnum import years_in
S={s['id']:s for s in json.load(open('/home/claude/scholars-atlas/scholars.json'))}
L=pickle.load(open('loc_all.pkl','rb'))
TI=pickle.load(open('ti.pkl','rb'))
for i,v in TI.items():
    if v: L.setdefault(i,{})['tarikh_islam']={'vol':v[0][0],'page':v[0][1],'line':v[1],'sec':None}
res={}
for w in ['tabaqat','tahdhib','tarikh_baghdad','wafayat','tarikh_islam','bidayah','shadharat']:
    W=Work(w)
    for i,d in L.items():
        e=d.get(w)
        if not e: continue
        s=S[i]; ah=s['death']['ah']
        frag=e['line'][:40]
        p=W.t.find(frag)
        if p<0:
            fr2=re.split(r' # | ~~',e['line'])[0][:40]; p=W.t.find(fr2)
        if p<0: res.setdefault(i,{})[w]=('?',e); continue
        a,b=W.span(p); ent=W.t[p:min(b,p+(400000 if w in ('tahdhib','tarikh_baghdad','tabaqat','wafayat') else 15000))]
        k=key(s['name']['arabic']); parts=list(key.parts)
        nm=' '.join(parts[:2]) if len(parts)>=2 else k
        names=[nm]+[N(x) for x in extra.get(i,[])]
        head=W.t[p:p+260]
        okname=any(rx(n).search(head) for n in names)
        ys=years_in(ent)
        sec=W.sec(p)
        if w=='bidayah':
            from arnum import parse_year
            ms=list(re.finditer(r'ثم دخلت سنة ([^\n\]]{3,60})',W.t[max(0,p-400000):p]))
            sec=None
            if ms:
                y=parse_year(re.split(r' من | من الهجرة|\.|،',ms[-1].group(1))[0]); sec=y
                if y and abs(y+100*round((ah-y)/100)-ah)<=1: sec=ah
        oky=(sec is not None and abs(sec-ah)<=1) or any(abs(y-ah)<=1 or (y<100 and abs(y-ah%100)<=1) for y in ys)
        res.setdefault(i,{})[w]=(('OK' if okname and oky else ('NAME' if not okname else 'YEAR')),e)
pickle.dump(res,open('valid.pkl','wb'))
for i,d in res.items():
    for w,(st,e) in d.items():
        if st!='OK': print(st,i,w,f"{e['vol']}/{e['page']}",e['line'][:70].replace('\n',' '))
print('OK count',sum(1 for d in res.values() for st,_ in d.values() if st=='OK'))
