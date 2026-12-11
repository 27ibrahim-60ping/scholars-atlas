# -*- coding: utf-8 -*-
# Later-period revision (10 Dec 2026) + user-requested re-inclusions. Exec'd after data_src.py.
REMOVED = {
 'ibn-al-wazir':"Raised and active in the Zaydi school of Yemen; his creed is not clearly Atharī, so he fails the strict later-period test.",
 'ibn-nasir-al-din':"A Shāfiʿī ḥadīth master who defended Ibn Taymiyyah, but the source used does not establish an Atharī creed; borderline, removed under the strict test.",
 'mardawi':"A Ḥanbalī in fiqh (the madhhab's great taṣḥīḥ authority); his creed is not clearly documented as Atharī.",
 'ibn-al-mibrad':"A Ḥanbalī ḥadīth scholar and jurist; the source used does not establish a clearly Atharī creed.",
 'hajjawi':"A Ḥanbalī jurist (author of Zād al-Mustaqniʿ); creed not clearly documented as Atharī.",
 'mari-karmi':"A Ḥanbalī jurist whose writing on the attributes (Aqāwīl al-Thiqāt) mixes tafwīḍ and taʾwīl positions.",
 'buhuti':"A Ḥanbalī jurist (Kashshāf al-Qināʿ); his creed is not clearly documented as Atharī.",
 'saffarini':"A Ḥanbalī whose creed commentary (Lawāmiʿ al-Anwār) contains kalām-influenced statements that later Najdī scholars criticised.",
}
S[:] = [x for x in S if x['id'] not in REMOVED]
S[:] = [x for x in S if x['id'] not in ('ibn-baz','albani','ibn-uthaymin','muqbil')]
# Muḥammad ibn ʿAbd al-Wahhāb: re-cite from al-Durar al-Saniyyah
S[:] = [x for x in S if x['id']!='miaw']
PERIOD = {}
NEWSRC = {}
def per(id,p): PERIOD[id]=p

# ---------- user-requested re-inclusions (outside the strict creed test) ----------
UN = "Included at the user's explicit request, outside the atlas's strict Atharī criterion."
s('abd-al-razzaq',"ʿAbd al-Razzāq al-Ṣanʿānī","عبد الرزاق بن همام بن نافع الحميري الصنعاني","Abū Bakr",211,
 ['sana:lived'],"Ḥāfiẓ of Yemen and author of the Muṣannaf. Aḥmad reports from him that he was born in 126; he kept company with Maʿmar for eight years. He died in Shawwāl 211.",'siyar',9,563,220,'سنة إحدى عشرة ومائتين',notes=UN)
s('ibn-hazm',"Ibn Ḥazm al-Andalusī","علي بن أحمد بن سعيد بن حزم القرطبي","Abū Muḥammad",456,
 ['qurtubah:born','lablah:lived'],"Born at Qurṭubah in 384, he first followed the Shāfiʿīs and then the Ẓāhirī school, which he defended to the end. Expelled by the rulers and with some of his books burnt, he withdrew to a village in the countryside of Lablah. His son recorded his death on the evening of Sunday, 28 Shaʿbān 456.",'siyar',18,184,99,'سنة ست وخمسين وأربع مائة',notes=UN)
s('bayhaqi',"Abū Bakr al-Bayhaqī","أحمد بن الحسين بن علي بن موسى الخسروجردي البيهقي","Abū Bakr",458,
 ['bayhaq:born','naysabur:died','bayhaq:origin'],"Ḥāfiẓ and faqīh of Khurāsān, born in Shaʿbān 384. He died at Naysābūr on 10 Jumādā al-Ūlā 458 and was carried to Bayhaq, whose chief town is Khusrawjird, for burial.",'siyar',18,163,86,'سنة ثمان وخمسين',notes=UN)
s('qadi-iyad',"al-Qāḍī ʿIyāḍ","عياض بن موسى بن عياض اليحصبي السبتي","Abū al-Faḍl",544,
 ['sabtah:lived','marrakush:died'],"A Mālikī of al-Andalus by descent, of Sabtah. Born in 476, he died away from his homeland and was buried at Marrākush in 544 (his son gives the night of 9 Jumādā al-Ākhirah).",'siyar',20,212,136,'سنة أربع وأربعين وخمس مائة',notes=UN)
s('ibn-al-jawzi',"Abū al-Faraj ibn al-Jawzī","عبد الرحمن بن علي بن محمد القرشي البكري البغدادي","Abū al-Faraj",597,
 ['baghdad:lived','baghdad:died'],"Ḥanbalī preacher and author of Zād al-Masīr, of Baghdad, born around 509–10. He died in his house at Qaṭfatā (Baghdad) on the night of 13 Ramaḍān 597. Al-Dhahabī regrets that he went into taʾwīl and differed from his imam.",'siyar',21,365,192,'سنة سبع وتسعين وخمس مائة',laqab="Jamāl al-Dīn",notes=UN)
