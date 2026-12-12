import re,json,bisect,sys
sys.path.insert(0,'.')
from arnum import years_in, parse_year
from match import N,key,extra
FILES={'tabaqat':'tabaqat.md','tarikh_baghdad':'tarikh_baghdad.md','tahdhib':'tahdhib.md','wafayat':'wafayat.md','tarikh_islam':'tarikh_islam.md','bidayah':'bidayah.md','shadharat':'shadharat.md'}
D='[ً-ْٰـ]*'
CL={'ا':'[اأإآٱ]','ي':'[يى]','ه':'[هة]','و':'[وؤ]'}
def rx(k):
    parts=[]
    for ch in k:
        if ch==' ': parts.append(r'(?:[\s~]|PageV\d+P\d+|ms\d+|\(\d+\)|\[\d+\])+')
        else: parts.append(CL.get(ch,re.escape(ch))+D)
    s=''.join(parts).replace(rx_bin_raw:= 'ب'+D+'ن'+D, '(?:ا'+D+')?ب'+D+'ن'+D) if False else ''.join(parts)
    return re.compile(s)
class Work:
    def __init__(s,w):
        s.w=w; t=open('/home/claude/refs/'+FILES[w],encoding='utf-8',errors='ignore').read(); s.t=t
        s.marks=[(m.start(),int(m.group(1)),int(m.group(2))) for m in re.finditer(r'PageV(\d+)P(\d+)',t)]
        s.mpos=[m[0] for m in s.marks]
        s.heads=[m.start() for m in re.finditer(r'^###(?! *\$\$)',t,re.M)]
        s.lines=[m.start() for m in re.finditer(r'^#',t,re.M)]
        # year sections
        s.secs=[]
        if w in ('bidayah','shadharat','tarikh_islam'):
            prev=None
            for m in re.finditer(r'^###\s*\|+\s*(?:AUT\s*)?(?:ثم دخلت\s+|ومن\s+|حوادث\s+)?سنة\s+([^\n]*)',t,re.M):
                y=parse_year(m.group(1))
                if y:
                    if prev is not None:
                        while y<prev-5: y+=100
                    prev=y; s.secs.append((m.start(),y))
        s.spos=[x[0] for x in s.secs]
    def page(s,pos):
        k=bisect.bisect_left(s.mpos,pos); return (s.marks[k][1],s.marks[k][2]) if k<len(s.marks) else (None,None)
    def sec(s,pos):
        k=bisect.bisect_right(s.spos,pos); return s.secs[k-1][1] if k>0 else None
    def span(s,pos):
        k=bisect.bisect_right(s.heads,pos); a=s.heads[k-1] if k>0 else 0; b=s.heads[k] if k<len(s.heads) else len(s.t); return a,b
    def linestart(s,pos):
        k=bisect.bisect_right(s.lines,pos); return s.lines[k-1] if k>0 else 0
