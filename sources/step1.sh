cd /workspace/scholars-atlas/sources
mkdir -p sh
for f in dsn/p*.html; do n=$(basename $f .html | sed 's/^p//'); cp $f sh/3055_$n.html; done
python3 shf.py 3055 7650 7667 ds_miaw.txt
python3 shf.py 7467 1 22 hammad.txt
grep -n "ولد\|توفي\|وفاته" ds_miaw.txt | head -20 | cut -c1-250
echo ---H
grep -n "ولد\|توفي\|وفاته\|تادمكة\|تادمكت" hammad.txt | head -20 | cut -c1-250
echo ---M
python3 - <<'PY'
import re,html
t=open('mod/muq.html',encoding='utf8').read(); x=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); x=html.unescape(re.sub(r'<[^>]+>',' ',x)); x=re.sub(r'\s+',' ',x)
i=x.find('ولد'); print(len(x), x[max(0,i-600):i+900])
PY