s('nawawi',"Muḥyī al-Dīn al-Nawawī","يحيى بن شرف بن مري الحزامي الحوراني النووي الشافعي","Abū Zakariyyā",676,
 ['nawa:born','dimashq:lived','madinah:travelled','quds:travelled','nawa:died'],"Born in Muḥarram 631, he came to Damascus in 649 and lived at the Rawāḥiyyah school; he headed Dār al-Ḥadīth from 665. He visited Jerusalem, returned to Nawā, fell ill at his father's house and died there on 24 Rajab 676. Author of the commentary on Ṣaḥīḥ Muslim, Riyāḍ al-Ṣāliḥīn and al-Adhkār.",'tadhkira',4,174,1162,'سنة ست وسبعين وستمائة',laqab="Muḥyī al-Dīn",notes=UN+" Not in Siyar; cited from al-Dhahabī's Tadhkirat al-Ḥuffāẓ.")
s('ibn-hajar',"Ibn Ḥajar al-ʿAsqalānī","أحمد بن علي بن محمد العسقلاني المصري القاهري الشافعي","Abū al-Faḍl",852,
 ['misr:born','qahirah:lived','qahirah:died'],"Shihāb al-Dīn, al-Sakhāwī's own teacher. Born on 22 Shaʿbān 773 in Old Cairo (Miṣr al-ʿAtīqah) and raised an orphan, he served as chief judge for over twenty-one years and left the office in Jumādā al-Ākhirah 852. He died at the end of Dhū al-Ḥijjah 852.",'daw',2,36,104,'إلى أن توفي في أواخر ذي الحجة سنة اثنتين وخمسين',laqab="Shihāb al-Dīn",notes=UN)
s('suyuti',"Jalāl al-Dīn al-Suyūṭī","عبد الرحمن بن أبي بكر بن محمد الأسيوطي الخضيري الشافعي","Abū al-Faḍl",911,
 ['qahirah:lived','qahirah:died'],"Shāfiʿī author of the comprehensive works. Born after sunset on the eve of 1 Rajab 849, he lost his father at five. He died before dawn on Friday 19 Jumādā al-Ūlā 911 in his house at Rawḍat al-Miqyās, after a week's illness.",'kawakib',1,227,461,'سنة إحدى عشرة وتسعمائة',laqab="Jalāl al-Dīn",notes=UN+" Al-Ḍawʾ al-Lāmiʿ (4/65, no. 203) has his entry but was written before he died, so al-Kawākib is used.")
s('mubarakfuri',"ʿAbd al-Raḥmān al-Mubārakfūrī","عبد الرحمن بن عبد الرحيم المباركفوري الأعظم كدهي","",1353,
 ['mubarakpur:born','dihli:travelled','arah:taught','kalkatta:taught','mubarakpur:lived'],"Author of Tuḥfat al-Aḥwadhī. Born at Mubārakpūr (Aʿẓamgaṛh) in 1283, he took ḥadīth in Delhi from Nadhīr Ḥusayn, taught at Ārah and Calcutta, and spent three years with Shams al-Ḥaqq al-ʿAẓīmābādī helping to finish ʿAwn al-Maʿbūd. He returned to Mubārakpūr and died on 16 Shawwāl 1353. The source calls him 'a strong defender of the Ahl al-Ḥadīth'.",'nuzhat',8,1272,None,'من شوال سنة ثلاث وخمسين وثلاثمائة وألف',notes="Not in al-Aʿlām. Nuzhat al-Khawāṭir gives no explicit death place; he had returned to Mubārakpūr, which is marked as his last home.")

# ---------- Najd: al-Durar al-Saniyyah, vol. 16 (biographies) ----------
D16='dsn'
s('miaw',"Muḥammad ibn ʿAbd al-Wahhāb","محمد بن عبد الوهاب بن سليمان بن علي التميمي النجدي","Abū ʿAlī",1206,
 ['uyaynah:born','madinah:travelled','basrah:travelled','ahsa:travelled','huraymila:lived','uyaynah:lived','diriyyah:lived','diriyyah:died'],"Shaykh al-Islām of Najd. Born in 1115 at al-ʿUyaynah, where he learned the Qurʾān before ten, he made the Ḥajj, stayed two months in Madinah, and travelled for knowledge to Basrah and the Ḥijāz several times and to al-Aḥsāʾ. Back in Najd he joined his father at Ḥuraymilāʾ, moved to al-ʿUyaynah under its emir ʿUthmān ibn Muʿammar, then migrated to al-Dirʿiyyah, where Muḥammad ibn Saʿūd supported the call to tawḥīd. He died in 1206.",D16,16,315,None,'١٢٠٦',notes="Ibn Qāsim's biography begins at 16/314–15; the death year is stated at 16/327 and 16/340. Death place (al-Dirʿiyyah) is not stated in this volume; al-Aʿlām 6/257 places it there.")
