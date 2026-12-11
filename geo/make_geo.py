
import json,math
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=math.radians
p1,p2,p0,l0=R(20),R(40),R(31),R(38)
n=math.log(math.cos(p1)/math.cos(p2))/math.log(math.tan(math.pi/4+p2/2)/math.tan(math.pi/4+p1/2))
F=math.cos(p1)*math.tan(math.pi/4+p1/2)**n/n
rho0=F/math.tan(math.pi/4+p0/2)**n
def proj(lon,lat):
    rho=F/math.tan(math.pi/4+R(lat)/2)**n; t=n*(R(lon)-l0)
    return rho*math.sin(t), rho0-rho*math.cos(t)
# extent: choose corners
W=1600.0
xs=[];ys=[]
LON0,LON1,LAT0,LAT1=-17.5,88.5,11.0,46.5
x0,_=proj(LON0,LAT0); x1,_=proj(LON1,LAT0)
_,yt=proj(38,LAT1); _,yb=proj(LON0,LAT0); _,yb2=proj(38,LAT0)
# take x range from lower corners, y from top centre to bottom centre
ymax=max(yt,proj(LON0,LAT1)[1]); 
ymin=yb2
sc=W/(x1-x0)
H=round((ymax-ymin)*sc*0.93)
def P(lon,lat):
    x,y=proj(lon,lat); return ((x-x0)*sc, (ymax-y)*sc - (ymax-ymin)*sc*0.035)
print('H',H)
def ring(coords,step=1):
    pts=[P(a,b) for a,b in coords[::step]]
    return pts
def inview(pts,m=200):
    return any(-m<x<W+m and -m<y<H+m for x,y in pts)
def path(pts,close=True):
    s='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    return s+('Z' if close else '')
def load(f): return json.load(open('/workspace/scholars-atlas/geo/'+f))
def polys(gj):
    for ft in gj['features']:
        g=ft['geometry']
        if g is None: continue
        cs=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for poly in cs:
            yield ft,poly
def lines(gj):
    for ft in gj['features']:
        g=ft['geometry']
        if g is None: continue
        cs=g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]
        for l in cs: yield ft,l
bb=lambda c: all(not(-30<a<100 and 0<b<55) for a,b in c)
land=[]
for ft,poly in polys(load('ne_50m_land.geojson')):
    for r in poly:
        if bb(r): continue
        pts=ring(r)
        if inview(pts): land.append(path(pts))
lakes=[]
for ft,poly in polys(load('ne_50m_lakes.geojson')):
    r=poly[0]
    if bb(r): continue
    pts=ring(r)
    if inview(pts,0) and (ft['properties'].get('scalerank',9)<=4): lakes.append(path(pts))
rivers=[]
for ft,l in lines(load('ne_50m_rivers_lake_centerlines.geojson')):
    if bb(l): continue
    sr=ft['properties'].get('scalerank',9)
    if sr>5: continue
    pts=ring(l)
    if inview(pts,0): rivers.append((sr,path(pts,False),ft['properties'].get('name')))
grat=[]
for lon in range(-20,100,10):
    pts=[P(lon,la) for la in np.arange(5,52,0.5)]; grat.append(path(pts,False))
for la in range(10,51,10):
    pts=[P(lo,la) for lo in np.arange(-25,100,0.5)]; grat.append(path(pts,False))
exec(open('/workspace/scholars-atlas/gaz.py').read())
cities={k:dict(name=v[0],ar=v[1],x=round(P(v[3],v[2])[0],1),y=round(P(v[3],v[2])[1],1)) for k,v in GAZ.items()}
json.dump(dict(W=W,H=H,land=land,lakes=lakes,rivers=[[a,b,c] for a,b,c in rivers],grat=grat,cities=cities,proj=dict(p1=20,p2=40,p0=31,l0=38,x0=x0,ymax=ymax,sc=sc,off=(ymax-ymin)*sc*0.035)),open('/workspace/scholars-atlas/geo/map.json','w'))
print(len(land),len(lakes),len(rivers),sum(len(s) for s in land)//1000,'KB land')
# relief raster
S=3; w=int(W*S); h=int(H*S)
sr=np.array(Image.open('/workspace/scholars-atlas/geo/SR_50M.tif'),dtype=np.uint8)
out=np.zeros((h,w),dtype=np.uint8)
for r0 in range(0,h,200):
    yy,xx=np.mgrid[r0:min(h,r0+200),0:w].astype(np.float64)
    X=xx/S/sc+x0; Y=ymax-((yy/S)+(ymax-ymin)*sc*0.035)/sc
    rho=np.sign(n)*np.sqrt(X**2+(rho0-Y)**2); th=np.arctan2(X,rho0-Y)
    lat=2*np.arctan((F/rho)**(1/n))-math.pi/2; lon=th/n+l0
    lat=np.degrees(lat); lon=np.degrees(lon)
    px=((lon+180)/360*10800).astype(int).clip(0,10799); py=((90-lat)/180*5400).astype(int).clip(0,5399)
    out[r0:r0+200]=sr[py,px]
Image.fromarray(out).save('/workspace/scholars-atlas/geo/relief.png')
print('relief',w,h,out.mean())
