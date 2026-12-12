import sys,re,json
sys.path.insert(0,'.')
from locate import Work,rx
from match import N
from arnum import parse_year
w=sys.argv[1]; W=Work(w)
S={s['id']:s for s in json.load(open('/home/claude/scholars-atlas/scholars.json'))}
# bidayah year sections from "ثم دخلت سنة"
if w=='bidayah':
    secs=[];prev=None
    for m in re.finditer(r'ثم دخلت سنة ([^\n\]]{3,60})',W.t):
        y=parse_year(re.split(r' من | من الهجرة|\.|،|\[',m.group(1))[0])
        if y:
            if prev is not None:
                while y<prev-5: y+=100
            prev=y; secs.append((m.start(),y))
else: secs=W.secs
for item in sys.argv[2:]:
    i,*keys=item.split('|'); ah=S[i]['death']['ah']
    rng=[(a,(secs[k+1][0] if k+1<len(secs) else len(W.t))) for k,(a,y) in enumerate(secs) if y==ah]
    found=False
    for a,b in rng:
        for k in keys:
            m=rx(N(k)).search(W.t,a,b)
            if m:
                pg=W.page(m.start()); print(f"{i}|{w}|{pg[0]}/{pg[1]}|{re.sub(chr(10),' ',W.t[max(a,m.start()-80):m.start()+80])}"); found=True; break
        if found: break
    if not found: print(i,w,'NONE sections',len(rng))
