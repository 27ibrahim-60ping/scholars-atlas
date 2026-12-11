# -*- coding: utf-8 -*-
# Round 3 (10 Dec 2026): user-approved additions only + al-Diya' death-year correction. Exec'd at the end of data_later.py.
AP = "Added at the user's request (round 3, approved list)."

# --- correction: al-Diya' al-Maqdisi ---
for x in S:
    if x['id']=='diya':
        x['death_ah']=643; x['dq']=None; x['status']=None
        x['dnote']="Siyar's own text gives no death date. The Risālah editors' footnote at 23/126 records it from al-Dhahabī's Tārīkh al-Islām: Monday 28 Jumādā al-Ākhirah 643. Al-Dhahabī's Tadhkirat al-Ḥuffāẓ (entry no. 1129) also gives Jumādā al-Ākhirah 643."
        x['notes']="Death year corrected in round 3 from the editors' footnote to Siyar 23/126 (citing Tārīkh al-Islām) and Tadhkirat al-Ḥuffāẓ, entry no. 1129."
        x['bio']="Shaykh, imam, ḥāfiẓ, exemplar and 'the remnant of the Salaf'. Born in 569 at the Blessed Monastery on Qāsiyūn, he devoted himself to knowledge, narration and writing until his death; he built a school beside the Muẓaffarī mosque and 'strove to spread the Sunnah'."

# --- early: Siyar ---
s('hammad-salamah',"Ḥammād ibn Salamah","حماد بن سلمة بن دينار البصري","Abū Salamah",167,
 ['basrah:lived'],"Imam, exemplar and Shaykh al-Islām of Basrah, grammarian, nephew of Ḥumayd al-Ṭawīl. Siyar quotes Aḥmad ibn Ḥanbal: 'If you see a man disparaging Ḥammād ibn Salamah, suspect him.' Al-Madāʾinī dates his death to a Tuesday in Dhū al-Ḥijjah 167; al-Tabūdhakī says he had reached seventy-six.",'siyar',7,444,168,'سنة سبع وستين ومائة',dnote="Siyar notes that one report (166) is a mistake.",notes=AP)
s('humaydi',"al-Ḥumaydī","عبد الله بن الزبير بن عيسى القرشي الأسدي الحميدي المكي","Abū Bakr",219,
 ['makkah:lived','makkah:died'],"Imam, ḥāfiẓ, faqīh and Shaykh of the Ḥaram, author of the Musnad; the companion and transmitter of Sufyān ibn ʿUyaynah. Ibn Saʿd calls him trustworthy and rich in ḥadīth, and dates his death at Makkah to 219, as did al-Bukhārī.",'siyar',10,616,212,'سنة تسع عشرة',dnote="Siyar also reports 220.",notes=AP)
s('ibn-qutaybah',"Ibn Qutaybah","عبد الله بن مسلم بن قتيبة الدينوري","Abū Muḥammad",276,
 ['baghdad:lived','dinawar:lived'],"ʿAllāmah and master of many sciences, author of many works. He settled in Baghdad, where he wrote and compiled, and served as judge of al-Dīnawar. He died suddenly in Rajab 276.",'siyar',13,296,138,'سنة ست وسبعين ومائتين',notes=AP+" Al-Dhahabī adds that he was 'not a man of ḥadīth' but one of the great scholars of language and reports.")

# --- later ---
CITE = globals().get('CITE', {})
s('muallimi',"ʿAbd al-Raḥmān al-Muʿallimī al-Yamānī","عبد الرحمن بن يحيى بن علي بن محمد المعلمي العتمي","",1386,
 ['utmah:born','jizan:lived','haydarabad:lived','makkah:died'],"Faqīh. Born in 1313 and raised in ʿUtmah in Yemen, he went to Jīzān in 1329 under al-Idrīsī, headed its judges and was titled Shaykh al-Islām. After 1341 he worked for about a quarter-century at the Dāʾirat al-Maʿārif in Ḥaydarābād correcting ḥadīth and history books, returned to Makkah in 1371 and became librarian of the Ḥaram library, where he died in 1386. His works include al-Tankīl, against al-Kawtharī, and al-Anwār al-Kāshifah.",'aclam',3,342,None,None,notes=AP+" Al-Aʿlām also reports that he may have died in his bed; he was buried in Makkah.")