s('abd-allah-miaw',"ʿAbd Allāh ibn Muḥammad ibn ʿAbd al-Wahhāb","عبد الله بن الشيخ محمد بن عبد الوهاب","",1242,
 ['diriyyah:born','diriyyah:lived','qahirah:died'],"Scholar and muftī of Najd after his father, born at al-Dirʿiyyah and taught by his father, expert in tafsīr and uṣūl al-dīn. He was taken to Egypt in 1233 and died there in 1242.",D16,16,376,None,'١٢٤٢',notes="The source says he died in 'Miṣr'; Cairo is marked.")
s('husayn-miaw',"Ḥusayn ibn Muḥammad ibn ʿAbd al-Wahhāb","حسين بن الشيخ محمد بن عبد الوهاب","",1224,
 ['diriyyah:lived','diriyyah:died'],"Taught by his father; versed in uṣūl, furūʿ and tafsīr, with gatherings full of jurists and muḥaddiths. He died at al-Dirʿiyyah in Rabīʿ al-Ākhir 1224.",D16,16,380,None,'١٢٢٤')
s('ali-miaw',"ʿAlī ibn Muḥammad ibn ʿAbd al-Wahhāb","علي بن الشيخ محمد بن عبد الوهاب","",None,
 ['qahirah:died'],"A learned, trustworthy and ascetic faqīh, taught by his father. He died in Egypt.",D16,16,382,None,None,dnote="The source gives no death year.",notes="Death year not stated in al-Durar al-Saniyyah; 'Miṣr' is marked as Cairo.")
per('ali-miaw','later')
s('hamad-ibn-muammar',"Ḥamad ibn Nāṣir ibn Muʿammar","حمد بن ناصر بن عثمان بن معمر","",1225,
 ['diriyyah:taught','makkah:taught','makkah:died'],"A mujtahid and ḥāfiẓ of the Dirʿiyyah school, judge at al-Dirʿiyyah and elsewhere. Imam Saʿūd sent him to Makkah as judge and teacher; he died there in the last ten days of Dhū al-Ḥijjah 1225 and was prayed over beneath the Kaʿbah.",D16,16,382,None,'١٢٢٥')
s('sulayman-ibn-abd-allah',"Sulaymān ibn ʿAbd Allāh","سليمان بن عبد الله بن الشيخ محمد بن عبد الوهاب","",1233,
 ['diriyyah:lived'],"Grandson of Muḥammad ibn ʿAbd al-Wahhāb, born in 1200, a ḥāfiẓ of ḥadīth who said he knew the ḥadīth narrators better than the men of al-Dirʿiyyah. He began Taysīr al-ʿAzīz al-Ḥamīd, a commentary on Kitāb al-Tawḥīd. He was killed by Ibrāhīm Pasha in 1233.",D16,16,384,None,'١٢٣٣')
s('abd-al-aziz-husayn',"ʿAbd al-ʿAzīz al-Ḥuṣayyin","عبد العزيز بن عبد الله بن إبراهيم الحصين الناصري","",1237,
 ['washm:taught'],"Ascetic Ḥanbalī faqīh and judge of al-Washm under Imam ʿAbd al-ʿAzīz ibn Muḥammad and early in Saʿūd's reign; ʿAbd Allāh Abā Buṭayn studied with him. He wrote an epistle on the meaning of tawḥīd and died on 13 Rajab 1237.",D16,16,387,None,'١٢٣٧',notes="Al-Washm is a district; its marker is approximate.")
s('abd-al-aziz-ibn-muammar',"ʿAbd al-ʿAzīz ibn Ḥamad ibn Muʿammar","عبد العزيز بن حمد بن ناصر بن معمر","",1244,
 ['diriyyah:born','bahrayn:died'],"Born at al-Dirʿiyyah and taught by his father, by ʿAbd Allāh and ʿAlī, sons of the Shaykh, and by Ḥusayn ibn Ghannām. Author of Minḥat al-Qarīb al-Mujīb against the Christians. He died in al-Baḥrayn in 1244.",D16,16,389,None,'١٢٤٤')
