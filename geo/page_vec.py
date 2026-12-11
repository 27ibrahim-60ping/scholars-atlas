import json,re,sys
sys.path.insert(0,'.')
from relpath import rel
M=json.load(open('map_ext.json'))
for tol_src in ['map_ext.json']:
    pass
land=''.join(rel(d) for d in M['land'])
lakes=''.join(rel(d) for d in M['lakes'])
riv=[[sr,rel(d)] for sr,d,_ in M['rivers']]
grat=''.join(rel(d) for d in M['grat'])
out={'land':land,'lakes':lakes,'riv':riv,'grat':grat,'W':M['W'],'H':M['H']}
json.dump(out,open('page/vec.json','w'),ensure_ascii=False,separators=(',',':'))
import os; print(os.path.getsize('page/vec.json'), len(land), len(lakes), sum(len(r[1]) for r in riv), len(grat))
# validate: parse back
def parse(d):
    toks=re.findall(r'[Mlz]|-?(?:\d+\.?\d*|\.\d+)',d); k=0; cx=cy=0; n=0
    while k<len(toks):
        t=toks[k]
        if t=='z': k+=1; continue
        if t in 'Ml':
            x=float(toks[k+1]); y=float(toks[k+2]); k+=3
            if t=='M': cx,cy=x,y
            else: cx+=x; cy+=y
            n+=1
        else: raise Exception(t)
    return n
print('verts',parse(land))
