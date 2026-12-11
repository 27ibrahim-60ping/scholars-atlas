
import json,re,os,math
exec(open('/workspace/scholars-atlas/gaz.py').read()); exec(open('/workspace/scholars-atlas/data_src.py').read()); exec(open('/workspace/scholars-atlas/data_later.py').read()); GAZ.update(NEWGAZ)
for _k,_v in RENAME.items():
    GAZ[_k]=(_v,)+tuple(GAZ[_k][1:])
D='/workspace/scholars-atlas/sources/'
# fix aclam ents for sadi, azimabadi
import sys; sys.path.insert(0,D)
from srctool import load,clean
t,pm,st=load('aclam')
for id,q in [('sadi','عبد الرحمن بن ناصر بن عبد الله السعدي التميمي'),('azimabadi','محمد بن علي بن مقصود علي الصديقي')]:
    i=t.find(q); s0=t.rfind('$',0,i); e=t.find('$',i); open(D+'ent_%s.txt'%id,'w').write(clean(t[s0:e]))
SRC={
 'siyar':dict(work="Siyar Aʿlām al-Nubalāʾ",author="al-Dhahabī (d. 748)",ar="سير أعلام النبلاء",edition="Muʾassasat al-Risālah, 3rd ed., 1405/1985, ed. Shuʿayb al-Arnaʾūṭ et al."),
 'durar':dict(work="al-Durar al-Kāminah fī Aʿyān al-Miʾah al-Thāminah",author="Ibn Ḥajar al-ʿAsqalānī (d. 852)",ar="الدرر الكامنة",edition="Dāʾirat al-Maʿārif al-ʿUthmāniyyah, Hyderabad, 2nd ed., 1392/1972"),
 'daw':dict(work="al-Ḍawʾ al-Lāmiʿ li-Ahl al-Qarn al-Tāsiʿ",author="al-Sakhāwī (d. 902)",ar="الضوء اللامع",edition="Dār Maktabat al-Ḥayāh, Beirut"),
 'kawakib':dict(work="al-Kawākib al-Sāʾirah bi-Aʿyān al-Miʾah al-ʿĀshirah",author="Najm al-Dīn al-Ghazzī (d. 1061)",ar="الكواكب السائرة",edition="Dār al-Kutub al-ʿIlmiyyah, Beirut, 1418/1997, ed. Khalīl al-Manṣūr"),
 'khulasa':dict(work="Khulāṣat al-Athar fī Aʿyān al-Qarn al-Ḥādī ʿAshar",author="al-Muḥibbī (d. 1111)",ar="خلاصة الأثر",edition="Dār Ṣādir, Beirut"),
 'silk':dict(work="Silk al-Durar fī Aʿyān al-Qarn al-Thānī ʿAshar",author="al-Murādī (d. 1206)",ar="سلك الدرر",edition="Dār al-Bashāʾir al-Islāmiyyah / Dār Ibn Ḥazm, 3rd ed., 1408/1988"),
 'badr':dict(work="al-Badr al-Ṭāliʿ bi-Maḥāsin man baʿd al-Qarn al-Sābiʿ",author="al-Shawkānī (d. 1250)",ar="البدر الطالع",edition="Dār al-Maʿrifah, Beirut"),
 'aclam':dict(work="al-Aʿlām",author="Khayr al-Dīn al-Ziriklī (d. 1396)",ar="الأعلام",edition="Dār al-ʿIlm li-al-Malāyīn, 15th ed., 2002"),
 'none':dict(work="No source checked",author="",ar="",edition=""),
}
SRC.update(NEWSRC)
def i2jd(y,m,d): return d+math.ceil(29.5*(m-1))+(y-1)*354+math.floor((3+11*y)/30)+1948439.5
def jd2y(jd):
    jd=jd+0.5; Z=int(jd); 
    A=Z if Z<2299161 else Z+1+int((Z-1867216.25)/36524.25)-int(int((Z-1867216.25)/36524.25)/4)
    B=A+1524; C=int((B-122.1)/365.25); Dd=int(365.25*C); E=int((B-Dd)/30.6001)
    mo=E-1 if E<14 else E-13; return C-4716 if mo>2 else C-4715
def ce(ah):
    if ah is None: return None
    a=jd2y(i2jd(ah,1,1)); b=jd2y(i2jd(ah,12,29))
    return str(a) if a==b else f"{a}–{str(b)[-2:] if str(a)[:2]==str(b)[:2] else b}"
out=[]; qa=[]
for x in S:
    d=x['death_ah']
    if x['id']=='diya': period='middle'
    elif x['id'] in PERIOD: period=PERIOD[x['id']]
    else: period='early' if d<=400 else ('middle' if d<=800 else 'later')
    places=[]
    for p in x['places']:
        c,r=p.split(':'); g=GAZ[c]
        places.append(dict(key=c,city=g[0],city_ar=g[1],lat=g[2],lon=g[3],role=r,approx=c in ('kahlan','shawkan','khartank','azimabad') or c in APPROX ))
    src=SRC[x['src']]
    cit=None
    if x['src']!='none' and x['page']:
        cit=f"{src['work']}, "+(f"{x['vol']}/{x['page']}" if x['vol'] else f"p. {x['page']}")+(f" (entry no. {x['no']})" if x['no'] else '')
    elif x['src']!='none':
        cit=f"{src['work']} (not accessed)" if src['edition']=='not accessed' else src['work']
    cit=CITE.get(x['id'],cit)
    ev=None
    f=D+'ent_%s.txt'%x['id']
    if x['dq'] and os.path.exists(f):
        tt=open(f).read(); i=tt.find(x['dq'])
        if i>=0: ev=tt[max(0,i-70):i+len(x['dq'])+15].strip()
        else: qa.append(f"- {x['id']}: death phrase not found in source text")
    st=x['status'] or ('verified' if x['src']=='siyar' else ('verified-other' if x['src']!='none' else 'unverified'))
    if st=='verified' and x['src']!='siyar': st='verified-other'
    out.append(dict(id=x['id'],name=dict(translit=x['en'],arabic=x['ar']),kunyah=x['kunyah'] or None,laqab=x['laqab'],
      death=dict(ah=d,ce=ce(d),note=x['dnote']),period=period,places=places,bio=x['bio'],
      source=dict(key=x['src'],work=src['work'],work_ar=src['ar'],author=src['author'],edition=src['edition'],volume=x['vol'],page=x['page'],entry=x['no'],citation=cit,
        in_siyar=x['src']=='siyar'),verification=st,evidence_ar=ev,notes=x['notes']))
json.dump(out,open('/workspace/scholars-atlas/scholars.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(o['period'] for o in out), Counter(o['verification'] for o in out), Counter(o['source']['key'] for o in out))
print('\n'.join(qa))
print([ (o['id'],o['death']['ah'],o['death']['ce']) for o in out][:5], out[-5]['death'])
