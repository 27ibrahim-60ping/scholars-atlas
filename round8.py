
import json,re
note_pat = re.compile(r"(?:Added|Included) at the user[’']s (?:explicit )?request(?: \((?:round 3, )?approved(?: list)?\))?\.\s*")
def clean(n):
    if not n: return n
    n2 = note_pat.sub("", n)
    return n2.strip() or None

# scholars.json
SP='/workspace/scholars-atlas/scholars.json'
S=json.load(open(SP))
changed=[]
for s in S:
    if s.get('notes') and note_pat.search(s['notes']):
        old=s['notes']; s['notes']=clean(old); changed.append((s['id'],old,'=>',s['notes']))
aqil=[s for s in S if s['id']=='aqil'][0]
luh={
 "id":"luhaydan",
 "name":{"translit":"Ṣāliḥ ibn Muḥammad al-Luḥaydān","arabic":"صالح بن محمد اللحيدان"},
 "kunyah":None,"laqab":None,
 "death":{"ah":1443,"ce":"2022","note":"Died on Wednesday 2 Jumādā al-Ākhirah 1443 (5 January 2022), aged about 90; his funeral prayer was held the same day after ʿAṣr at the al-Rājiḥī mosque in al-Riyāḍ."},
 "period":"later",
 "places":[
  {"key":"bukayriyyah","city":"al-Bukayriyyah","city_ar":"البكيرية","lat":26.15,"lon":43.66,"role":"born","approx":False},
  {"key":"riyadh","city":"al-Riyāḍ","city_ar":"الرياض","lat":24.71,"lon":46.68,"role":"taught","approx":False},
  {"key":"riyadh","city":"al-Riyāḍ","city_ar":"الرياض","lat":24.71,"lon":46.68,"role":"lived","approx":False},
  {"key":"riyadh","city":"al-Riyāḍ","city_ar":"الرياض","lat":24.71,"lon":46.68,"role":"died","approx":False}
 ],
 "bio":"Ḥanbalī faqīh and judge, former head of the Supreme Judicial Council and a member of the Council of Senior Scholars. Born in al-Bukayriyyah in al-Qaṣīm in 1931, he graduated from the College of Sharīʿah in al-Riyāḍ in 1959 and then served as secretary to the Muftī, Muḥammad ibn Ibrāhīm Āl al-Shaykh. In 1963 he was appointed assistant to the head of the Grand Court in al-Riyāḍ and in 1964 its head; he took his master’s degree at the Higher Institute of the Judiciary in 1969. In 1970 he became a cassation judge and a member of the Supreme Judicial Body, in 1982 head of the permanent panel of the Supreme Judicial Council, and in 1992 head of the Council. He was a member of the Council of Senior Scholars from its founding in 1971 and of the Muslim World League, edited the journal al-Rāyah al-Islāmiyyah, and gave lessons and fatwās that were broadcast.",
 "source":{
  "key":"watan-luhaydan",
  "work":"al-Waṭan (Saudi daily), obituary",
  "work_ar":"جريدة الوطن",
  "author":"al-Waṭan, al-Riyāḍ",
  "edition":"5 January 2022 / 2 Jumādā al-Ākhirah 1443",
  "volume":None,"page":None,"entry":None,
  "citation":"al-Waṭan (al-Riyāḍ), “Ṣāḥib masīrah qaḍāʾiyyah ḥāfilah… wafāt ʿuḍw Hayʾat Kibār al-ʿUlamāʾ Ṣāliḥ al-Luḥaydān”, obituary, 5 January 2022 / 2 Jumādā al-Ākhirah 1443",
  "in_siyar":False},
 "verification":"verified-other",
 "evidence_ar":None,
 "notes":"Al-Riyāḍ is marked for his studies at the College of Sharīʿah, his judicial posts there (from 1963) and his death; “lived” covers his years as a judge in al-Riyāḍ. The obituary is dated from al-Riyāḍ, and his funeral prayer was held there the same day at the al-Rājiḥī mosque. He also gave lessons in the Sacred Mosque in Makkah that were broadcast, but the obituary does not say whether he taught there in person, so Makkah is not mapped."
}
assert not any(s['id']=='luhaydan' for s in S)
S.append(luh)
json.dump(S,open(SP,'w'),ensure_ascii=False,indent=1)

# page embedded
CP='/workspace/scholars-atlas/canvas_round3.tsx'
src=open(CP).read()
i=src.index('const D:'); j=src.index('\n',i); line=src[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
pchanged=[]
for s in E['S']:
    if s.get('nt') and note_pat.search(s['nt']):
        old=s['nt']; s['nt']=clean(old); pchanged.append((s['i'],old,'=>',s['nt']))
def conv(o):
    so=o['source']
    return dict(i=o['id'],n=o['name']['translit'],a=o['name']['arabic'],k=o['kunyah'],l=o['laqab'],d=o['death']['ah'],c=o['death']['ce'],dn=o['death']['note'],p=o['period'],pl=[[p['key'],p['role']] for p in o['places']],b=o['bio'],sk=so['key'],sw=so['work'],sa=so['author'],se=so['edition'],sc=so['citation'],v=o['verification'],nt=o['notes'])
if not any(s['i']=='luhaydan' for s in E['S']): E['S'].append(conv(luh))
E['C']['bukayriyyah']=['al-Bukayriyyah',911.9,429.2]
newline=line[:line.index('=')+1]+' '+json.dumps(E,ensure_ascii=False,separators=(',',':'))+(';' if line.rstrip().endswith(';') else '')
src=src[:i]+newline+src[j:]
# source short
old='watan: "al-Waṭan obituary",'
assert src.count(old)==1
src=src.replace(old, old+' "watan-luhaydan": "al-Waṭan obituary",',1)
# alias
a=src.index('const ALIAS: Record<string, string> = {'); b=src.index('};',a)
assert 'luhaydan' not in src[a:b]
src=src[:b]+'  luhaydan: "Luhaidan Luhaydan Lehaidan Luhaidaan Luhaidan",\n'+src[b:]
open(CP,'w').write(src)
print('json notes cleaned',len(changed)); print('page notes cleaned',len(pchanged))
for c in pchanged: print(c[0],'|',c[3])
from collections import Counter
print(len(E['S']),Counter(s['p'] for s in E['S']))
print('siyar',sum(1 for s in E['S'] if s['sk']=='siyar'),'places',len(set(k for s in E['S'] for k,_ in s['pl'])))
print('son present', any('abu-bakr' in s['i'] for s in E['S']))