s('abd-al-rahman-ibn-hasan',"ʿAbd al-Raḥmān ibn Ḥasan Āl al-Shaykh","عبد الرحمن بن حسن بن الشيخ محمد بن عبد الوهاب","",1285,
 ['diriyyah:born','misr:lived'],"Grandson of the Shaykh, called 'the second renewer'. Born at al-Dirʿiyyah in 1196 and taught by his grandfather and uncles, he also studied with the scholars of Egypt while there with his uncles. He died on 8 Dhū al-Ḥijjah 1285. Author of Fatḥ al-Majīd.",D16,16,404,None,'١٢٨٥',notes="Death place not stated in the entry.")
s('abd-al-latif',"ʿAbd al-Laṭīf ibn ʿAbd al-Raḥmān","عبد اللطيف بن عبد الرحمن بن حسن آل الشيخ","",1292,
 ['diriyyah:born','misr:lived'],"Born at al-Dirʿiyyah in 1225; at eight he was taken to Egypt with his father and uncles and studied there with them. His students came from Najd, Egypt and al-Aḥsāʾ. He died on 4 Dhū al-Ḥijjah 1292.",D16,16,413,None,'١٢٩٢',notes="Death place not stated in the entry.")
s('aba-butayn',"ʿAbd Allāh Abā Buṭayn","عبد الله بن عبد الرحمن بن عبد العزيز أبا بطين العائذي","",1282,
 ['rawdah:born','shaqra:died'],"'Muftī of the Najdī lands' (Shaykh al-Islām in the source's phrase). Born in al-Rawḍah (Sudayr) in 1194 and raised there, he studied with ʿAbd Allāh son of the Shaykh and others, and died at Shaqrāʾ in 1282.",D16,16,427,None,'١٢٨٢')
s('hamad-ibn-atiq',"Ḥamad ibn ʿAtīq","حمد بن علي بن محمد بن عتيق","",1301,
 ['aflaj:born'],"Born in al-Aflāj (a family note records al-Zulfī instead) and taught by ʿAbd al-Raḥmān ibn Ḥasan and his son ʿAbd al-Laṭīf. A scholar of courage and resolve, with many epistles and refutations. He died in 1301.",D16,16,430,None,'١٣٠١')
s('ishaq-ibn-abd-al-rahman',"Isḥāq ibn ʿAbd al-Raḥmān Āl al-Shaykh","إسحاق بن عبد الرحمن بن حسن آل الشيخ","",1319,
 ['riyadh:born','riyadh:died'],"Muḥaddith and faqīh, born in al-Riyāḍ in 1276, he studied with ʿAbd al-Laṭīf, ʿAbd Allāh ibn ʿAbd al-Laṭīf, Ḥamad ibn ʿAtīq and others. He wrote a refutation of Ibn Ḥanash and died in al-Riyāḍ in 1319.",D16,16,433,None,'١٣١٩')
s('abd-allah-ibn-abd-al-latif',"ʿAbd Allāh ibn ʿAbd al-Laṭīf","عبد الله بن عبد اللطيف بن عبد الرحمن آل الشيخ","Abū ʿAbd al-Malik",1339,
 ['ahsa:born','riyadh:lived'],"Born in al-Aḥsāʾ in 1265, he came to al-Riyāḍ in 1272 and studied with his father, his grandfather and Ḥamad ibn ʿAtīq. Muḥammad ibn Ibrāhīm was among those who elegised him. He died in 1339.",D16,16,459,None,'١٣٣٩')
s('ibn-sahman',"Sulaymān ibn Saḥmān","سليمان بن سحمان","",1349,
 ['saqa:born','riyadh:died'],"Poet and polemicist of the Najdī call, author of many refutations. Born in 1268 at al-Saqā near Abhā and raised there, he died in al-Riyāḍ in 1349.",D16,16,444,None,'١٣٤٩')
s('sad-ibn-atiq',"Saʿd ibn Ḥamad ibn ʿAtīq","سعد بن حمد بن علي بن عتيق","",1349,
 ['aflaj:born','riyadh:died'],"Born at al-ʿAmmār in al-Aflāj and taught by his father, he travelled for about nine years for knowledge and studied with Nadhīr Ḥusayn al-Dihlawī and Ṣiddīq Ḥasan Khān. He died in al-Riyāḍ on 13 Jumādā al-Ūlā 1349.",D16,16,453,None,'١٣٤٩',notes="Al-ʿAmmār is a village of al-Aflāj; the al-Aflāj marker is used.")
