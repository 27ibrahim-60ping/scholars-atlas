import sys,re,json
sys.path.insert(0,'/workspace/scholars-atlas/sources')
from shf import get
pages=[]
for i in range(1,376):
    p,t=get(2080,i); pages.append((i,p,t))
json.dump(pages,open('/workspace/scholars-atlas/sources/mujam_pages.json','w'),ensure_ascii=False)
Q={'jami':'محمد أمان','ithyubi':'آدم الإتيوبي|آدم الأثيوبي|الإثيوبي|الأثيوبي|الإتيوبي','ansari':'حماد بن محمد الأنصاري','najmi':'أحمد بن يحيى النجمي|أحمد بن يحيى بن محمد بن شبير النجمي','zayd':'زيد بن محمد بن هادي|زيد المدخلي','hakami':'حافظ بن أحمد','abbad':'عبد المحسن بن حمد العباد|عبد المحسن العباد','rabi':'ربيع بن هادي','fawzan':'صالح بن فوزان','salih-alshaykh':'صالح بن عبد العزيز بن محمد بن إبراهيم آل الشيخ','ibn-humayd':'عبد الله بن محمد بن حميد','afifi':'عبد الرزاق عفيفي','harras':'هراس','hilali':'تقي الدين الهلالي','albani':'الألباني','ibn-uthaymin':'العثيمين','muqbil':'مقبل بن هادي','ibn-baz':'ابن باز|عبد العزيز بن عبد الله بن باز'}
for k,q in Q.items():
    hits=[]
    for i,p,t in pages:
        for m in re.finditer(q,t):
            hits.append((i,p,t[max(0,m.start()-80):m.start()+120].replace('\n',' / ')))
    print('##',k,len(hits))
    for h in hits[:4]: print('   ',h[0],h[1],h[2])