s('tuwayjiri',"Ḥamūd al-Tuwayjirī","حمود بن عبد الله بن حمود التويجري","Abū ʿAbd Allāh",1413,
 ['majmaah:born','majmaah:lived'],"Born at al-Majmaʿah on 15 Dhū al-Ḥijjah 1334, he studied for more than twenty-five years with ʿAbd Allāh al-ʿAnqarī, judge of Sudayr, served as a judge from 1368 to 1372 and then declined all posts to write; his works exceed fifty. He died on Tuesday 5 Rajab 1413; Ibn Bāz led his funeral prayer.",'mujam',None,63,None,None,status='partial',notes=AP+" Source is al-Muʿjam al-Jāmiʿ (online compilation). Burial at al-Nasīm cemetery is stated; the city is not, so no death place is mapped.")
s('ghudayyan',"ʿAbd Allāh al-Ghudayyān","عبد الله بن عبد الرحمن الغديان","",1431,
 ['zulfi:born','riyadh:lived','khubar:lived'],"Member of the Council of Senior Scholars and the Permanent Committee for Fatwā. Born in al-Zulfī in 1345, he moved to al-Riyāḍ in 1363, studied with Muḥammad ibn Ibrāhīm and Ibn Bāz, graduated from the Sharīʿah college in 1376, headed the court of al-Khubar and joined the Permanent Committee in 1391.",'watan',None,None,None,None,status='partial',dnote="The report of 19 Jumādā al-Ākhirah 1431 (2 June 2010) says he died 'yesterday'.",notes=AP+" Source is a newspaper obituary, not a published tarjamah.")
CITE['ghudayyan']="al-Waṭan (al-Riyāḍ), obituary, 2 June 2010 / 19 Jumādā al-Ākhirah 1431"
s('mufti-abd-al-aziz',"ʿAbd al-ʿAzīz Āl al-Shaykh","عبد العزيز بن عبد الله بن محمد آل الشيخ","",1447,
 ['riyadh:lived'],"Grand Muftī of Saudi Arabia and head of the Council of Senior Scholars, a descendant of Muḥammad ibn ʿAbd al-Wahhāb. Born in 1943 CE (reports differ between Makkah and al-Riyāḍ) and blind from his twenties, he studied with Muḥammad ibn Ibrāhīm, Ibn Bāz and ʿAbd al-ʿAzīz al-Shathrī, entering the Imām al-Daʿwah institute in al-Riyāḍ in 1954 CE.",'royal-court',None,None,None,None,status='partial',dnote="Deceased: the Saudi Royal Court announced his death on Tuesday 1 Rabīʿ al-Ākhir 1447 (23 September 2025).",notes=AP+" Living/deceased status checked: deceased, per the Royal Court statement quoted by BBC News Arabic on 23 September 2025.")
CITE['mufti-abd-al-aziz']="Saudi Royal Court statement, 23 Sept 2025, quoted in BBC News Arabic (Aḥmad Yaḥyā), 23 Sept 2025"
s('jabiri',"ʿUbayd al-Jābirī","عبيد بن عبد الله بن سليمان الحمداني الجابري","",1444,
 ['faqir:born','mahd:lived','madinah:lived','jiddah:taught','madinah:taught'],"Born in 1357 at al-Faqīr in Wādī al-Farʿ, Madinah region, he moved to Mahd al-Dhahab in 1365 and settled in Madinah in 1374. He studied at Dār al-Ḥadīth and the Islamic University (graduating in 1392, under Ḥammād al-Anṣārī and ʿAbd al-Muḥsin al-ʿAbbād), taught at a school in Jeddah from 1392 to 1396 and at the Islamic University from 1404 to 1417.",'jabiri-tarjamah',None,None,None,None,status='partial',dnote="Death date taken from the notice published 22 November 2022 (28 Rabīʿ al-Ākhir 1444); the notice does not state the day or place.",notes=AP+" Biography transcribed from his own recorded account; death from a published notice (alulama.org, 22 Nov 2022).")
CITE['jabiri']="Tarjamah mukhtaṣarah (Shabakat al-Ājurrī, from his recorded account); death notice, alulama.org, 22 Nov 2022"
s('hasan-banna',"Ḥasan ibn ʿAbd al-Wahhāb al-Bannā","حسن بن عبد الوهاب مرزوق البنا","Abū Shihāb",1442,
 ['qahirah:born','qahirah:lived','madinah:taught'],"Egyptian Salafī scholar of Anṣār al-Sunnah al-Muḥammadiyyah (not Ḥasan al-Bannā of the Muslim Brotherhood, whom his own account names as an opponent). Born in Cairo on 22 October 1925, he followed his brother Muḥammad into Anṣār al-Sunnah and, at his brother's suggestion, was called by Ibn Bāz to teach at the Islamic University of Madinah. He died on 3 Muḥarram 1442.",'banna-sirah',None,None,None,None,status='partial',dnote="Death date and 'Egypt' as place from the header of his biography page; city not stated.",notes=AP+" Source is his own autobiographical account on the site of his recorded lessons.")
