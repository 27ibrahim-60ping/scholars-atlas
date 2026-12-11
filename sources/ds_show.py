import re,json,sys
E=json.load(open('/workspace/scholars-atlas/sources/ds_ents.json'))
sel=[int(x) for x in sys.argv[1].split(',')]
def snip(t,k,w=170):
    out=[]
    for m in list(re.finditer(k,t))[:2]:
        out.append(re.sub(r'\s+',' ',t[max(0,m.start()-60):m.start()+w]))
    return out
for k in sel:
    e=E[k]; t=e['text']
    print('###',k,e['page'],e['head'])
    print('  start:',re.sub(r'\s+',' ',t[:200]))
    for kw in ['ولد','توفي','وفاته','مات ','انتقل إلى رحمة']:
        for s in snip(t,kw): print('  ',kw,'>>',s)