s('ibn-humayd',"ʿAbd Allāh ibn Muḥammad ibn Ḥumayd","عبد الله بن محمد بن حميد","",1402,
 ['riyadh:born'],"Born in al-Riyāḍ in 1329, he lost his sight in childhood, memorised the Qurʾān and studied with Ḥamad ibn Fāris, Saʿd ibn ʿAtīq and others. He died on 20 Dhū al-Qaʿdah 1402.",D16,16,476,None,'١٤٠٢',notes="His later offices and death place are not stated in this entry.")
s('ibn-baz',"ʿAbd al-ʿAzīz ibn Bāz","عبد العزيز بن عبد الله بن باز","",1420,
 ['riyadh:born','riyadh:lived'],"Muḥaddith and faqīh. Born in al-Riyāḍ in 1330, he lost his sight in 1350, memorised the Qurʾān before puberty and studied with the scholars of al-Riyāḍ, among them Muḥammad ibn ʿAbd al-Laṭīf, Ṣāliḥ ibn ʿAbd al-ʿAzīz Āl al-Shaykh, Saʿd ibn ʿAtīq and Muḥammad ibn Ibrāhīm. He was appointed a judge in 1357.",D16,16,484,None,None,status='partial',dnote="Death year (1420) not checked: the source was written in his lifetime.",notes="Al-Durar al-Saniyyah 16/484 was written while he was alive ('ḥafiẓahu Allāh'). His death year and place (1420, al-Ṭāʾif) and his later posts are not stated there and are unverified. Al-Bassām's ʿUlamāʾ Najd could not be accessed.")

# ---------- 14th–15th century AH: other named works ----------
s('harras',"Muḥammad Khalīl Harrās","محمد بن خليل حسن هراس","",1395,
 ['tanta:born','qahirah:lived','makkah:taught'],"Egyptian scholar of creed and author of a commentary on al-ʿAqīdah al-Wāsiṭiyyah. Born at Ṭanṭā in 1916 CE, he graduated from al-Azhar's faculty of Uṣūl al-Dīn with a doctorate in tawḥīd. In 1973 CE he co-founded Jamāʿat al-Daʿwah al-Islāmiyyah in al-Gharbiyyah. He died in 1975 CE.",'wasitiyyah',None,41,None,'(١٩٧٥م)',status='partial',dnote="The tarjamah gives 1975 CE; 1395 AH is the matching Hijri year.",notes="Teaching in Makkah is not stated in the two pages read; that place is unverified.")
s('hammad-ansari',"Ḥammād ibn Muḥammad al-Anṣārī","حماد بن محمد الأنصاري الخزرجي السعدي","Abū ʿAbd al-Laṭīf",1418,
 ['tadmakkat:born','makkah:lived','riyadh:lived','madinah:taught','madinah:died'],"Muḥaddith of Madinah. Born in 1344 at Tādmakkah in Mali, he came to Makkah, moved to al-Riyāḍ in 1373 where he attended Muḥammad ibn Ibrāhīm, and in 1385 settled in Madinah to teach at the Islamic University, remaining there until his death in 1418.",'majmu-hammad',1,28,None,'سنة ١٤١٨',notes="Al-Muʿjam al-Jāmiʿ gives his birth as 1343. Birth at p. 28; the 1385 move and death at p. 13 of vol. 1.")
s('jami',"Muḥammad Amān al-Jāmī","محمد أمان بن علي جامي علي","Abū Aḥmad",1416,
 ['harar:born','riyadh:lived','madinah:taught'],"Born, according to his official papers, in 1349 at Ṭaghā Ṭāb in the Harar region of Ethiopia, where he learned the Qurʾān and Shāfiʿī fiqh. In Saudi Arabia he studied with Muḥammad ibn Ibrāhīm and others, and Ibn Bāz chose him to teach creed at the Islamic University of Madinah.",'mujam',None,275,None,None,status='partial',dnote="Death year (1416) and place not checked against the source.",notes="Source is al-Muʿjam al-Jāmiʿ, an online compilation by members of Multaqā Ahl al-Ḥadīth, not a printed tarjamah. His published tarjamah could not be accessed. Harar lies south of the map frame.")
s('najmi',"Aḥmad ibn Yaḥyā al-Najmī","أحمد بن يحيى بن محمد بن شبير النجمي","",1429,
 ['najamiyyah:born','samitah:taught'],"Muḥaddith and muftī of the Jāzān region. Born at al-Najāmiyyah on 22 Shawwāl 1346, he read the Qurʾān in the village schools and then studied under ʿAbd Allāh al-Qarʿāwī and Ḥāfiẓ al-Ḥakamī.",'mujam',None,29,None,None,status='partial',dnote="Written in his lifetime; death year (1429) not checked.",notes="Source is al-Muʿjam al-Jāmiʿ, reproducing a tarjamah by his student Muḥammad ibn Hādī al-Madkhalī (an online compilation, not a printed work).")
