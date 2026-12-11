cd /workspace/scholars-atlas/geo && python3 posters.py early middle later >/dev/null && for p in early middle later; do google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=2245,1588 --screenshot=/workspace/scholars-atlas/posters/poster_$p.png file:///workspace/scholars-atlas/geo/poster_$p.html >/dev/null 2>&1; done; python3 -c "
from PIL import Image
for p in ['early','middle','later']:
    im=Image.open('/workspace/scholars-atlas/posters/poster_'+p+'.png').convert('RGB'); im.resize((1600,1131)).save('/workspace/scholars-atlas/geo/prev_'+p+'.jpg',quality=85)
"