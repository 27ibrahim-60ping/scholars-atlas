import json,math,os
import numpy as np
from PIL import Image, ImageFilter
G=json.load(open(__import__('os').environ.get('MAPJSON','/workspace/scholars-atlas/geo/map.json'))); pr=G['proj']
R=math.radians
p1,p2,p0,l0=R(pr['p1']),R(pr['p2']),R(pr['p0']),R(pr['l0'])
n=math.log(math.cos(p1)/math.cos(p2))/math.log(math.tan(math.pi/4+p2/2)/math.tan(math.pi/4+p1/2))
F=math.cos(p1)*math.tan(math.pi/4+p1/2)**n/n; rho0=F/math.tan(math.pi/4+p0/2)**n
D='/workspace/scholars-atlas/geo/dem/'
def inv(X,Y):
    x=X/pr['sc']+pr['x0']; y=pr['ymax']-(Y+pr['off'])/pr['sc']
    rho=np.sign(n)*np.sqrt(x*x+(rho0-y)**2); th=np.arctan2(x,rho0-y)
    lon=np.degrees(l0+th/n); lat=np.degrees(2*np.arctan((F/rho)**(1/n))-np.pi/2); return lon,lat
def merc(lon,lat,z):
    N=2**z*256; la=np.radians(lat)
    return (lon+180)/360*N, (1-np.log(np.tan(la)+1/np.cos(la))/np.pi)/2*N
def mosaic(z,px0,py0,px1,py1):
    tx0,ty0,tx1,ty1=int(px0//256),int(py0//256),int(px1//256),int(py1//256)
    H=(ty1-ty0+1)*256; W=(tx1-tx0+1)*256; E=np.zeros((H,W),np.float32); ok=np.zeros((H,W),bool)
    for tx in range(tx0,tx1+1):
        for ty in range(ty0,ty1+1):
            f=D+f'{z}_{tx}_{ty}.png'
            if not os.path.exists(f): continue
            a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
            E[(ty-ty0)*256:(ty-ty0+1)*256,(tx-tx0)*256:(tx-tx0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
            ok[(ty-ty0)*256:(ty-ty0+1)*256,(tx-tx0)*256:(tx-tx0+1)*256]=True
    return E,tx0*256,ty0*256
def hillshade(E,z,ty0,exag):
    H,W=E.shape
    rows=ty0+np.arange(H)+0.5; N=2**z*256
    lat=np.degrees(np.arctan(np.sinh(np.pi*(1-2*rows/N))))
    m=156543.03392*np.cos(np.radians(lat))/2**z
    gy,gx=np.gradient(E*exag)
    gx=gx/m[:,None]; gy=gy/m[:,None]
    slope=np.arctan(np.hypot(gx,gy)); asp=np.arctan2(-gx,gy)
    out=np.zeros_like(E)
    for az,alt,w in [(315,45,0.6),(270,50,0.2),(0,55,0.2)]:
        a=math.radians(az); h=math.radians(alt)
        out+=w*(math.sin(h)*np.cos(slope)+math.cos(h)*np.sin(slope)*np.cos(a-asp+math.pi))
    return np.clip(out,0,1)
def bil(A,x,y):
    H,W=A.shape; x=np.clip(x,0,W-1.001); y=np.clip(y,0,H-1.001); x0=x.astype(int); y0=y.astype(int); fx=x-x0; fy=y-y0
    return A[y0,x0]*(1-fx)*(1-fy)+A[y0,x0+1]*fx*(1-fy)+A[y0+1,x0]*(1-fx)*fy+A[y0+1,x0+1]*fx*fy
def render(vb,wpx,hpx,z,exag,out,quality=88,seed=3):
    X0,Y0,X1,Y1=vb
    xs=np.linspace(X0,X1,wpx,dtype=np.float64); ys=np.linspace(Y0,Y1,hpx,dtype=np.float64)
    res=np.zeros((hpx,wpx,3),np.float32)
    base=np.array([237,225,193],np.float32); dark=np.array([84,62,36],np.float32); hi=np.array([250,244,226],np.float32)
    # bounds
    LX,LY=np.meshgrid(xs[::max(1,wpx//50)],ys[::max(1,hpx//50)]); lo,la=inv(LX,LY); la=np.clip(la,-84,84)
    mx,my=merc(lo,la,z); E,ox,oy=mosaic(z,mx.min()-300,my.min()-300,mx.max()+300,my.max()+300)
    HS=hillshade(E,z,oy//1,exag); flat=math.sin(math.radians(47))
    step=512
    for r0 in range(0,hpx,step):
        yy=ys[r0:r0+step]; XX,YY=np.meshgrid(xs,yy); lo,la=inv(XX,YY); la=np.clip(la,-84,84)
        px,py=merc(lo,la,z); px-=ox; py-=oy
        hs=bil(HS,px-0.5,py-0.5); el=bil(E,px-0.5,py-0.5)
        sh=np.clip((flat-hs)/flat,0,1)**0.85; li=np.clip((hs-flat)/(1-flat),0,1)
        alt=np.clip((el-300)/2500,0,1)
        c=base[None,None,:]*(1-0.10*alt[...,None])+np.array([200,180,140],np.float32)*0.10*alt[...,None]
        c=c*(1-0.78*sh[...,None])+dark*0.78*sh[...,None]
        c=c*(1-0.35*li[...,None])+hi*0.35*li[...,None]
        res[r0:r0+step]=c
    rng=np.random.default_rng(seed); nz=rng.normal(0,1,(hpx//3+1,wpx//3+1)).astype(np.float32)
    nz=np.asarray(Image.fromarray(((nz*30)+128).clip(0,255).astype(np.uint8)).resize((wpx,hpx),Image.BILINEAR),np.float32)-128
    res+=nz[...,None]*0.05
    Image.fromarray(res.clip(0,255).astype(np.uint8)).save(out,quality=quality,optimize=True,subsampling=0 if quality>=90 else 2)
    return out
if __name__=='__main__':
    import sys
    render((0,0,G['W'],G['H']),3200,int(3200*G['H']/G['W']),7,14.0,'/workspace/scholars-atlas/geo/relief_test.jpg')
