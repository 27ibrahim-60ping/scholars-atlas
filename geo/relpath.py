import json,re
def rel(d,q=1.0):
    toks=re.findall(r'[MLZ]|-?\d+(?:\.\d+)?',d)
    out=[];i=0;cx=cy=0;first=True
    pts=[];close=False
    j=0
    cmd=None
    nums=[]
    # parse
    k=0
    seq=[]
    while k<len(toks):
        t=toks[k]
        if t in 'MLZ': cmd=t; k+=1
        if cmd=='Z': seq.append(('Z',)); continue
        x=float(toks[k]); y=float(toks[k+1]); k+=2
        seq.append((cmd,x,y))
    s=[]
    for it in seq:
        if it[0]=='Z': s.append('z'); continue
        x=round(it[1]/q)*q; y=round(it[2]/q)*q
        if it[0]=='M':
            s.append('M%s,%s'%(fmt(x),fmt(y))); cx,cy=x,y
        else:
            dx=x-cx; dy=y-cy
            if dx==0 and dy==0: continue
            a=fmt(dx); b=fmt(dy)
            s.append('l'+a+('' if b.startswith('-') else ',')+b if not (a.endswith('.') ) else '')
            cx,cy=x,y
    return ''.join(s)
def fmt(v):
    v=round(v,1)
    s=('%.1f'%v).rstrip('0').rstrip('.')
    if s=='-0': s='0'
    if s.startswith('0.'): s=s[1:]
    if s.startswith('-0.'): s='-'+s[2:]
    return s
