import sys,os
sys.path.insert(0,'/workspace/scholars-atlas/geo')
import render_map as RM, relief as RL
from PIL import Image
M=json.load(open('/workspace/scholars-atlas/geo/map_ext.json')) if (json:=__import__('json')) else None
W,H=M['W'],M['H']
S=float(sys.argv[1]); tag=sys.argv[2]
wpx,hpx=int(W*S),int(round(H*S))
rel=f'page/rel_{tag}.jpg'; RL.render((0,0,W,H),wpx,hpx,7,14,rel,quality=92)
s=RM.svg(include_regions=False,width_px=wpx,relief=(os.path.basename(rel),0,0,W,H))
# only relief + land fill: strip vector strokes? keep strokes none
open(f'page/bm_{tag}.html','w').write('<html><head><meta charset="utf-8"></head><body style="margin:0;overflow:hidden">'+s+'</body></html>')
