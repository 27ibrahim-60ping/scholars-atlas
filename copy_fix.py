
import json, unicodedata, re
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
def isw(c): return bool(c) and (c.isalnum() or unicodedata.category(c).startswith('M'))
def fixq(t):
    out=[]; inq=False
    for k,ch in enumerate(t):
        if ch!="'": out.append(ch); continue
        prev=t[k-1] if k else ''; nxt=t[k+1] if k+1<len(t) else ''
        if isw(prev) and isw(nxt): out.append('’'); continue
        if prev == "s" and not inq and t[max(0,k-7):k] == "editors":
            out.append('’'); continue
        if not inq:
            out.append('“'); inq=True
        else:
            out.append('”'); inq=False
    assert not inq, t
    return ''.join(out)
i=s.index('const D:'); j=s.index('\n',i); line=s[i:j]
D=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
n=0
for x in D['S']:
    for f in ['b','dn','nt','sc','se']:
        t=x.get(f)
        if t and "'" in t:
            x[f]=fixq(t); n+=1
newline=line[:line.index('=')+1]+' '+json.dumps(D,ensure_ascii=False,separators=(',',':'))+(';' if line.rstrip().endswith(';') else '')
s=s[:i]+newline+s[j:]
# title
assert s.count('>An historical atlas<')==1
s=s.replace('>An historical atlas<','>A historical atlas<')
# notes fixes
reps=[
 ("these are marked ‡ partly verified.","these are marked ‡ (partly verified)."),
 ("Siyar ends with men who died around 656–60 AH","Siyar ends with men who died around 656–660 AH"),
 ("Periods follow the year of death: up to 400 AH, 401–800, and 801 onwards.","Periods follow the year of death: up to 400 AH, 401–800 AH, and 801 AH onwards."),
]
for a,b in reps:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
print('fields fixed',n)
