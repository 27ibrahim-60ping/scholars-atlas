import re,json,pickle,sys
sys.path.insert(0,'.')
from match import N,key,extra
from locate import Work,rx
from arnum import years_in
S=json.load(open('/home/claude/scholars-atlas/scholars.json'))
LIM={'tabaqat':240,'tahdhib':330,'tarikh_baghdad':463,'wafayat':681,'tarikh_islam':700,'bidayah':767,'shadharat':1000}
works=sys.argv[1:] or list(LIM)
for w in works:
    out={}
    W=Work(w)
    for s in S:
        ah=s['death']['ah']
        if ah is None or ah>LIM[w]: continue
        k3=key(s['name']['arabic']); tk=list(key.parts)
        k2=' '.join(tk[:3]) if len(tk)>=3 else k3
        keys=[k3]+([k2] if w=='tabaqat' else [])+[N(x) for x in extra.get(s['id'],[])]
        keys=[k for k in dict.fromkeys(keys) if len(k.split())>=3 or len(k)>=8]
        best=None
        nis=[x for x in N(re.sub(r'\(.*?\)','',s['name']['arabic'])).split() if x.startswith('ال') and len(x)>4 and x not in ('الله','الرحمن')]
        nis+= [N(x) for x in re.findall(r'\((.*?)\)',s['name']['arabic'])]
        k2s=' '.join(tk[:3]) if len(tk)>=3 else None
        keyset=[(k,None) for k in keys]+([(k2s,nis)] if k2s and nis and k2s not in keys else [])
        for k,need in keyset:
            for m in rx(k).finditer(W.t):
                ls=W.linestart(m.start()); off=m.start()-ls
                if off>220: continue
                if w in ('tabaqat','tarikh_baghdad','tahdhib','wafayat','shadharat'):
                    a,b=W.span(m.start())
                    if m.start()-a>300: continue
                    pre=W.t[a:m.start()]
                    ys=years_in(W.t[a:b])
                else:
                    if off>120: continue
                    pre=W.t[ls:m.start()]
                    ys=years_in(W.t[m.start():m.start()+15000])
                p=re.sub(r'PageV\d+P\d+|ms\d+|BIO_MAN|AUT','',pre)
                p=re.sub(r'[#$|~\d\-–():\[\]،,.؛"«»]',' ',p)
                p=re.sub(r'(?:^|\s)(?:[؀-ۿ]{1,3}\s)*[؀-ۿ]{1,3}:','',p) if False else re.sub(r'\b[؀-ۿ]{1,2}\b',' ',p)
                words=[x for x in p.split() if x not in ('الإمام','الامام','القاضي','الحافظ','الشيخ','وأخوه','أخوه','واسمه','وهو','العلامة','فقيه','شيخ','وفيها','توفي','مات','الحبر')]
                LIMW={'tabaqat':2,'tarikh_baghdad':0,'tahdhib':1,'wafayat':6,'shadharat':14,'tarikh_islam':5,'bidayah':8}[w]
                if len(words)>LIMW: continue
                if need:
                    seg=N(re.sub(r'PageV\d+P\d+|ms\d+','',W.t[m.start():m.start()+260]))
                    if not any(x in seg for x in need): continue
                sec=W.sec(m.start())
                ok=any(abs(y-ah)<=1 or (y<100 and ah>=100 and abs(y-ah%100)<=1 and y>=10) for y in ys) or (sec is not None and abs(sec-ah)<=1 and w!='tarikh_islam')
                if not ok: continue
                cand=(off,m.start())
                if best is None or cand<best[0]: best=(cand,W.page(m.start()),W.t[ls:ls+110].replace('\n',' '),sec)
        out.setdefault(s['id'],{})[w]=None if best is None else dict(vol=best[1][0],page=best[1][1],line=best[2],sec=best[3])
    pickle.dump(out,open(f'loc_{w}.pkl','wb')); print(w,'done',sum(1 for v in out.values() if v.get(w)),flush=True)
