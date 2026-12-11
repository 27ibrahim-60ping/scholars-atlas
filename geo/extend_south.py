# Extend the map frame south (lat ~5N at the central meridian) without moving existing coordinates:
# proj (x0, ymax, sc, off) unchanged; only H grows. Rebuilds land/lakes/rivers/graticule for the taller frame from Natural Earth 10m.
import json,math,sys
R=math.radians
M=json.load(open('/workspace/scholars-atlas/geo/map.json'))
pr=M['proj']; W=M['W']
p1,p2,p0,l0=R(pr['p1']),R(pr['p2']),R(pr['p0']),R(pr['l0'])
n=math.log(math.cos(p1)/math.cos(p2))/math.log(math.tan(math.pi/4+p2/2)/math.tan(math.pi/4+p1/2))
F=math.cos(p1)*math.tan(math.pi/4+p1/2)**n/n; rho0=F/math.tan(math.pi/4+p0/2)**n
def P(lon,lat):
    rho=F/math.tan(math.pi/4+R(lat)/2)**n; t=n*(R(lon)-l0)
    x,y=rho*math.sin(t), rho0-rho*math.cos(t)
    return ((x-pr['x0'])*pr['sc'], (pr['ymax']-y)*pr['sc']-pr['off'])
# new height: bottom edge at centre = y of (38E, 4.5N) + small margin
H=math.ceil(P(38,4.5)[1]+8)
print('old H',M['H'],'new H',H, 'lat at bottom centre', None)
def polys(gj):
    for ft in gj['features']:
        g=ft['geometry']
        if g is None: continue
        cs=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for poly in cs: yield ft,poly
def lines(gj):
    for ft in gj['features']:
        g=ft['geometry']
        if g is None: continue
        cs=g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]
        for l in cs: yield ft,l
def ring_ok(r,m=60):
    if r and min(p[1] for p in r) < -60: return False
    r=[p for p in r if -80<p[1]<84]
    if len(r)<2: return False
    pts=[P(a,b) for a,b in r]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return not (max(xs)<-m or min(xs)>W+m or max(ys)<-m or min(ys)>H+m)
def simplify(pts,tol):
    if len(pts)<3: return pts
    # Douglas-Peucker iterative
    keep=[False]*len(pts); keep[0]=keep[-1]=True; st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop()
        if b<=a+1: continue
        (x1,y1),(x2,y2)=pts[a],pts[b]; dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy)
        best=-1; bi=-1
        for i in range(a+1,b):
            x,y=pts[i]
            d=abs(dy*x-dx*y+x2*y1-y2*x1)/L if L>0 else math.hypot(x-x1,y-y1)
            if d>best: best=d; bi=i
        if best>tol: keep[bi]=True; st.append((a,bi)); st.append((bi,b))
    return [p for p,k in zip(pts,keep) if k]
def path(pts,close=True):
    s='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    return s+('Z' if close else '')
load=lambda f: json.load(open('/workspace/scholars-atlas/geo/'+f))
tol=float(sys.argv[1]) if len(sys.argv)>1 else 0.15
land=[];lakes=[]
for f,store in [('ne_10m_land.geojson',land),('ne_10m_lakes.geojson',lakes)]:
    for ft,poly in polys(load(f)):
        if store is lakes and ft['properties'].get('scalerank',9)>6: continue
        for r in poly:
            if not ring_ok(r): continue
            pts=simplify([P(a,b) for a,b in r if -80<b<84],tol)
            if len(pts)>=3: store.append(path(pts))
rivers=[]
for ft,l in lines(load('ne_10m_rivers_lake_centerlines.geojson')):
    sr=ft['properties'].get('scalerank',9)
    if sr>7: continue
    if not ring_ok(l,0): continue
    pts=simplify([P(a,b) for a,b in l if -80<b<84],tol)
    if len(pts)>=2: rivers.append((sr,path(pts,False),ft['properties'].get('name')))
grat=[]
for lon in range(-20,100,10):
    grat.append(path([P(lon,la) for la in [x*0.5 for x in range(-10,104)]],False))
for la in range(0,51,10):
    grat.append(path([P(lo,la) for lo in [x*0.5 for x in range(-50,200)]],False))
M2=dict(M); M2.update(H=H,land=land,lakes=lakes,rivers=rivers,grat=grat)
json.dump(M2,open(__import__('os').environ.get('OUTMAP','/workspace/scholars-atlas/geo/map_ext.json'),'w'),ensure_ascii=False,separators=(',',':'))
import os
print('land',len(land),'lakes',len(lakes),'rivers',len(rivers),'grat',len(grat),'bytes',os.path.getsize('/workspace/scholars-atlas/geo/map_ext.json'))