CITE['hasan-banna']="Sīrat al-Shaykh Ḥasan ibn ʿAbd al-Wahhāb al-Bannā (his own account), mimham.net"
s('muhammad-banna',"Muḥammad ibn ʿAbd al-Wahhāb al-Bannā","محمد بن عبد الوهاب مرزوق البنا","",1430,
 ['qahirah:lived','riyadh:taught','madinah:taught','makkah:taught','jiddah:died'],"Brother of Ḥasan al-Bannā (Ḥasan calls him “my full brother”, shaqīqī, and his first teacher) and one of the founding generation of Anṣār al-Sunnah in Egypt, which he joined with his colleague Muḥammad Ṣādiq ʿArnūs. He moved with his family to al-Riyāḍ to teach in the Saudi scientific institutes, was chosen by Ibn Bāz to teach at the Islamic University of Madinah on its opening, taught at the Ḥaram in Makkah and directed Islamic guidance in Jeddah. He died in Jeddah on Thursday 12 November 2009.",'multaqa',None,None,None,None,status='partial',dnote="12 November 2009 = 24 Dhū al-Qaʿdah 1430.",notes=AP+" Identified as Ḥasan al-Bannā's brother ('my full brother, Shaykh Muḥammad ʿAbd al-Wahhāb al-Bannā') in Ḥasan's own account; teaching posts and death from the obituary thread.")
CITE['muhammad-banna']="Ḥasan al-Bannā, Sīrah (mimham.net); Arshīf Multaqā Ahl al-Ḥadīth 3, p. 47 (obituary, 12 Nov 2009)"
s('somali',"Muḥammad ibn ʿAbd Allāh al-Ṣūmālī","محمد بن عبد الله بن أحمد الصومالي","",1420,
 ['zabid:travelled','sana:travelled','makkah:lived','madinah:taught','makkah:taught','makkah:died'],"Muḥaddith of the Masjid al-Ḥarām and Dār al-Ḥadīth al-Khayriyyah in Makkah, from the Ogaden. After Shāfiʿī fiqh and Arabic at home, in Ethiopia, Djibouti, Zabīd and Ṣanʿāʾ, he reached Makkah in 1360 and studied at Dār al-Ḥadīth, above all under ʿAbd al-Razzāq Ḥamzah. He taught at the Islamic University of Madinah and in the Ḥaram until 1406, then at home. Muqbil al-Wādiʿī called him the most knowledgeable in ḥadīth in the Ḥijāz. He died on the night of Sunday 3 Ramaḍān 1420.",'subayyil',None,None,None,None,status='partial',dnote="A second obituary (Muḥammad Ḥusayn al-Ṣūmālī) gives 4 Ramaḍān 1420, in a Makkah hospital.",notes=AP+" Kept pending the user's decision on his creed (see report).")
CITE['somali']="ʿUmar al-Subayyil and Ḥasan ʿA. al-Muʿallim, Tarjamat al-Shaykh Muḥammad al-Ṣūmālī (al-Majlis al-ʿIlmī, 2014)"

NEWSRC.update({
 'watan':dict(work="al-Waṭan (Saudi daily), obituary",author="al-Waṭan, al-Riyāḍ",ar="جريدة الوطن",edition="2 June 2010"),
 'royal-court':dict(work="Royal Court statement (BBC News Arabic)",author="Saudi Royal Court; BBC News Arabic",ar="بيان الديوان الملكي",edition="23 September 2025"),
 'jabiri-tarjamah':dict(work="Tarjamah mukhtaṣarah li-l-Shaykh ʿUbayd al-Jābirī",author="transcribed from his own account (Shabakat al-Ājurrī)",ar="ترجمة مختصرة للشيخ عبيد الجابري",edition="online; death notice alulama.org, 22 Nov 2022"),
 'banna-sirah':dict(work="Sīrat al-Shaykh Ḥasan ibn ʿAbd al-Wahhāb al-Bannā",author="Ḥasan al-Bannā (autobiographical)",ar="سيرة الشيخ حسن بن عبد الوهاب البنا",edition="mimham.net"),
 'multaqa':dict(work="Arshīf Multaqā Ahl al-Ḥadīth (obituary thread)",author="al-Maktabah al-Shāmilah al-Ḥadīthah",ar="أرشيف ملتقى أهل الحديث",edition="vol. 3, p. 47 (12 Nov 2009); with Ḥasan al-Bannā's Sīrah"),
 'subayyil':dict(work="Tarjamat al-Shaykh Muḥammad ibn ʿAbd Allāh al-Ṣūmālī",author="ʿUmar ibn Muḥammad al-Subayyil and Ḥasan ʿAbd al-Raḥmān al-Muʿallim",ar="ترجمة الشيخ محمد بن عبد الله الصومالي",edition="al-Majlis al-ʿIlmī (al-Alukah), 18 July 2014"),
})
NEWGAZ.update({
 'utmah':('ʿUtmah','عتمة',14.60,43.98,['عتمة','العتمي']),
 'jizan':('Jīzān','جيزان',16.89,42.55,['جيزان','جازان']),
 'haydarabad':('Ḥaydarābād','حيدر آباد',17.38,78.48,['حيدر آباد','حيدرآباد']),
 'majmaah':('al-Majmaʿah','المجمعة',25.90,45.35,['المجمعة']),
 'khubar':('al-Khubar','الخبر',26.28,50.21,['الخبر']),
 'faqir':('al-Faqīr','الفقير',23.67,39.42,['الفقير']),
 'mahd':('Mahd al-Dhahab','مهد الذهب',23.50,40.86,['مهد الذهب']),
 'zabid':('Zabīd','زبيد',14.20,43.32,['زبيد']),
})
APPROX.update({'faqir','utmah'})
PERIOD.update({k:'later' for k in ['muallimi','tuwayjiri','ghudayyan','mufti-abd-al-aziz','jabiri','hasan-banna','muhammad-banna','somali']})

