#!/bin/sh
# usage: render2.sh period...
cd /workspace/scholars-atlas/geo/p2
for p in "$@"; do
 google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=2245,1588 --virtual-time-budget=4000 --screenshot=/workspace/scholars-atlas/posters/poster_$p.png file:///workspace/scholars-atlas/geo/p2/poster_$p.html >/dev/null 2>&1
 google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=4000 --print-to-pdf=/workspace/scholars-atlas/posters/poster_$p.pdf file:///workspace/scholars-atlas/geo/p2/poster_$p.html >/dev/null 2>&1
 python3 -c "
from PIL import Image
im=Image.open('/workspace/scholars-atlas/posters/poster_$p.png').convert('RGB'); im.resize((1600,1131),Image.LANCZOS).save('/workspace/scholars-atlas/posters/preview_$p.jpg',quality=88)
"
done
