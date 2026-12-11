cd /workspace/scholars-atlas/sources
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
curl -sL -m 25 -A "$UA" -o sh/2080_toc.html https://shamela.ws/book/2080
python3 - <<'PY'
import re,html
t=open('sh/2080_toc.html',encoding='utf8').read()
L=re.findall(r'href="https://shamela.ws/book/2080/(\d+)"[^>]*>(.*?)</a>',t,re.S)
print(len(L))
for a,b in L: print(a, html.unescape(re.sub('<[^>]+>','',b)).strip()[:60])
m=re.findall(r'(الناشر|الطبعة|المؤلف)[^<]{0,150}',t); print(m[:5])
for x in re.findall(r'<div class="[^"]*">\s*([^<]{20,300})</div>',t)[:10]: print('D',x)
PY