# --- one transliteration system for place names: full diacritics, historical forms ---
RENAME = {'madinah':'al-Madīnah','basrah':'al-Baṣrah','kufah':'al-Kūfah','baghdad':'Baghdād','bayrut':'Bayrūt','samarra':'Sāmarrāʾ',
 'wasit':'Wāsiṭ','kalkatta':'Kalkattah','bhopal':'Bhūpāl','sudan':'al-Kharṭūm','lablah':'Lablah','saqa':'al-Saqā','rawdah':'al-Rawḍah',
 'bayhaq':'Bayhaq','misr':'Miṣr (al-Fusṭāṭ)','harar':'Harar','tulkarm':'Ṭūlkarm','halab-maqiliyyah':'Ḥalab'}

# --- addition approved by the user (10 Dec 2026, pt10u): Badīʿ al-Dīn al-Rāshidī al-Sindī ---
s('rashidi',"Badīʿ al-Dīn Shāh al-Rāshidī al-Sindī","أبو محمد بديع الدين شاه الراشدي السندي","Abū Muḥammad",1416,
 ['pirjhando:born','makkah:lived','makkah:taught','karachi:died'],"Muḥaddith of Sindh and scholar of Ahl al-Ḥadīth, of the Rāshidī family of Pīr Jhandū. Born in 1342 at the village of Bīr Jhandū (Pīr Jhandū) in Sindh, he studied at the school his father founded at Dargāh Sharīf, taught in his homeland and founded al-Madrasah al-Muḥammadiyyah at New Saʿīd Ābād. In 1395 he emigrated to Makkah and taught in the Masjid al-Ḥarām (al-Bayān: for five years), then returned to Sindh, founded the Ahl al-Ḥadīth society of Sindh and led it until his death. He died in Karātshī on the night of Wednesday 19 Shaʿbān 1416; other biographies give 17 Shaʿbān.",'bayan-99',None,None,None,None,status='partial',dnote="Night of Wednesday 19 Shaʿbān 1416 (al-Bayān 99/110) = 10 January 1996; the biographies on mimham.net and makkahscholars.org give 17 Shaʿbān 1416.",notes="Added at the user's request (approved). Source is an obituary notice in Majallat al-Bayān, sent by ʿAlī b. ʿAbd al-ʿAzīz al-Shibl; birthplace and studies from the biographies on mimham.net (quoting Rabīʿ al-Madkhalī, Tadhkīr al-Nābihīn) and makkahscholars.org.")
CITE['rashidi']="Majallat al-Bayān, issue 99 (Dhū al-Qaʿdah 1416), p. 110, obituary notice sent by ʿAlī b. ʿAbd al-ʿAzīz al-Shibl"
NEWSRC.update({
 'bayan-99':dict(work="Majallat al-Bayān, obituary notice",author="ʿAlī ibn ʿAbd al-ʿAzīz al-Shibl (notice published in al-Bayān)",ar="مجلة البيان",edition="issue 99, Dhū al-Qaʿdah 1416, p. 110"),
})
NEWGAZ.update({
 'pirjhando':('Bīr Jhandū','بيرجنده',25.9909,68.3606,['بيرجنده','بير جهندو']),
 'karachi':('Karātshī','كراتشي',24.8607,67.0011,['كراتشي']),
})
PERIOD.update({'rashidi':'later'})
