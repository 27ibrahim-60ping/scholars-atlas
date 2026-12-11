import json,sys
sys.path.insert(0,'/workspace/scholars-atlas/geo')
from relief import G as _G
import render_map as RM
S=json.load(open('/workspace/scholars-atlas/scholars.json'))
G=json.load(open(__import__('os').environ.get('MAPJSON','/workspace/scholars-atlas/geo/map.json')))
for s in S:
    for p in s['places']:
        x,y=RM.P(p['lon'],p['lat'])
        G['cities'][p['key']]=dict(name=p['city'],ar=p['city_ar'],x=round(x,1),y=round(y,1))
json.dump(G,open(__import__('os').environ.get('MAPJSON','/workspace/scholars-atlas/geo/map.json'),'w'))
print(len(G['cities']))
