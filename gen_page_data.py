import json
S=json.load(open('/workspace/scholars-atlas/scholars.json'))
G=json.load(open(__import__('os').environ.get('MAPJSON','/workspace/scholars-atlas/geo/map.json')))
keys=sorted({p['key'] for s in S for p in s['places']})
C={k:[G['cities'][k]['name'],G['cities'][k]['x'],G['cities'][k]['y']] for k in keys}
out=[]
for s in S:
    so=s['source']
    out.append(dict(i=s['id'],n=s['name']['translit'],a=s['name']['arabic'],k=s['kunyah'],l=s['laqab'],d=s['death']['ah'],c=s['death']['ce'],dn=s['death']['note'],p=s['period'],pl=[[p['key'],p['role']] for p in s['places']],b=s['bio'],sk=so['key'],sw=so['work'],sa=so['author'],se=so['edition'],sc=so['citation'],v=s['verification'],nt=s['notes']))
json.dump(dict(C=C,S=out),open('/workspace/scholars-atlas/page_data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(C),len(out))