s('zayd-madkhali',"Zayd ibn Muḥammad al-Madkhalī","زيد بن محمد بن هادي المدخلي","",1435,
 ['rukubah:born','samitah:taught'],"Born in 1357 at al-Rukūbah, he studied at the Salafī school of Ṣāmiṭah, joined Ḥāfiẓ al-Ḥakamī at Bīsh in 1368, graduated from the Sharīʿah college in al-Riyāḍ and taught at the Ṣāmiṭah institute until 1417. He founded a Salafī library there in 1416.",'mujam',None,76,None,None,status='partial',dnote="Written in his lifetime; death year (1435) not checked.",notes="Source is al-Muʿjam al-Jāmiʿ, an online compilation by members of Multaqā Ahl al-Ḥadīth.")
s('rabi',"Rabīʿ ibn Hādī al-Madkhalī","ربيع بن هادي بن محمد عمير المدخلي","",None,
 ['jaradiyah:born','samitah:lived','madinah:taught'],"Muḥaddith of the Madākhilah of Jāzān. Born at the end of 1351 at al-Jarādiyyah, west of Ṣāmiṭah, he lost his father as an infant and studied at Ṣāmiṭah under Ḥāfiẓ al-Ḥakamī, Aḥmad al-Najmī and Muḥammad Amān al-Jāmī.",'mujam',None,72,None,None,status='partial',dnote="Living when the source was compiled; current status not checked.",notes="Source is al-Muʿjam al-Jāmiʿ, an online compilation. Teaching in Madinah is not stated in the extract read and is unverified.")
per('rabi','later')

# ---------- named source, text not accessed: every field unverified ----------
UV = "The named work could not be accessed, so every detail here is unverified."
s('albani',"Muḥammad Nāṣir al-Dīn al-Albānī","محمد ناصر الدين الألباني","Abū ʿAbd al-Raḥmān",1420,
 ['ishqudrah:born','dimashq:lived','madinah:taught','amman:died'],"Muḥaddith of the age in ḥadīth grading (taṣḥīḥ and taḍʿīf).",'hayat-albani',None,None,None,None,status='unverified',notes=UV)
s('ibn-uthaymin',"Muḥammad ibn Ṣāliḥ al-ʿUthaymīn","محمد بن صالح العثيمين","Abū ʿAbd Allāh",1421,
 ['unayzah:born','unayzah:taught','jiddah:died'],"Faqīh of ʿUnayzah and a student of al-Saʿdī.",'jami-uthaymin',None,None,None,None,status='unverified',notes=UV)
s('muqbil',"Muqbil ibn Hādī al-Wādiʿī","مقبل بن هادي الوادعي","Abū ʿAbd al-Raḥmān",1422,
 ['dammaj:born','madinah:travelled','dammaj:taught','jiddah:died'],"Muḥaddith of Yemen and founder of the Dār al-Ḥadīth at Dammāj.",'tarjamat-muqbil',None,None,None,None,status='unverified',notes=UV+" His autobiography was written in his lifetime, so it would not give his death date in any case.")
s('hafiz-hakami',"Ḥāfiẓ ibn Aḥmad al-Ḥakamī","حافظ بن أحمد الحكمي","",1377,
 ['samitah:taught','makkah:died'],"Scholar of creed in Jāzān and author of Maʿārij al-Qabūl. Teacher of Aḥmad al-Najmī, Rabīʿ al-Madkhalī and Zayd al-Madkhalī. (That last point is attested in al-Muʿjam al-Jāmiʿ.)",'hayat-hakami',None,None,None,None,status='unverified',notes=UV)
s('ithyubi',"Muḥammad ibn ʿAlī Ādam al-Ithyūbī","محمد بن علي بن آدم الإتيوبي الولوي","",1442,
 ['makkah:taught'],"Ethiopian muḥaddith who taught at Dār al-Ḥadīth al-Khayriyyah in Makkah; author of Dhakhīrat al-ʿUqbā on Sunan al-Nasāʾī and al-Baḥr al-Muḥīṭ al-Thajjāj on Ṣaḥīḥ Muslim.",'ref-ithyubi',None,None,None,None,status='unverified',notes="No published tarjamah could be located in an accessible text. Every detail here, including his death year, is unverified.")
s('afifi',"ʿAbd al-Razzāq ʿAfīfī","عبد الرزاق عفيفي عطية","",1415,
 ['misr:lived','riyadh:died'],"Egyptian scholar of creed and uṣūl, later a member of the Permanent Committee for Fatwā in al-Riyāḍ.",'fatawa-afifi',None,None,None,None,status='unverified',notes=UV+" The introductory pages read contained no biography.")
