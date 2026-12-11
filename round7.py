
import json, copy
SP='/workspace/scholars-atlas/scholars.json'
S=json.load(open(SP))
ids=[s['id'] for s in S]
rm={'abd-al-aziz-ibn-muammar','sad-ibn-atiq'}
S=[s for s in S if s['id'] not in rm]
by={s['id']:s for s in S}

# ogaden sync
som=by['somali']
if not any(p['key']=='ogaden' for p in som['places']):
    som['places'].insert(0,{"key":"ogaden","city":"Ogaden","city_ar":"أوجادين","lat":44.0,"lon":7.0,"role":"born (approximate)","approx":True})

# Rabīʿ: Makkah lived
r=by['rabi']
if not any(p['key']=='makkah' for p in r['places']):
    r['places'].append({"key":"makkah","city":"Makkah","city_ar":"مكة","lat":21.42,"lon":39.83,"role":"lived","approx":False})
r['notes']="Source is al-Muʿjam al-Jāmiʿ, an online compilation. A question put to him on 8 Jumādā al-Ākhirah 1424 is recorded as asked “in his house in Makkah”, so Makkah is marked as a place where he lived; teaching in Madinah is not stated in the extract read and is unverified."

tmpl=copy.deepcopy(by['ghudayyan'])
def mk(id_, name, ar, kunyah, death, period, places, bio, source, ver, notes):
    s=copy.deepcopy(tmpl)
    s.update(id=id_, kunyah=kunyah, laqab=None, period=period, places=places, bio=bio, source=source, verification=ver, evidence_ar=None, notes=notes)
    s['name']={"translit":name,"arabic":ar}
    s['death']=death
    return s

aqil=mk('aqil','ʿAbd Allāh ibn ʿAbd al-ʿAzīz al-ʿAqīl','عبد الله بن عبد العزيز العقيل','Abū ʿAbd al-Raḥmān',
 {"ah":1432,"ce":"2011","note":"Died in King Faisal Specialist Hospital, about 2:10 pm on Tuesday 8 Shawwāl 1432; his funeral prayer was held the next afternoon in the King Khālid mosque in al-Riyāḍ, and he was buried in Umm al-Ḥamām cemetery."},
 'later',
 [{"key":"unayzah","city":"ʿUnayzah","city_ar":"عنيزة","lat":26.08,"lon":43.99,"role":"born","approx":False},
  {"key":"kharj","city":"al-Kharj","city_ar":"الخرج","lat":24.15,"lon":47.31,"role":"lived","approx":False},
  {"key":"riyadh","city":"al-Riyāḍ","city_ar":"الرياض","lat":24.71,"lon":46.68,"role":"lived","approx":False},
  {"key":"unayzah","city":"ʿUnayzah","city_ar":"عنيزة","lat":26.08,"lon":43.99,"role":"lived","approx":False},
  {"key":"riyadh","city":"al-Riyāḍ","city_ar":"الرياض","lat":24.71,"lon":46.68,"role":"died","approx":False}],
 "Ḥanbalī faqīh of Najd, known for his long attachment to ʿAbd al-Raḥmān ibn Nāṣir al-Saʿdī. Born in ʿUnayzah in 1334 (the likeliest date), he served as a judge in Abū ʿArīsh, the Farasān islands, al-Kharj, al-Riyāḍ and ʿUnayzah, then from 1375 as a member of Dār al-Iftāʾ in al-Riyāḍ, working beside Muḥammad ibn Ibrāhīm Āl al-Shaykh, and later as head of the permanent panel of the Supreme Judicial Council until retiring in 1406. He died in al-Riyāḍ on 8 Shawwāl 1432.",
 {"key":"takillah","work":"Tarjamah mūjazah li-Samāḥat al-Shaykh ʿAbd Allāh ibn ʿAbd al-ʿAzīz al-ʿAqīl (obituary biography)","work_ar":"ترجمة موجزة لسماحة الشيخ عبد الله بن عبد العزيز العقيل","author":"Muḥammad Ziyād al-Takillah","edition":"al-Alukah, 19 October 2011 / 23 Dhū al-Qaʿdah 1432","volume":None,"page":None,"entry":None,"citation":"Muḥammad Ziyād al-Takillah, Tarjamah mūjazah li-Samāḥat al-Shaykh ʿAbd Allāh ibn ʿAbd al-ʿAzīz al-ʿAqīl (al-Alukah, 1432/2011)","in_siyar":False},
 'verified-other',
 "Added at the user's request (round 7). Al-Kharj is marked for his judgeship there (1365–66). He was also a judge in Abū ʿArīsh and the Farasān islands (1358–64), which are not on the map.")

qurtubi=mk('qurtubi','Abū ʿAbd Allāh Muḥammad ibn Aḥmad al-Anṣārī al-Qurṭubī','أبو عبد الله محمد بن أحمد الأنصاري القرطبي',None,
 {"ah":671,"ce":"1272–73","note":"Al-Dībāj: he was settled at Munyat Banī Khaṣīb, and died and was buried there in Shawwāl 671."},
 'middle',
 [{"key":"qurtubah","city":"Qurṭubah","city_ar":"قرطبة","lat":37.88,"lon":-4.78,"role":"origin","approx":False},
  {"key":"munya","city":"Munyat Ibn Khaṣīb","city_ar":"منية ابن خصيب","lat":28.11,"lon":30.75,"role":"died","approx":False}],
 "Mālikī mufassir, author of al-Jāmiʿ li-Aḥkām al-Qurʾān, al-Tadhkirah bi-Umūr al-Ākhirah and al-Asnā fī Sharḥ Asmāʾ Allāh al-Ḥusnā. Of Qurṭubah in al-Andalus, he travelled to the East and settled at Munyat Ibn Khaṣīb in Egypt, where he died in Shawwāl 671.",
 {"key":"dibaj","work":"al-Dībāj al-Mudhahhab fī Maʿrifat Aʿyān ʿUlamāʾ al-Madhhab","work_ar":"الديباج المذهب في معرفة أعيان علماء المذهب","author":"Ibn Farḥūn (d. 799)","edition":"al-Maktabah al-Shāmilah digital edition","volume":2,"page":308,"entry":None,"citation":"Ibn Farḥūn, al-Dībāj al-Mudhahhab, 2/308","in_siyar":False},
 'verified-other',
 "Added at the user's request (round 7). Siyar Aʿlām al-Nubalāʾ has no entry for him. Birth: Muʿjam al-Mufassirīn (2/479) calls him “of the people of Qurṭubah”, so the birth marker is his family origin rather than a stated birthplace. Al-Dībāj writes Munyat Banī Khaṣīb; the label uses the form Munyat Ibn Khaṣīb.")

# insert aqil in later, qurtubi in middle near dhahabi? append at end and sort by death later
S.append(aqil); S.append(qurtubi)
json.dump(S,open(SP,'w'),ensure_ascii=False,indent=1)
print(len(S))
