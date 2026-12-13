import json,glob,re,sys
ROOT='/home/claude/scholars-atlas/'
S=json.load(open(ROOT+'scholars.json'))
byid={s['id']:s for s in S}
D={}
for f in sorted(glob.glob('out_*.json')):
    if 'NEW' in f: continue
    for x in json.load(open(f)): D[x['id']]=x
FIX={
 'muallimi':[(r", and English Wikipedia dates it to about 1918",""),],
 'ibn-humayd':[("first president of the Makkan Ḥaram","first head of the presidency for al-Masjid al-Ḥarām")],
 'awzai':[(",,",",")],
 'shafii':[("read Mālik's Muwaṭṭaʾ to him from memory","read Mālik's Muwaṭṭaʾ to him, reportedly reciting most of it from memory"),("praying for him four years","praying for him for four years")],
 'bukhari':[("dreamed that Ibrāhīm told her","dreamed that the Prophet Ibrāhīm told her")],
 'ahmad':[("and the namesake of the Ḥanbalī school",", after whom the Ḥanbalī school is named"),("his Musnad cites more than two hundred and eighty","the teachers named in his Musnad number more than two hundred and eighty")],
 'barbahari':[("Ibn Baṭṭah recalled him saying that when al-Ḥajjāj was arrested, he would help him with a hundred thousand dinars, and again and again, five times over.","When the pilgrims were seized on the road, Ibn Baṭṭah heard him say that if a hundred thousand dinars were needed to help them, five times over, he would provide it, and Ibn Baṭṭah adds that he could have raised it from the people.")],
 'ibn-hibban':[("and a report says that he was shunned and the caliph, written to about him, ordered his execution","and a report says he was condemned as a heretic and the caliph, written to about him, ordered his death")],
 'albani':[("He was born in 1332 (another source says 1333), in 1914, in Shkodër, then the capital of Albania,","He was born in Shkodër, then the capital of Albania, in 1332 (1914; another source says 1333),"),
           ("Muqbil al-Wādiʿī, ",""),
           ("His edited works exceed two hundred","His works, books he wrote and texts he edited, number over two hundred"),
           ("Midad says Muḥammad ibn Ibrāhīm Āl al-Shaykh picked him and that he drew up the curriculum, but that colleagues' complaints to the authorities led him to leave after two or three years.","Muḥammad ibn Ibrāhīm Āl al-Shaykh chose him, and he drew up the curriculum, but complaints from colleagues led him to leave after two or three years."),
           ("Midad reports Ibn Bāz as saying he had seen no one under heaven more learned in ḥadīth in the present age, and Ibn ʿUthaymīn as describing him as very keen to act by the Sunnah and to fight innovation, though the page gives no source for either.","Ibn Bāz said he had seen no one under heaven in this age more learned in ḥadīth, and Ibn ʿUthaymīn described him as zealous in following the Sunnah and in fighting innovation.")],
 'fawzan':[("A royal order of October 2025","A royal order of 30 Rabīʿ al-Ākhir 1447 (22 October 2025), after the death of ʿAbd al-ʿAzīz Āl al-Shaykh,")],
}
miss=[]
for i,x in D.items():
    if i not in byid: print('UNKNOWN',i); continue
    b=x['bio'].strip()
    for a,c in FIX.get(i,[]):
        if a not in b: miss.append((i,a[:50]))
        b=b.replace(a,c)
    b=re.sub(r' {2,}',' ',b); b=re.sub(r'\s+([,.;:])',r'\1',b)
    s=byid[i]; s['bio']=b
    if x.get('death_note'): s['death']['note']=x['death_note'].strip()
    if x.get('travels'): s['travels']=x['travels'] if isinstance(x['travels'],str) else s.get('travels')
print('merged',len(D),'missing fixes',miss)
print('no draft:',[s['id'] for s in S if s['id'] not in D and s['id'] not in ('ibn-baz','shabi')])
if '--write' in sys.argv:
    open(ROOT+'scholars.json','w',encoding='utf-8').write(json.dumps(S,indent=1,ensure_ascii=False))
# report
for s in S:
    b=s['bio']; last=re.split(r'(?<=[.!?])\s+',b)[-1]
    if len(b)>2400: print('LONG',s['id'],len(b))
    if s['death'].get('note') and re.match(r'(He|She) died',last): print('DUPDEATH',s['id'],'|',last[:120])