s('hilali',"Taqī al-Dīn al-Hilālī","محمد تقي الدين بن عبد القادر الهلالي","",1407,
 ['sijilmasa:born','madinah:taught','dar-al-bayda:died'],"Moroccan Salafī scholar and teacher at the Islamic University of Madinah.",'tarjamat-hilali',None,None,None,None,status='unverified',notes=UV)
s('abbad',"ʿAbd al-Muḥsin al-ʿAbbād","عبد المحسن بن حمد العباد البدر","",None,
 ['zulfi:born','madinah:taught'],"Muḥaddith of Madinah and long-serving teacher at the Prophet's Mosque and the Islamic University.",'none',None,None,None,None,status='unverified',dnote="Living, as far as known (not checked).",notes="No published biography was checked. Every detail here is unverified.")
s('fawzan',"Ṣāliḥ al-Fawzān","صالح بن فوزان بن عبد الله الفوزان","",None,
 ['shimasiyyah:born','riyadh:lived'],"Member of the Council of Senior Scholars of Saudi Arabia and of its Permanent Committee for Fatwā.",'none',None,None,None,None,status='unverified',dnote="Living, as far as known (not checked).",notes="No published biography was checked. Every detail here is unverified.")
s('salih-al-shaykh',"Ṣāliḥ ibn ʿAbd al-ʿAzīz Āl al-Shaykh","صالح بن عبد العزيز بن محمد بن إبراهيم آل الشيخ","",None,
 ['riyadh:lived'],"Grandson of Muḥammad ibn Ibrāhīm and a teacher of creed and ḥadīth in al-Riyāḍ.",'none',None,None,None,None,status='unverified',dnote="Living, as far as known (not checked).",notes="No published biography was checked. Every detail here is unverified.")
for k in ('albani','ibn-uthaymin','muqbil','hafiz-hakami','ithyubi','afifi','hilali','abbad','fawzan','salih-al-shaykh','rabi','ali-miaw'): per(k,'later')

