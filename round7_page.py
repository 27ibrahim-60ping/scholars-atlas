
import json
CP='/workspace/scholars-atlas/canvas_round3.tsx'
src=open(CP).read()
i=src.index('const D:'); j=src.index('\n',i); line=src[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
S={s['id']:s for s in json.load(open('/workspace/scholars-atlas/scholars.json'))}
def conv(o):
    so=o['source']
    return dict(i=o['id'],n=o['name']['translit'],a=o['name']['arabic'],k=o['kunyah'],l=o['laqab'],d=o['death']['ah'],c=o['death']['ce'],dn=o['death']['note'],p=o['period'],pl=[[p['key'],p['role']] for p in o['places']],b=o['bio'],sk=so['key'],sw=so['work'],sa=so['author'],se=so['edition'],sc=so['citation'],v=o['verification'],nt=o['notes'])
E['S']=[s for s in E['S'] if s['i'] not in ('abd-al-aziz-ibn-muammar','sad-ibn-atiq')]
for s in E['S']:
    if s['i']=='rabi':
        if ['makkah','lived'] not in s['pl']: s['pl'].append(['makkah','lived'])
        s['nt']=S['rabi']['notes']
have={s['i'] for s in E['S']}
for nid in ('aqil','qurtubi'):
    if nid not in have: E['S'].append(conv(S[nid]))
# city coords
G=json.load(open('/workspace/scholars-atlas/geo/map_ext.json'))
if 'munya' not in E['C']:
    c=G['cities']['munya']; E['C']['munya']=[c['name'],c['x'],c['y']]
newline=line[:line.index('=')+1]+' '+json.dumps(E,ensure_ascii=False,separators=(',',':'))+(';' if line.rstrip().endswith(';') else '')
src=src[:i]+newline+src[j:]
open(CP,'w').write(src)
from collections import Counter
print(len(E['S']), Counter(s['p'] for s in E['S']))
cities=set(k for s in E['S'] for k,_ in s['pl'])
print('places',len(cities), 'munya' in cities)
print('siyar',sum(1 for s in E['S'] if s['sk']=='siyar'),'other',sum(1 for s in E['S'] if s['sk']!='siyar'))
print('ver',Counter(s['v'] for s in E['S']))
