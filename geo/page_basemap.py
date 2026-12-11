import sys,os,subprocess
sys.path.insert(0,'/workspace/scholars-atlas/geo')
import render_map as RM, relief as RL
from PIL import Image
W,H=RM.W,RM.H; S=float(sys.argv[1]) if len(sys.argv)>1 else 3
wpx,hpx=int(W*S),int(round(H*S))
OUT='/workspace/scholars-atlas/geo/page'
rel=OUT+'/page_relief_'+sys.argv[2]+'.jpg'; RL.render((0,0,W,H),wpx,hpx,7,14,rel,quality=92)
s=RM.svg(include_regions=False,width_px=wpx,relief=(os.path.basename(rel),0,0,W,H))
open(OUT+'/bm.html','w').write('<html><head><meta charset="utf-8"></head><body style="margin:0;overflow:hidden">'+s+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={wpx},{hpx}',f'--screenshot={OUT}/bm.png','file://'+OUT+'/bm.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
im=Image.open(OUT+'/bm.png').convert('RGB'); print(im.size)
im.save(OUT+'/basemap_'+sys.argv[2]+'.jpg',quality=80,optimize=True,progressive=True)
print(os.path.getsize(OUT+'/basemap2.jpg'))