NEWSRC.update({
 'dsn':dict(work="al-Durar al-Saniyyah fī al-Ajwibah al-Najdiyyah",author="compiled by ʿAbd al-Raḥmān ibn Muḥammad ibn Qāsim (d. 1392)",ar="الدرر السنية في الأجوبة النجدية",edition="6th ed., 1417/1996; vol. 16, biographies of the authors"),
 'tadhkira':dict(work="Tadhkirat al-Ḥuffāẓ",author="al-Dhahabī (d. 748)",ar="تذكرة الحفاظ",edition="Dār al-Kutub al-ʿIlmiyyah, Beirut, 1st ed., 1419/1998"),
 'nuzhat':dict(work="Nuzhat al-Khawāṭir (al-Iʿlām bi-man fī Tārīkh al-Hind min al-Aʿlām)",author="ʿAbd al-Ḥayy al-Ḥasanī (d. 1341), completed by his son",ar="نزهة الخواطر",edition="Dār Ibn Ḥazm, Beirut, 1420/1999 (continuous pagination); vol. 8"),
 'majmu-hammad':dict(work="al-Majmūʿ fī Tarjamat al-Muḥaddith Ḥammād ibn Muḥammad al-Anṣārī",author="ʿAbd al-Awwal ibn Ḥammād al-Anṣārī (his son)",ar="المجموع في ترجمة المحدث حماد الأنصاري",edition="1st ed., 2 vols"),
 'wasitiyyah':dict(work="Sharḥ al-ʿAqīdah al-Wāsiṭiyyah, introductory tarjamah of the author",author="Muḥammad Khalīl Harrās; tarjamah in the edition of ʿAlawī al-Saqqāf",ar="شرح العقيدة الواسطية (ترجمة موجزة للمؤلف)",edition="Dār al-Hijrah, al-Khobar, 3rd ed., 1415"),
 'mujam':dict(work="al-Muʿjam al-Jāmiʿ fī Tarājim al-ʿUlamāʾ wa-Ṭalabat al-ʿIlm al-Muʿāṣirīn",author="members of Multaqā Ahl al-Ḥadīth (online compilation)",ar="المعجم الجامع في تراجم العلماء وطلبة العلم المعاصرين",edition="al-Maktabah al-Shāmilah digital edition (not a printed book)"),
 'hayat-albani':dict(work="Ḥayāt al-Albānī wa-Āthāruh wa-Thanāʾ al-ʿUlamāʾ ʿalayh",author="Muḥammad ibn Ibrāhīm al-Shaybānī",ar="حياة الألباني وآثاره وثناء العلماء عليه",edition="not accessed"),
 'jami-uthaymin':dict(work="al-Jāmiʿ li-Ḥayāt al-ʿAllāmah Muḥammad ibn Ṣāliḥ al-ʿUthaymīn al-ʿIlmiyyah",author="",ar="الجامع لحياة العلامة محمد بن صالح العثيمين العلمية",edition="not accessed"),
 'tarjamat-muqbil':dict(work="Tarjamat Abī ʿAbd al-Raḥmān Muqbil ibn Hādī al-Wādiʿī",author="Muqbil ibn Hādī al-Wādiʿī (autobiography)",ar="ترجمة أبي عبد الرحمن مقبل بن هادي الوادعي",edition="not accessed"),
 'hayat-hakami':dict(work="al-Shaykh Ḥāfiẓ ibn Aḥmad al-Ḥakamī: Ḥayātuh wa-Āthāruh",author="",ar="الشيخ حافظ بن أحمد الحكمي حياته وآثاره",edition="not accessed"),
 'ref-ithyubi':dict(work="No published tarjamah located",author="",ar="",edition=""),
 'fatawa-afifi':dict(work="Fatāwā wa-Rasāʾil al-Shaykh ʿAbd al-Razzāq ʿAfīfī",author="ʿAbd al-Razzāq ʿAfīfī",ar="فتاوى ورسائل الشيخ عبد الرزاق عفيفي",edition="Dār al-Faḍīlah / Dār Ibn Ḥazm, 2nd ed., 1420/1999; biography not located"),
 'tarjamat-hilali':dict(work="Tarjamat al-Shaykh Taqī al-Dīn al-Hilālī",author="",ar="ترجمة الشيخ تقي الدين الهلالي",edition="not accessed"),
})
NEWGAZ = {
 'lablah':("Lablah (Niebla)","لبلة",37.36,-6.68,['لبلة']),
 'bayhaq':("Bayhaq (Khusrawjird)","بيهق",36.21,57.68,['بيهق','خسروجرد']),
 'sabtah':("Sabtah","سبتة",35.89,-5.32,['سبتة']),
 'marrakush':("Marrākush","مراكش",31.63,-7.99,['مراكش']),
 'nawa':("Nawā","نوى",32.89,36.04,['نوى']),
 'mubarakpur':("Mubārakpūr","مباركبور",26.09,83.29,['مبارك بور','مباركبور']),
 'arah':("Ārah","آره",25.56,84.66,['آره']),
 'kalkatta':("Calcutta","كلكته",22.57,88.36,['كلكته']),
 'ahsa':("al-Aḥsāʾ","الأحساء",25.38,49.59,['الأحساء']),
 'washm':("al-Washm","الوشم",25.30,45.10,['الوشم']),
 'bahrayn':("al-Baḥrayn","البحرين",26.22,50.58,['البحرين']),
 'rawdah':("al-Rawḍah (Sudayr)","الروضة",25.58,45.62,['الروضة']),
 'shaqra':("Shaqrāʾ","شقراء",25.25,45.25,['شقراء']),
 'aflaj':("al-Aflāj","الأفلاج",22.28,46.72,['الأفلاج']),
 'saqa':("al-Saqā (near Abhā)","السقا",18.25,42.45,['السقا']),
 'tanta':("Ṭanṭā","طنطا",30.79,31.00,['طنطا']),
 'tadmakkat':("Tādmakkah","تادمكة",18.77,1.21,['تاد مكة','تادمكة']),
 'harar':("Harar","هرر",9.31,42.12,['هرر']),
 'najamiyyah':("al-Najāmiyyah","النجامية",16.64,42.90,['النجامية']),
 'rukubah':("al-Rukūbah","الركوبة",16.70,42.99,['الركوبة']),
 'jaradiyah':("al-Jarādiyyah","الجرادية",16.58,42.88,['الجرادية']),
 'samitah':("Ṣāmiṭah","صامطة",16.60,42.94,['صامطة','سامطة']),
 'sijilmasa':("Sijilmāsah","سجلماسة",31.28,-4.27,[]),
 'dar-al-bayda':("al-Dār al-Bayḍāʾ","الدار البيضاء",33.57,-7.59,[]),
 'zulfi':("al-Zulfī","الزلفي",26.30,44.81,[]),
 'shimasiyyah':("al-Shimāsiyyah","الشماسية",26.31,44.26,[]),
}
APPROX = {'washm','saqa','najamiyyah','rukubah','jaradiyah','tadmakkat','harar','rawdah'}

CITE={}
exec(open('/workspace/scholars-atlas/data_round3.py').read())
