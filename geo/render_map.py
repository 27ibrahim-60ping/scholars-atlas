
import json,math,sys
import numpy as np
from PIL import Image, ImageFilter
G=json.load(open(__import__('os').environ.get('MAPJSON','/workspace/scholars-atlas/geo/map.json')))
W,H=G['W'],G['H']
pr=G['proj']
R=math.radians
p1,p2,p0,l0=R(pr['p1']),R(pr['p2']),R(pr['p0']),R(pr['l0'])
n=math.log(math.cos(p1)/math.cos(p2))/math.log(math.tan(math.pi/4+p2/2)/math.tan(math.pi/4+p1/2))
F=math.cos(p1)*math.tan(math.pi/4+p1/2)**n/n; rho0=F/math.tan(math.pi/4+p0/2)**n
def P(lon,lat):
    rho=F/math.tan(math.pi/4+R(lat)/2)**n; t=n*(R(lon)-l0)
    x,y=rho*math.sin(t), rho0-rho*math.cos(t)
    return ((x-pr['x0'])*pr['sc'], (pr['ymax']-y)*pr['sc']-pr['off'])
# textures
def textures():
    rel=np.array(Image.open('/workspace/scholars-atlas/geo/relief.png')).astype(np.float32)
    a=np.clip((205-rel)*2.0,0,170); hl=np.clip((rel-215)*3,0,90)
    img=np.zeros(rel.shape+(4,),np.uint8)
    img[...,0]=96;img[...,1]=70;img[...,2]=40;img[...,3]=a.astype(np.uint8)
    Image.fromarray(img).save('/workspace/scholars-atlas/geo/relief_tint.png')
    rng=np.random.default_rng(7); h,w=rel.shape
    nz=rng.normal(0,1,(h//2,w//2)).astype(np.float32)
    im=Image.fromarray(((nz*18)+128).clip(0,255).astype(np.uint8)).resize((w,h),Image.BILINEAR).filter(ImageFilter.GaussianBlur(0.8))
    big=Image.fromarray((rng.normal(0,1,(h//60+2,w//60+2))*20+128).clip(0,255).astype(np.uint8)).resize((w,h),Image.BICUBIC)
    arr=(np.array(im,np.float32)-128)*0.7+(np.array(big,np.float32)-128)*0.3
    t=np.zeros((h,w,4),np.uint8); t[...,0]=90;t[...,1]=65;t[...,2]=35; t[...,3]=np.clip(arr+14,0,45).astype(np.uint8)
    Image.fromarray(t).save('/workspace/scholars-atlas/geo/paper.png')
REG=[('AL-ANDALUS',-4.5,39.6,15,0.38),('AL-MAGHRIB',-5,31.5,15,0.3),('IFRĪQIYAH',9.5,32.4,13,0.3),('MIṢR',30.3,26.2,17,0.4),('AL-SHĀM',38.6,34.6,14,0.35),
 ('AL-JAZĪRAH',41.5,37.2,10,0.3),('AL-ʿIRĀQ',44.8,31.2,15,0.4),('AL-ḤIJĀZ',39.8,24.2,13,0.3),('NAJD',44.5,25.7,13,0.4),('AL-YAMAN',46.0,16.0,14,0.4),
 ('AL-JIBĀL',49.0,34.3,11,0.3),('FĀRIS',53.5,29.6,14,0.4),('KHURĀSĀN',59.6,35.0,15,0.4),('MĀ WARĀʾ AL-NAHR',65.5,41.7,12,0.3),('SIJISTĀN',62.5,30.4,11,0.3),
 ('AL-HIND',77.5,22.5,16,0.5),('BILĀD AL-RŪM',33.0,39.5,12,0.4),('KHWĀRAZM',59.5,43.8,10,0.3),('AL-ṢAḤRĀʾ',2,25,13,0.6),('BILĀD SHINQĪṬ',-10.5,22.5,10,0.3)]
SEA=[('Baḥr al-Rūm',18.0,35.0,12,-4),('Baḥr al-Qulzum',37.8,20.6,9.5,-58),('Baḥr Fāris',51.3,27.2,9,-35),('Baḥr al-Khazar',50.6,41.6,9,-75),('Baḥr al-Hind',63.5,17.0,14,0),('al-Baḥr al-Muḥīṭ',-14.0,36.0,11,-75)]
def svg(include_regions=True, extra='', width_px=None, relief=None):
    o=[]
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{width_px or W}" height="{(width_px or W)*H/W}">')
    o.append('<defs><clipPath id="land">'+''.join(f'<path d="{d}"/>' for d in G['land'])+'</clipPath></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="#d3d2bd"/>')
    # water lining
    for w,op in [(30,0.10),(22,0.13),(15,0.17),(9,0.22),(4,0.28)]:
        o.append(f'<g fill="none" stroke="#3e5458" stroke-opacity="{op}" stroke-width="{w/2.2:.1f}" stroke-linejoin="round">'+''.join(f'<path d="{d}"/>' for d in G['land'])+'</g>')
        o.append(f'<g fill="none" stroke="#d3d2bd" stroke-width="{max(w/2.2-1.6,0.3):.1f}" stroke-linejoin="round">'+''.join(f'<path d="{d}"/>' for d in G['land'])+'</g>')
    if relief:
        rh,rx,ry,rw,rhh=relief
        o.append('<g fill="#ede1c1">'+''.join(f'<path d="{d}"/>' for d in G['land'])+'</g>')
        o.append(f'<image href="{rh}" x="{rx:.2f}" y="{ry:.2f}" width="{rw:.2f}" height="{rhh:.2f}" clip-path="url(#land)" preserveAspectRatio="none"/>')
    else:
        o.append('<g fill="#ede1c1">'+''.join(f'<path d="{d}"/>' for d in G['land'])+'</g>')
        o.append(f'<image href="relief_tint.png" x="0" y="0" width="{W}" height="{H}" clip-path="url(#land)" opacity="0.85" preserveAspectRatio="none"/>')
    o.append('<g fill="#d3d2bd" stroke="#4b5a58" stroke-width="0.45">'+''.join(f'<path d="{d}"/>' for d in G['lakes'])+'</g>')
    o.append('<g fill="none" stroke="#5f7472" stroke-linecap="round">'+''.join(f'<path d="{d}" stroke-width="{max(0.35,1.3-0.18*sr):.2f}"/>' for sr,d,_ in G['rivers'])+'</g>')
    o.append('<g fill="none" stroke="#3a2c1c" stroke-width="0.6" stroke-linejoin="round">'+''.join(f'<path d="{d}"/>' for d in G['land'])+'</g>')
    o.append('<g fill="none" stroke="#8a6d3b" stroke-opacity="0.45" stroke-width="0.4" stroke-dasharray="2 2.5">'+''.join(f'<path d="{d}"/>' for d in G['grat'])+'</g>')
    if include_regions:
        for t,lo,la,s,ls in REG:
            x,y=P(lo,la)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Cormorant SC, Cormorant Garamond, serif" font-weight="500" font-size="{s}" letter-spacing="{s*ls:.1f}" fill="#5b4527" fill-opacity="0.62">{t}</text>')
        for t,lo,la,s,rot in SEA:
            x,y=P(lo,la)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({rot} {x:.1f} {y:.1f})" text-anchor="middle" font-family="Cormorant Garamond, serif" font-style="italic" font-size="{s}" letter-spacing="{s*0.22:.1f}" fill="#2f4b52" fill-opacity="0.75">{t}</text>')
        # graticule labels
        for lon in range(-10,90,10):
            x,y=P(lon,11.6)
            if 10<x<W-10 and y<H-2: o.append(f'<text x="{x:.1f}" y="{H-4}" text-anchor="middle" font-family="Cormorant Garamond,serif" font-size="6.5" fill="#7a6033">{abs(lon)}°{"E" if lon>=0 else "W"}</text>')
    if not relief:
        o.append(f'<image href="paper.png" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" style="mix-blend-mode:multiply"/>')
    o.append(extra)
    o.append('</svg>')
    return ''.join(o)
if __name__=='__main__':
    textures()
    open('/workspace/scholars-atlas/geo/basemap.svg','w').write(svg())
    open('/workspace/scholars-atlas/geo/basemap.html','w').write('<html><head><meta charset="utf-8"></head><body style="margin:0">'+svg(width_px=W)+'</body></html>')
    print('ok',W,H)
