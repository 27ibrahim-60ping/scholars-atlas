
# Each: id, en, ar, kunyah, death_ah, death_note, places, bio, src, ref(vol,page,no), dq (death phrase to verify), extra
S = []
def s(id,en,ar,kun,d,places,bio,src,vol,page,no=None,dq=None,dnote=None,laqab=None,born=None,status=None,notes=None,primary=None):
    S.append(dict(id=id,en=en,ar=ar,kunyah=kun,death_ah=d,places=places,bio=bio,src=src,vol=vol,page=page,no=no,dq=dq,dnote=dnote,laqab=laqab,born=born,status=status,notes=notes,primary=primary))

# ---------------- EARLY (Siyar) ----------------
s('ibn-musayyib',"Saʿīd ibn al-Musayyib","سعيد بن المسيب بن حزن القرشي المخزومي","Abū Muḥammad",94,
 ['madinah:lived','madinah:died'],"Al-Dhahabi calls him the ʿālim of the people of Madinah and the master of the Tābiʿūn in his time. He was born two years into the caliphate of ʿUmar.",'siyar',4,217,88,'أربع وتسعين',dnote="Siyar also records 93 AH.")
s('urwah',"ʿUrwah ibn al-Zubayr","عروة بن الزبير بن العوام الأسدي","Abū ʿAbd Allāh",94,
 ['madinah:lived'],"Son of al-Zubayr, the disciple (ḥawārī) of the Prophet ﷺ. Al-Dhahabi calls him the ʿālim of Madinah and one of its Seven Jurists (al-fuqahāʾ al-sabʿah).",'siyar',4,421,168,'أربع وتسعين',dnote="Siyar also gives 93 AH (Ibn al-Madini and others).")
s('shabi',"ʿĀmir al-Shaʿbī","عامر بن شراحيل الشعبي الهمداني","Abū ʿAmr",104,
 ['kufah:lived'],"The imam and ʿallāmah of his age, of Hamdān. He was born during the caliphate of ʿUmar; his mother was from the captives of Jalūlāʾ.",'siyar',4,294,113,'أربع ومائة',dnote="Siyar gives 104 as the best-known date, with 103, 105 and 106 also reported.")
s('mujahid',"Mujāhid ibn Jabr","مجاهد بن جبر المكي","Abū al-Ḥajjāj",102,
 ['makkah:lived'],"Shaykh of the Qurʾān reciters and the exegetes of Makkah. He narrated a great deal from Ibn ʿAbbās, and is reported to have died while in prostration.",'siyar',4,449,175,'ثنتين ومائة',dnote="Siyar records 100, 102, 103 and 104 AH.")
s('nakhai',"Ibrāhīm al-Nakhaʿī","إبراهيم بن يزيد بن قيس النخعي","Abū ʿImrān",96,
 ['kufah:lived'],"Imam, ḥāfiẓ and the faqīh of Iraq: of Yemeni stock, then a Kufan. His mother Mulaykah was the sister of al-Aswad ibn Yazīd.",'siyar',4,520,213,'ست وتسعين')
s('hasan-basri',"al-Ḥasan al-Baṣrī","الحسن بن أبي الحسن يسار البصري","Abū Saʿīd",110,
 ['madinah:born','basrah:lived','basrah:died'],"Client (mawlā) of Zayd ibn Thābit. His mother was a freedwoman of Umm Salamah, Mother of the Believers, and he was born in Madinah. He died in Rajab 110.",'siyar',4,563,223,'سنة عشر ومائة')
s('ibn-sirin',"Muḥammad ibn Sīrīn","محمد بن سيرين الأنصاري البصري","Abū Bakr",110,
 ['basrah:lived','basrah:died'],"Imam and Shaykh al-Islām of Basrah, client of Anas ibn Mālik, the servant of the Prophet ﷺ. He died in Shawwāl 110, a hundred days after al-Ḥasan al-Baṣrī.",'siyar',4,606,246,'سنة عشر ومائة')
s('ata',"ʿAṭāʾ ibn Abī Rabāḥ","عطاء بن أبي رباح أسلم القرشي مولاهم","Abū Muḥammad",114,
 ['janad:born','makkah:lived','makkah:died'],"Imam, Shaykh al-Islām and the muftī of the Ḥaram. Born at al-Janad in Yemen and raised in Makkah, he narrated from ʿĀʾishah, Umm Salamah, Abū Hurayrah and Ibn ʿAbbās.",'siyar',5,78,29,'أربع عشرة ومائة',dnote="Siyar also reports 117 AH.")
s('zuhri',"Ibn Shihāb al-Zuhrī","محمد بن مسلم بن عبيد الله بن شهاب الزهري","Abū Bakr",124,
 ['madinah:lived','dimashq:travelled'],"Imam and the ḥāfiẓ of his time, a Qurashī of Madinah who settled in al-Shām. Al-Dhahabi reports the saying that no one was more learned in the Sunnah than he.",'siyar',5,326,160,'أربع، أو ثلاث وعشرين ومائة',dnote="Siyar: 124 or 123 AH (Yaḥyā al-Qaṭṭān).")
s('ayyub',"Ayyūb al-Sakhtiyānī","أيوب بن أبي تميمة كيسان السختياني","Abū Bakr",131,
 ['basrah:lived'],"Imam, ḥāfiẓ, 'master of the scholars', of the younger Tābiʿūn. He was born in 68, the year Ibn ʿAbbās died.",'siyar',6,15,7,'إحدى وثلاثين ومائة')
s('abu-hanifah',"Abū Ḥanīfah","النعمان بن ثابت بن زوطى التيمي الكوفي","Abū Ḥanīfah",150,
 ['kufah:lived','baghdad:died'],"Faqīh of the ummah and ʿālim of Iraq. Born in 80 while some of the younger Companions were still alive, he saw Anas ibn Mālik when Anas came to Kufah. One report in Siyar says he died in prison in Baghdad.",'siyar',6,390,163,'خمسين ومائة')
s('awzai',"al-Awzāʿī","عبد الرحمن بن عمرو بن يحمد الأوزاعي","Abū ʿAmr",157,
 ['balabakk:born','dimashq:lived','bayrut:lived','bayrut:died'],"Shaykh al-Islām and ʿālim of al-Shām. He lived in the Awzāʿ quarter outside Bāb al-Farādīs in Damascus, then moved to Beirut as a frontier guard (murābiṭ) until his death. Siyar says one report places his birth at Baʿlabakk.",'siyar',7,107,48,'سبع وخمسين ومائة')
s('shubah',"Shuʿbah ibn al-Ḥajjāj","شعبة بن الحجاج بن الورد الأزدي العتكي","Abū Bisṭām",160,
 ['wasit:born','basrah:lived','basrah:died'],"Imam, ḥāfiẓ, the 'Commander of the Believers in Ḥadīth'. A Wāsiṭī who settled in Basrah as a child and became its ʿālim and shaykh. He died in Rajab 160.",'siyar',7,202,80,'ستين ومائة')
s('thawri',"Sufyān al-Thawrī","سفيان بن سعيد بن مسروق الثوري","Abū ʿAbd Allāh",161,
 ['kufah:lived','basrah:died'],"Born in 97 (a date Siyar says is agreed). He spent his last period in hiding in Basrah, and al-Dhahabi confirms that he died there in Shaʿbān 161.",'siyar',7,229,82,'إحدى وستين ومائة')
s('hammad-zayd',"Ḥammād ibn Zayd","حماد بن زيد بن درهم الأزدي","Abū Ismāʿīl",179,
 ['basrah:lived'],"ʿAllāmah, ḥāfiẓ and the muḥaddith of his day in Basrah. He was blind, and his family came originally from Sijistān. Born 98.",'siyar',7,456,169,'تسع وسبعين ومائة')
s('malik',"Mālik ibn Anas","مالك بن أنس بن مالك الأصبحي المدني","Abū ʿAbd Allāh",179,
 ['madinah:born','madinah:lived','madinah:died'],"Shaykh al-Islām, the proof of the ummah and imam of the Abode of the Hijrah. Born, by the soundest report, in 93, he died on the morning of 14 Rabīʿ al-Awwal 179.",'siyar',8,48,10,'تسع وسبعين ومائة')
s('layth',"al-Layth ibn Saʿd","الليث بن سعد بن عبد الرحمن الفهمي","Abū al-Ḥārith",175,
 ['qarqashandah:born','misr:lived','misr:died'],"Imam, ḥāfiẓ, Shaykh al-Islām and the ʿālim of Egypt. Born in 94 at Qarqashandah in Lower Egypt, he died in mid-Shaʿbān 175.",'siyar',8,136,12,'خمس وسبعين ومائة')
s('ibn-mubarak',"ʿAbd Allāh ibn al-Mubārak","عبد الله بن المبارك بن واضح الحنظلي المروزي","Abū ʿAbd al-Raḥmān",181,
 ['marw:born','marw:lived','hit:died'],"Imam, Shaykh al-Islām, 'Commander of the God-fearing' of his time: ḥāfiẓ and frontier warrior (ghāzī), of Turkic origin, with a mother from Khwārazm. Born 118, he died at Hīt in Ramaḍān 181.",'siyar',8,378,112,'إحدى وثمانين ومائة')
s('ibn-uyaynah',"Sufyān ibn ʿUyaynah","سفيان بن عيينة بن أبي عمران ميمون الهلالي","Abū Muḥammad",198,
 ['kufah:born','makkah:lived','makkah:died'],"The great imam and ḥāfiẓ of the age. Born in Kufah in 107, he settled in Makkah. He sought ḥadīth as a boy and met the senior scholars.",'siyar',8,454,120,'ثمان وتسعين ومائة')
s('waki',"Wakīʿ ibn al-Jarrāḥ","وكيع بن الجراح بن مليح الرؤاسي الكوفي","Abū Sufyān",197,
 ['kufah:lived','fayd:died'],"Imam, ḥāfiẓ and the muḥaddith of Iraq. Born 129; his death came at Fayd, on the pilgrim road, in 197.",'siyar',9,140,48,'سبع وتسعين ومائة')
s('qattan',"Yaḥyā ibn Saʿīd al-Qaṭṭān","يحيى بن سعيد بن فروخ القطان البصري","Abū Saʿīd",198,
 ['basrah:lived'],"The great imam and 'Commander of the Believers in Ḥadīth', a Basran ḥāfiẓ. Born at the start of 120; died Ṣafar 198.",'siyar',9,175,53,'ثمان وتسعين ومائة')
s('ibn-mahdi',"ʿAbd al-Raḥmān ibn Mahdī","عبد الرحمن بن مهدي بن حسان العنبري","Abū Saʿīd",198,
 ['basrah:lived','basrah:died'],"Imam, critic (nāqid) and master of the ḥuffāẓ. Born 135, he began seeking ḥadīth in his early teens and died in Basrah in Jumādā al-Ākhirah 198.",'siyar',9,192,56,'ثمان وتسعين ومائة')
s('shafii',"al-Shāfiʿī","محمد بن إدريس بن العباس بن عثمان بن شافع المطلبي","Abū ʿAbd Allāh",204,
 ['ghazzah:born','makkah:lived','baghdad:taught','misr:lived','misr:died'],"Imam, ʿālim of the age, helper of the ḥadīth (nāṣir al-ḥadīth) and faqīh of the ummah, of the Muṭṭalibī line of Quraysh. Born at Ghazzah in 150, he later settled in Egypt, and died at the end of Rajab 204.",'siyar',10,5,1,'أربع ومائتين')
s('abu-ubayd',"Abū ʿUbayd al-Qāsim ibn Sallām","القاسم بن سلام بن عبد الله","Abū ʿUbayd",224,
 ['harat:born','baghdad:taught','tarsus:lived','makkah:died'],"Imam, ḥāfiẓ, mujtahid and master of many sciences. His father was a Byzantine slave of a man from Harāt. He served as judge of Ṭarsūs, taught Gharīb al-Ḥadīth in Baghdad, and died in Makkah in 224.",'siyar',10,490,164,'أربع وعشرين')
s('yahya-laythi',"Yaḥyā ibn Yaḥyā al-Laythī","يحيى بن يحيى بن كثير الليثي المصمودي القرطبي","Abū Muḥammad",234,
 ['qurtubah:lived','madinah:travelled','qurtubah:died'],"The great imam and faqīh of al-Andalus, a Maṣmūdī Berber of Qurṭubah. Born 152, he studied first in al-Andalus and then travelled east. He died in Rajab 234.",'siyar',10,519,168,'أربع وثلاثين ومائتين')
s('ibn-madini',"ʿAlī ibn al-Madīnī","علي بن عبد الله بن جعفر السعدي (ابن المديني)","Abū al-Ḥasan",234,
 ['basrah:lived','samarra:died'],"Shaykh, imam, proof and 'Commander of the Believers in Ḥadīth', a Basran. Born 161. Al-Dhahabi corrects a report that he died in Basrah: he died in Sāmarrāʾ in Dhū al-Qaʿdah 234.",'siyar',11,41,22,'أربع وثلاثين ومائتين')
s('ibn-main',"Yaḥyā ibn Maʿīn","يحيى بن معين بن عون المري البغدادي","Abū Zakariyyā",233,
 ['baghdad:lived','madinah:died'],"Imam, ḥāfiẓ, the shaykh of the muḥaddithūn, of Baghdad. Born 158, he fell ill and died at Madinah in Dhū al-Qaʿdah 233.",'siyar',11,71,28,'ثلاث وثلاثين')
s('ibn-abi-shaybah',"Abū Bakr ibn Abī Shaybah","عبد الله بن محمد بن أبي شيبة العبسي الكوفي","Abū Bakr",235,
 ['kufah:lived'],"Imam and master of the ḥuffāẓ, author of the great works al-Musnad, al-Muṣannaf and al-Tafsīr; a Kufan, brother of the ḥāfiẓ ʿUthmān ibn Abī Shaybah. He died in Muḥarram 235.",'siyar',11,122,44,'خمسين وثلاثين ومائتين',dnote="The digitised Siyar text reads 'khamsīn wa-thalāthīn' for 235, an evident slip; 235 is retained.")
s('ahmad',"Aḥmad ibn Ḥanbal","أحمد بن محمد بن حنبل بن هلال الشيباني","Abū ʿAbd Allāh",241,
 ['baghdad:born','baghdad:lived','kufah:travelled','makkah:travelled','basrah:travelled','baghdad:died'],"'The imam in truth and Shaykh al-Islām in sincerity', in al-Dhahabi's words. Born in Rabīʿ al-Awwal 164, he travelled for ḥadīth to Kufah, Basrah and Makkah. His final illness began in early Rabīʿ al-Awwal 241.",'siyar',11,177,78,'إحدى وأربعين ومائتين')
s('ishaq',"Isḥāq ibn Rāhawayh","إسحاق بن إبراهيم بن مخلد الحنظلي المروزي (ابن راهويه)","Abū Yaʿqūb",238,
 ['marw:born','naysabur:lived','naysabur:died'],"The great imam, shaykh of the East and master of the ḥuffāẓ. Siyar gives several birth dates (161, 163, 166). He died on the night of mid-Shaʿbān 238.",'siyar',11,358,79,'ثمان وثلاثين ومائتين')
s('sahnun',"Saḥnūn","عبد السلام بن حبيب التنوخي (سحنون)","Abū Saʿīd",240,
 ['qayrawan:lived','qayrawan:died'],"Imam, ʿallāmah and faqīh of the Maghrib, of Ḥimṣī origin, settled at al-Qayrawān. He died in Rajab 240, aged eighty.",'siyar',12,63,15,'أربعين ومائتين')
s('darimi',"ʿAbd Allāh al-Dārimī","عبد الله بن عبد الرحمن بن الفضل الدارمي السمرقندي","Abū Muḥammad",255,
 ['samarqand:lived'],"Ḥāfiẓ, imam and one of the eminent scholars, of Tamīm, from Samarqand. A contemporary named him one of the four ḥuffāẓ of the world, with Abū Zurʿah in al-Rayy and Muslim in Naysābūr.",'siyar',12,224,78,'خمس وخمسين ومائتين')
s('bukhari',"al-Bukhārī","محمد بن إسماعيل بن إبراهيم بن المغيرة البخاري","Abū ʿAbd Allāh",256,
 ['bukhara:born','bukhara:lived','naysabur:taught','baghdad:travelled','khartank:died'],"Born in Shawwāl 194 into a family of Bukhārā. He died at Khartank, the village of his relatives near Samarqand, and was buried on the day of ʿĪd al-Fiṭr 256, aged sixty-two.",'siyar',12,391,171,'ست وخمسين ومائتين')
s('muslim',"Muslim ibn al-Ḥajjāj","مسلم بن الحجاج بن مسلم القشيري النيسابوري","Abū al-Ḥusayn",261,
 ['naysabur:born','naysabur:lived','naysabur:died'],"The great imam and ḥāfiẓ, the meticulous and truthful proof, author of al-Ṣaḥīḥ, of Naysābūr. Born 204; died Rajab 261.",'siyar',12,557,217,'إحدى وستين ومائتين')
s('abu-zurah',"Abū Zurʿah al-Rāzī","عبيد الله بن عبد الكريم بن يزيد بن فروخ الرازي","Abū Zurʿah",264,
 ['rayy:lived','rayy:died'],"Imam, master of the ḥuffāẓ and the muḥaddith of al-Rayy. Born a little after 200, he died on the last day of 264.",'siyar',13,65,48,'أربع وستين ومائتين')
s('abu-dawud',"Abū Dāwūd al-Sijistānī","سليمان بن الأشعث بن شداد السجستاني","Abū Dāwūd",275,
 ['sijistan:born','basrah:lived','kufah:travelled','basrah:died'],"Imam of ḥadīth and author of al-Sunan. Born 202, he heard from the leading scholars of Basrah and then of Kufah. He died on 16 Shawwāl 275; the digitised entry does not state the place.",'siyar',13,203,117,'خمس وسبعين ومائتين',notes="Siyar names Basrah among the places he studied. The digitised entry does not state where he died, so no death place is marked.")
s('abu-hatim',"Abū Ḥātim al-Rāzī","محمد بن إدريس بن المنذر الحنظلي الرازي","Abū Ḥātim",277,
 ['rayy:lived','rayy:died'],"Imam, ḥāfiẓ, critic and shaykh of the muḥaddithūn. Born 195, he died in Shaʿbān 277.",'siyar',13,247,129,'سبع وسبعين ومائتين')
s('ibn-abi-hatim',"Ibn Abī Ḥātim al-Rāzī","عبد الرحمن بن محمد بن إدريس الرازي","Abū Muḥammad",327,
 ['rayy:born','rayy:lived','rayy:died'],"ʿAllāmah and ḥāfiẓ, son of Abū Ḥātim. Born 240 or 241, he died at al-Rayy in Muḥarram 327.",'siyar',13,263,129,'سبع وعشرين وثلاث مائة')
s('tirmidhi',"al-Tirmidhī","محمد بن عيسى بن سورة السلمي الترمذي","Abū ʿĪsā",279,
 ['tirmidh:lived','tirmidh:died'],"Ḥāfiẓ, imam and author of al-Jāmiʿ and al-ʿIlal; blind in later life. Born around 210, he died at Tirmidh on 13 Rajab 279.",'siyar',13,270,132,'تسع وسبعين ومائتين')
s('ibn-majah',"Ibn Mājah","محمد بن يزيد القزويني (ابن ماجه)","Abū ʿAbd Allāh",273,
 ['qazwin:lived'],"The great ḥāfiẓ and exegete, author of al-Sunan, al-Tārīkh and al-Tafsīr, and the ḥāfiẓ of Qazwīn in his time. Born 209; died Ramaḍān 273.",'siyar',13,277,133,'ثلاث وسبعين ومائتين')
s('baqi',"Baqī ibn Makhlad","بقي بن مخلد بن يزيد الأندلسي القرطبي","Abū ʿAbd al-Raḥmān",276,
 ['qurtubah:lived','baghdad:travelled','qurtubah:died'],"Imam, exemplar and Shaykh al-Islām of al-Andalus, author of the Tafsīr and the Musnad, 'which have no equal'. Born about 200–201, he died in Jumādā al-Ākhirah 276.",'siyar',13,285,137,'ست وسبعين ومائتين')
s('uthman-darimi',"ʿUthmān ibn Saʿīd al-Dārimī","عثمان بن سعيد بن خالد الدارمي السجستاني","Abū Saʿīd",280,
 ['sijistan:born','harat:lived','harat:died'],"Imam, ḥāfiẓ, critic and 'shaykh of those lands', author of the great Musnad and other works. Born shortly before 200, he travelled widely; many of the people of Harāt and Naysābūr narrated from him. He died in Dhū al-Ḥijjah 280.",'siyar',13,319,148,'ثمانين ومائتين')
s('ibn-abi-asim',"Ibn Abī ʿĀṣim","أحمد بن عمرو بن أبي عاصم الشيباني","Abū Bakr",287,
 ['isbahan:lived','isbahan:died'],"A great ḥāfiẓ and imam, a follower of the āthār and a prolific author. He came to Iṣbahān as its judge and spread his learning there. He died in 287.",'siyar',13,430,215,'سبع وثمانين')
s('marwazi',"Muḥammad ibn Naṣr al-Marwazī","محمد بن نصر بن الحجاج المروزي","Abū ʿAbd Allāh",294,
 ['baghdad:born','naysabur:lived','samarqand:lived','samarqand:died'],"Imam, Shaykh al-Islām and ḥāfiẓ. Born in Baghdad in 202, raised in Naysābūr, he made his home in Samarqand. He died in Muḥarram 294.",'siyar',14,33,13,'أربع وتسعين ومائتين')
s('nasai',"al-Nasāʾī","أحمد بن شعيب بن علي النسائي","Abū ʿAbd al-Raḥmān",303,
 ['nasa:born','misr:lived','ramlah:died'],"Imam, ḥāfiẓ, Shaykh al-Islām, critic of ḥadīth and author of al-Sunan. Born at Nasā in 215, he lived in Egypt. He died in 303 at al-Ramlah in Palestine, which al-Dhahabi gives as the correct place against a report that he was carried to Makkah.",'siyar',14,125,67,'ثلاث وثلاث مائة',dnote="Siyar cites two reports for the month (Ṣafar, Shaʿbān).")
s('tabari',"Ibn Jarīr al-Ṭabarī","محمد بن جرير بن يزيد بن كثير الطبري","Abū Jaʿfar",310,
 ['amul:born','baghdad:lived','baghdad:died'],"Imam, mujtahid and the ʿālim of the age, author of remarkable works, from Āmul in Ṭabaristān. Born 224, he died on the evening of 26 Shawwāl 310.",'siyar',14,267,175,'عشر وثلاث مائة')
s('khallal',"Abū Bakr al-Khallāl","أحمد بن محمد بن هارون بن يزيد البغدادي الخلال","Abū Bakr",311,
 ['baghdad:lived','baghdad:died'],"Imam, ʿallāmah, ḥāfiẓ and faqīh; shaykh and ʿālim of the Ḥanbalīs. Born 234 or 235, he died in Rabīʿ al-Awwal 311.",'siyar',14,297,193,'إحدى عشرة وثلاث مائة')
s('ibn-khuzaymah',"Ibn Khuzaymah","محمد بن إسحاق بن خزيمة السلمي النيسابوري","Abū Bakr",311,
 ['naysabur:lived','naysabur:died'],"Ḥāfiẓ, proof, faqīh, Shaykh al-Islām and 'Imam of the Imams', a Shāfiʿī of Naysābūr. Born 223, he died on 2 Dhū al-Qaʿdah 311.",'siyar',14,365,214,'إحدى عشرة وثلاث مائة')
s('ibn-al-mundhir',"Ibn al-Mundhir","محمد بن إبراهيم بن المنذر النيسابوري","Abū Bakr",318,
 ['naysabur:born','makkah:lived','makkah:died'],"Imam, ḥāfiẓ and Shaykh al-Islām, author of al-Ishrāf fī Ikhtilāf al-ʿUlamāʾ; a Naysābūrī who settled in Makkah. Al-Dhahabi rejects the date 309/310 and places his death in 318.",'siyar',14,490,275,'ثماني عشرة',dnote="Siyar quotes 309 or 310 and rejects it, since Ibn ʿAmmār heard from him in 316.")
s('tahawi',"Abū Jaʿfar al-Ṭaḥāwī","أحمد بن محمد بن سلامة الأزدي الحجري المصري الطحاوي","Abū Jaʿfar",321,
 ['misr:lived','misr:died'],"Imam, ʿallāmah, great ḥāfiẓ, and the muḥaddith and faqīh of Egypt. Born 239 (238 is also reported), he died in 321.",'siyar',15,27,15,'إحدى وعشرين وثلاث مائة')
s('barbahari',"al-Barbahārī","الحسن بن علي بن خلف البربهاري","Abū Muḥammad",328,
 ['baghdad:lived','baghdad:died'],"Shaykh of the Ḥanbalīs and their exemplar: 'a speaker of the truth and a caller to the athar, who did not fear the blame of any blamer for Allah's sake'. He died in hiding in Rajab 328.",'siyar',15,90,52,'ثمان وعشرين وثلاث مائة',dnote="Siyar's date is 328; 329 is sometimes cited elsewhere but is not what this entry gives.")
s('ibn-hibban',"Ibn Ḥibbān","محمد بن حبان بن أحمد التميمي البستي","Abū Ḥātim",354,
 ['bust:born','naysabur:travelled','samarqand:taught','bust:died'],"Imam, ʿallāmah and ḥāfiẓ, shaykh of Khurāsān. He studied under Ibn Khuzaymah in Naysābūr and served for a time as judge of Samarqand. He died at Bust in Sijistān in Shawwāl 354.",'siyar',16,92,70,'أربع وخمسين وثلاث مائة')
s('tabarani',"al-Ṭabarānī","سليمان بن أحمد بن أيوب اللخمي الطبراني","Abū al-Qāsim",360,
 ['akka:born','tabariyyah:lived','isbahan:lived','isbahan:died'],"Imam, ḥāfiẓ, great traveller and 'muḥaddith of Islam'. Born at ʿAkkā in Ṣafar 260 (his nisbah is to Ṭabariyyah), he died at Iṣbahān in Dhū al-Qaʿdah 360.",'siyar',16,119,86,'ستين وثلاث مائة')
s('ajurri',"Abū Bakr al-Ājurrī","محمد بن الحسين بن عبد الله البغدادي الآجري","Abū Bakr",360,
 ['baghdad:lived','makkah:lived','makkah:died'],"Imam, muḥaddith, exemplar and shaykh of the Noble Ḥaram, author of Kitāb al-Sharīʿah fī al-Sunnah. He died in Makkah in Muḥarram 360, aged in his eighties.",'siyar',16,133,92,'ستين وثلاث مائة')
s('ismaili',"Abū Bakr al-Ismāʿīlī","أحمد بن إبراهيم بن إسماعيل الجرجاني الإسماعيلي","Abū Bakr",371,
 ['jurjan:lived','jurjan:died'],"Imam, ḥāfiẓ, proof, faqīh and Shaykh al-Islām, author of al-Ṣaḥīḥ and shaykh of the Shāfiʿīs. Born 277, he died at the beginning of Rajab 371.",'siyar',16,292,208,'إحدى وسبعين وثلاث مائة')
s('daraqutni',"al-Dāraquṭnī","علي بن عمر بن أحمد بن مهدي البغدادي الدارقطني","Abū al-Ḥasan",385,
 ['baghdad:born','baghdad:lived','baghdad:died'],"Imam, ḥāfiẓ, Shaykh al-Islām. He was from the Dār al-Quṭn quarter of Baghdad. Al-Dhahabi notes that he never entered into kalām or disputation: 'rather, he was Salafī'. Born 306; died 8 Dhū al-Qaʿdah 385.",'siyar',16,449,332,'خمس وثمانين وثلاث مائة')
s('ibn-battah',"Ibn Baṭṭah al-ʿUkbarī","عبيد الله بن محمد بن محمد بن حمدان العكبري","Abū ʿAbd Allāh",387,
 ['ukbara:lived','ukbara:died'],"Imam, exemplar, worshipper, faqīh and muḥaddith, shaykh of Iraq, a Ḥanbalī, author of al-Ibānah. He died in Muḥarram 387, and was known as one whose supplication was answered.",'siyar',16,529,389,'سبع وثمانين وثلاث مائة')
s('qayrawani',"Ibn Abī Zayd al-Qayrawānī","عبد الله بن أبي زيد القيرواني المالكي","Abū Muḥammad",386,
 ['qayrawan:lived','qayrawan:died'],"Imam, ʿallāmah, faqīh and ʿālim of the Maghrib, nicknamed 'the little Mālik'.",'siyar',17,10,4,'ست وثمانين',dnote="Siyar gives both 389 (mid-Shaʿbān) and 386 (Qāḍī ʿIyāḍ and others).")
s('ibn-mandah',"Ibn Mandah","محمد بن إسحاق بن محمد بن يحيى بن منده العبدي الأصبهاني","Abū ʿAbd Allāh",395,
 ['isbahan:born','isbahan:lived','isbahan:died'],"Imam, ḥāfiẓ, great traveller and 'muḥaddith of Islam', of an Iṣbahānī family of ḥadīth scholars. Born 310, he died at the end of Dhū al-Qaʿdah 395.",'siyar',17,28,13,'خمس وتسعين وثلاث مائة')

# ---------------- MIDDLE ----------------
s('abu-nasr-sijzi',"Abū Naṣr al-Sijzī","عبيد الله بن سعيد بن حاتم الوائلي البكري السجستاني","Abū Naṣr",444,
 ['sijistan:born','makkah:lived','makkah:died'],"Imam, ḥāfiẓ, 'shaykh of the Sunnah' and shaykh of the Ḥaram, author of al-Ibānah al-Kubrā. He died in Makkah in Muḥarram 444.",'siyar',17,654,445,'أربع وأربعين وأربع مائة')
s('lalakai',"al-Lālakāʾī","هبة الله بن الحسن بن منصور الطبري الرازي اللالكائي","Abū al-Qāsim",418,
 ['rayy:born','baghdad:lived','dinawar:died'],"Imam, ḥāfiẓ and muftī, a Shāfiʿī and the leading teacher of ḥadīth in Baghdad in his time. He wrote a book on the Sunnah, then set out for al-Dīnawar and died there in Ramaḍān 418.",'siyar',17,419,274,'ثمان عشرة وأربع مائة')
s('sabuni',"Abū ʿUthmān al-Ṣābūnī","إسماعيل بن عبد الرحمن بن أحمد النيسابوري الصابوني","Abū ʿUthmān",449,
 ['naysabur:lived','harat:travelled','makkah:travelled','naysabur:died'],"Imam, exegete, preacher, muḥaddith and Shaykh al-Islām of Naysābūr. Born 373, he heard ḥadīth in Naysābūr, Harāt, Sarakhs, the Ḥijāz and al-Shām. He died in 449.",'siyar',18,40,17,'تسع وأربعين وأربع مائة')
s('abu-yala',"al-Qāḍī Abū Yaʿlā","محمد بن الحسين بن محمد بن خلف البغدادي (ابن الفراء)","Abū Yaʿlā",458,
 ['baghdad:born','baghdad:lived','baghdad:died'],"Imam, ʿallāmah and shaykh of the Ḥanbalīs, the judge, author of al-Taʿlīqah al-Kubrā and many other works. Born at the start of 380; died 458.",'siyar',18,89,40,'ثمان وخمسين وأربع مائة')
s('ibn-abd-al-barr',"Ibn ʿAbd al-Barr","يوسف بن عبد الله بن محمد بن عبد البر النمري القرطبي","Abū ʿUmar",463,
 ['qurtubah:born','qurtubah:lived','shatibah:died'],"Imam, ʿallāmah, 'the ḥāfiẓ of the Maghrib' and Shaykh al-Islām, a Mālikī of Qurṭubah. Born Rabīʿ al-Ākhir 368. He later moved to eastern al-Andalus, living in Dāniyah, Balansiyah and Shāṭibah, where he died at the end of Rabīʿ al-Ākhir 463.",'siyar',18,153,85,'ثلاث وستين وأربع مائة')
s('khatib',"al-Khaṭīb al-Baghdādī","أحمد بن علي بن ثابت بن أحمد بن مهدي البغدادي","Abū Bakr",463,
 ['baghdad:lived','rayy:travelled','dimashq:travelled','makkah:travelled','baghdad:died'],"The unique imam, ʿallāmah, muftī, critic and ḥāfiẓ, 'muḥaddith of the age' and 'seal of the ḥuffāẓ'. Born 392, he heard in al-Rayy, Kufah, Ṣūr, Damascus and Makkah. He died on 7 Dhū al-Ḥijjah 463.",'siyar',18,270,137,'ثلاث وستين')
s('abd-al-rahman-ibn-mandah',"ʿAbd al-Raḥmān ibn Mandah","عبد الرحمن بن محمد بن إسحاق بن منده العبدي الأصبهاني","Abū al-Qāsim",470,
 ['isbahan:born','isbahan:lived','isbahan:died'],"Shaykh, imam and prolific author, son of the great ḥāfiẓ Abū ʿAbd Allāh ibn Mandah. Born 381, he died on 16 Shawwāl 470.",'siyar',18,349,168,'سبعين وأربع مائة')
s('harawi',"Shaykh al-Islām al-Harawī","عبد الله بن محمد بن علي الأنصاري الهروي","Abū Ismāʿīl",481,
 ['harat:born','harat:lived','harat:died'],"Imam, exemplar and great ḥāfiẓ, author of Dhamm al-Kalām. Born 396, he died in Dhū al-Ḥijjah 481.",'siyar',18,503,260,'إحدى وثمانين وأربع مائة')
s('baghawi',"al-Baghawī","الحسين بن مسعود بن محمد الفراء البغوي","Abū Muḥammad",516,
 ['marwrudh:lived','marwrudh:died'],"Imam, ʿallāmah, ḥāfiẓ, Shaykh al-Islām and 'reviver of the Sunnah' (muḥyī al-sunnah), a Shāfiʿī exegete and prolific author. He died at Marw al-Rūdh in Khurāsān in Shawwāl 516.",'siyar',19,439,258,'ست عشرة وخمس مائة')
s('qiwam-al-sunnah',"Qiwām al-Sunnah al-Taymī","إسماعيل بن محمد بن الفضل القرشي التيمي الأصبهاني","Abū al-Qāsim",535,
 ['isbahan:born','isbahan:lived','isbahan:died'],"Imam, ʿallāmah, ḥāfiẓ and Shaykh al-Islām of Iṣbahān. Born 457, he became paralysed late in life and died on the Day of Sacrifice, 535.",'siyar',20,80,49,'خمس وثلاثين')
s('abd-al-qadir',"ʿAbd al-Qādir al-Jīlī","عبد القادر بن أبي صالح عبد الله بن جنكي دوست الجيلي","Abū Muḥammad",561,
 ['jilan:born','baghdad:lived','baghdad:died'],"Shaykh, imam, ʿālim, ascetic and Shaykh al-Islām. Born in Jīlān in 471, he taught and preached in Baghdad until his death on 10 Rabīʿ al-Ākhir 561.",'siyar',20,439,286,'إحدى وستين وخمس مائة')
s('silafi',"Abū Ṭāhir al-Silafī","أحمد بن محمد بن أحمد بن محمد بن إبراهيم الأصبهاني السلفي","Abū Ṭāhir",576,
 ['isbahan:born','iskandariyyah:lived','iskandariyyah:died'],"Imam, ʿallāmah, muḥaddith, ḥāfiẓ and Shaykh al-Islām, 'the pride of the long-lived'. An Iṣbahānī who heard from many at Alexandria, where he died on 5 Rabīʿ al-Ākhir 576.",'siyar',21,5,1,'ست وسبعين وخمس مائة',dnote="Siyar reports his birth as c. 472–475 and his age at death as over 100, with doubt.")
s('abd-al-ghani',"al-Ḥāfiẓ ʿAbd al-Ghanī al-Maqdisī","عبد الغني بن عبد الواحد بن علي بن سرور المقدسي الجماعيلي","Abū Muḥammad",600,
 ['jammail:born','dimashq:lived','iskandariyyah:travelled','baghdad:travelled','isbahan:travelled','misr:died'],"Imam, great ḥāfiẓ, exemplar and 'Atharī', in al-Dhahabi's word. Born at Jammāʿīl in 541, he travelled to Alexandria, Jerusalem, Egypt, Baghdad, Ḥarrān, Mosul, Iṣbahān and Hamadhān. He died in Egypt on 23 Rabīʿ al-Awwal 600.",'siyar',21,443,235,'سنة ست مائة',laqab="Taqī al-Dīn")
s('ibn-qudamah',"Muwaffaq al-Dīn ibn Qudāmah","عبد الله بن أحمد بن محمد بن قدامة المقدسي الجماعيلي","Abū Muḥammad",620,
 ['jammail:born','dimashq:lived','dimashq:died'],"Shaykh, imam, exemplar, ʿallāmah, mujtahid and Shaykh al-Islām. Born at Jammāʿīl near Nābulus in 541, he died at his home in Damascus on ʿĪd al-Fiṭr 620.",'siyar',22,165,112,'عشرين وست مائة',laqab="Muwaffaq al-Dīn")
s('diya',"al-Ḍiyāʾ al-Maqdisī","محمد بن عبد الواحد بن أحمد السعدي المقدسي","Abū ʿAbd Allāh",None,
 ['dimashq:lived'],"Shaykh, imam, ḥāfiẓ, exemplar and 'the remnant of the Salaf'. Born 569, he devoted himself to knowledge, narration and writing until his death.",'siyar',23,126,97,None,laqab="Ḍiyāʾ al-Dīn",status='partial',notes="The Siyar entry gives his birth (569) but no death date. His death year is left blank rather than taken from another source.")
s('ibn-salah',"Ibn al-Ṣalāḥ","عثمان بن عبد الرحمن بن عثمان الكردي الشهرزوري الموصلي","Abū ʿAmr",643,
 ['shahrazur:born','mawsil:lived','dimashq:lived','dimashq:died'],"Imam, ḥāfiẓ, ʿallāmah and Shaykh al-Islām. Born 577, he studied in Mosul and Damascus and died there before dawn on 25 Rabīʿ al-Ākhir 643.",'siyar',23,140,100,'ثلاث وأربعين وست مائة',laqab="Taqī al-Dīn")
s('majd-ibn-taymiyyah',"Majd al-Dīn ibn Taymiyyah","عبد السلام بن عبد الله بن الخضر بن محمد الحراني","Abū al-Barakāt",652,
 ['harran:lived','harran:died'],"Shaykh, imam, ʿallāmah, faqīh of the age and shaykh of the Ḥanbalīs. Born c. 590, he died at Ḥarrān on ʿĪd al-Fiṭr 652.",'siyar',23,291,198,'اثنتين وخمسين وست مائة',laqab="Majd al-Dīn")
s('mundhiri',"Zakī al-Dīn al-Mundhirī","عبد العظيم بن عبد القوي بن عبد الله المنذري","Abū Muḥammad",656,
 ['misr:lived','makkah:travelled','dimashq:travelled','misr:died'],"Imam, ʿallāmah, ḥāfiẓ and Shaykh al-Islām; of Syrian origin, Egyptian, Shāfiʿī. Born at the start of Shaʿbān 581, he studied in the Two Sanctuaries, Egypt, al-Shām and al-Jazīrah, and compiled a Muʿjam. He died on 4 Dhū al-Qaʿdah 656.",'siyar',23,319,222,'ست وخمسين وست مائة',laqab="Zakī al-Dīn")

# ---- 8th century: al-Durar al-Kaminah ----
s('ibn-taymiyyah',"Taqī al-Dīn ibn Taymiyyah","أحمد بن عبد الحليم بن عبد السلام بن تيمية الحراني الدمشقي","Abū al-ʿAbbās",728,
 ['harran:born','dimashq:lived','qahirah:lived','iskandariyyah:lived','dimashq:died'],"Born at Ḥarrān on 10 Rabīʿ al-Awwal 661, he was brought to Damascus by his father in 667 and studied there. He was summoned to Egypt in 705, moved to Alexandria in 709, later released and returned. Imprisoned in the citadel in 726 over the question of visiting graves, he remained there until he died on the night of 20 Dhū al-Qaʿdah 728.",'durar',1,168,409,'728',laqab="Taqī al-Dīn")
s('mizzi',"Jamāl al-Dīn al-Mizzī","يوسف بن الزكي عبد الرحمن بن يوسف المزي","Abū al-Ḥajjāj",742,
 ['halab:born','dimashq:lived','misr:travelled','iskandariyyah:travelled','makkah:travelled','dimashq:died'],"The ḥāfiẓ, of Aleppan origin. Born in Rabīʿ al-Ākhir 654 at al-Maʿqiliyyah outside Aleppo, he heard ḥadīth in al-Shām, the Two Sanctuaries, Egypt, Aleppo and Alexandria. He died on Saturday 12 Ṣafar 742 while reciting Āyat al-Kursī.",'durar',6,228,2608,'742',laqab="Jamāl al-Dīn")
s('ibn-abd-al-hadi',"Ibn ʿAbd al-Hādī","محمد بن أحمد بن عبد الهادي بن عبد الحميد بن قدامة المقدسي","",744,
 ['dimashq:lived','dimashq:died'],"Shams al-Dīn, a Ḥanbalī of the Maqdisī house of Ibn Qudāmah, 'one of the brilliant minds'. Born in Rajab 705 (other dates also given), he died on 10 Jumādā al-Ūlā 744 and a vast crowd attended his funeral.",'durar',5,61,888,'744',laqab="Shams al-Dīn",notes="Durar gives no kunyah in this entry.")
s('dhahabi',"Shams al-Dīn al-Dhahabī","محمد بن أحمد بن عثمان بن قايماز التركماني الفارقي الدمشقي","Abū ʿAbd Allāh",748,
 ['dimashq:born','dimashq:lived','qahirah:travelled','dimashq:died'],"The ḥāfiẓ and author of Siyar Aʿlām al-Nubalāʾ, of Turkmen origin. Born on 3 Rabīʿ al-Ākhir 673, he studied in Damascus and then travelled to Cairo. He died on the night of 3 Dhū al-Qaʿdah 748.",'durar',5,66,894,'748',laqab="Shams al-Dīn",notes="Siyar has no entry for its own author, who died in 748.")
s('ibn-qayyim',"Ibn Qayyim al-Jawziyyah","محمد بن أبي بكر بن أيوب بن سعد بن حريز الزرعي الدمشقي","",751,
 ['zur:lived','dimashq:lived','dimashq:died'],"Shams al-Dīn, a Ḥanbalī. Born 691, he studied in Damascus, edited and spread the works of his teacher, and was imprisoned with Ibn Taymiyyah. He died on 13 Rajab 751, and his funeral was very large.",'durar',5,137,1067,'751',laqab="Shams al-Dīn",notes="Kunyah (Abū ʿAbd Allāh) is not given in the Durar entry, so it is omitted. Zurʿ is his nisbah (al-Zurʿī).")
s('ibn-muflih',"Shams al-Dīn ibn Mufliḥ","محمد بن مفلح بن محمد بن مفرج القاقوني","",763,
 ['qaqun:born','dimashq:lived'],"A Ḥanbalī faqīh who 'excelled in fiqh to the utmost'. Born around 710 (al-Dhahabi said 'some years after 700'; 712 is also given), he heard from ʿĪsā al-Muṭʿim and others. He died in Rajab 763.",'durar',6,14,2069,'763',laqab="Shams al-Dīn",status='partial',notes="Durar does not name his city of residence; Damascus is inferred from his teachers and his marriage into the Mardāwī judge's family and is marked as inferred. Qāqūn is his nisbah only.")
s('ibn-kathir',"ʿImād al-Dīn ibn Kathīr","إسماعيل بن عمر بن كثير بن ضوء القيسي البصروي","",774,
 ['busra:born','dimashq:lived','dimashq:died'],"Born in or shortly after 700; his father died in 703 and he was raised in Damascus, where he heard from al-Mizzī and others. He lost his sight late in life and died in Shaʿbān 774.",'durar',1,445,944,'774',laqab="ʿImād al-Dīn",notes="Kunyah (Abū al-Fidāʾ) not in the Durar entry; omitted. Buṣrā is inferred from the nisbah al-Baṣrawī.")
s('ibn-rajab',"Zayn al-Dīn ibn Rajab","عبد الرحمن بن أحمد بن رجب البغدادي الدمشقي الحنبلي","",795,
 ['baghdad:born','dimashq:lived','misr:travelled','dimashq:died'],"Shaykh, muḥaddith and ḥāfiẓ, a Ḥanbalī. Born in Baghdad in Rabīʿ al-Awwal 706, he came to Damascus with his father and heard ḥadīth there and in Egypt. He died in Rajab 795.",'durar',3,108,2276,'795',laqab="Zayn al-Dīn",notes="Kunyah (Abū al-Faraj) not in this Durar entry; omitted.")

# ---------------- LATER ----------------
s('ibn-al-wazir',"Ibn al-Wazīr al-Yamānī","محمد بن إبراهيم بن علي بن المرتضى الحسني اليماني الصنعاني","Abū ʿAbd Allāh",840,
 ['sana:lived','sana:died'],"ʿIzz al-Dīn, a Ḥasanī Yemeni of Ṣanʿāʾ. Born around 765, he excelled in verse and composed al-ʿAwāṣim wa-al-Qawāṣim in defence of the Sunnah of Abū al-Qāsim ﷺ, a refutation of the Zaydiyyah. He died in Muḥarram 840 (some date it to the year before).",'daw',6,272,None,'سنة أربعين',laqab="ʿIzz al-Dīn",notes="Al-Sakhawi notes a variant date of 839.")
s('ibn-nasir-al-din',"Ibn Nāṣir al-Dīn al-Dimashqī","محمد بن أبي بكر بن عبد الله القيسي الدمشقي","Abū ʿAbd Allāh",842,
 ['dimashq:born','dimashq:lived','dimashq:died'],"Shams al-Dīn, the Damascene Shāfiʿī. Born in the first ten days of Muḥarram 777 in Damascus, he devoted himself to ḥadīth until, as the old scholars died out, he became the muḥaddith of those lands. He died in Rabīʿ al-Ākhir 842, reportedly from poison.",'daw',8,102,None,'اثنتين وأربعين',laqab="Shams al-Dīn")
s('mardawi',"ʿAlāʾ al-Dīn al-Mardāwī","علي بن سليمان بن أحمد بن محمد المرداوي الدمشقي الصالحي","",885,
 ['marda:born','dimashq:lived','makkah:travelled','qahirah:travelled','dimashq:died'],"'Shaykh of the madhhab' of the Ḥanbalīs. Born around 820 at Mardā near Nābulus and raised there, he settled in al-Ṣāliḥiyyah in Damascus. He studied at Makkah in 857 and came late in life to Cairo. He died in Jumādā al-Ūlā 885 in al-Ṣāliḥiyyah.",'daw',5,225,None,'خمس وثمانين',laqab="ʿAlāʾ al-Dīn")
s('ibn-al-mibrad',"Ibn al-Mibrad","يوسف بن حسن بن أحمد بن عبد الهادي الصالحي الحنبلي","",909,
 ['dimashq:lived','dimashq:died'],"Jamāl al-Dīn, imam, ʿallāmah, author and muḥaddith of al-Ṣāliḥiyyah. Born 840, he wrote many works, mostly short treatises; ḥadīth and fiqh dominated his learning. He died on 16 Muḥarram 909 and was buried on the slope of Qāsiyūn.",'kawakib',1,317,639,'تسع وتسعمائة',laqab="Jamāl al-Dīn",notes="Died after al-Sakhawi, so the 10th-century al-Kawākib al-Sāʾirah is used instead of al-Ḍawʾ al-Lāmiʿ.")
s('hajjawi',"Sharaf al-Dīn al-Ḥajjāwī","موسى بن أحمد الحجاوي الصالحي الحنبلي","",968,
 ['dimashq:lived','dimashq:died'],"Muftī of the Ḥanbalīs in Damascus, 'a learned man who acted on his knowledge, austere'. Leadership of the Ḥanbalī school passed to him. He died on the night of Friday 17 Rabīʿ al-Awwal 968.",'kawakib',3,192,1534,'ثمان وستين وتسعمائة',laqab="Sharaf al-Dīn")
s('mari-karmi',"Marʿī al-Karmī","مرعي بن يوسف بن أبي بكر بن أحمد الكرمي المقدسي","",1033,
 ['tulkarm:born','quds:lived','misr:lived','misr:died'],"One of the great Ḥanbalī scholars of Egypt: from Ṭūr Karm near Nābulus, then of Jerusalem. 'An imam, muḥaddith and faqīh with wide knowledge'. He died in Egypt in Rabīʿ al-Awwal 1033.",'khulasa',4,358,None,'ثلاث وثلاثين وألف')
s('buhuti',"Manṣūr al-Buhūtī","منصور بن يونس بن صلاح الدين حسن البهوتي الحنبلي","",1051,
 ['misr:lived','misr:died'],"Shaykh of the Ḥanbalīs in Egypt and the last of their great scholars there: learned, devout, and widely versed in the religious sciences. He died in Egypt on 10 Rabīʿ al-Thānī 1051.",'khulasa',4,426,None,'احدى وخمسين وألف')
s('saffarini',"al-Saffārīnī","محمد بن أحمد بن سالم بن سليمان السفاريني النابلسي الحنبلي","Abū al-ʿAwn",1188,
 ['safarin:born','nablus:lived','nablus:died'],"Shams al-Dīn, Ḥanbalī imam and author of many works. He was born at Saffārīn, a village of Nābulus, in 1114 and raised there, and died at Nābulus in Shawwāl 1188.",'silk',4,31,None,'ثمان وثمانين ومائة وألف',laqab="Shams al-Dīn")
s('sanani',"Muḥammad ibn Ismāʿīl al-Amīr al-Ṣanʿānī","محمد بن إسماعيل بن صلاح الأمير الكحلاني الصنعاني","",1182,
 ['kahlan:born','sana:lived','makkah:travelled','sana:died'],"Born on the night of mid-Jumādā al-Ākhirah 1099 at Kaḥlān, he moved with his father to Ṣanʿāʾ in 1107 and studied with its scholars, then travelled to Makkah to read ḥadīth. He died in 1182.",'badr',2,133,None,'1182',notes="Kaḥlān's coordinates are approximate.")
s('miaw',"Muḥammad ibn ʿAbd al-Wahhāb","محمد بن عبد الوهاب بن سليمان التميمي النجدي","",1206,
 ['uyaynah:born','madinah:travelled','basrah:travelled','huraymila:lived','diriyyah:lived'],"Leader of the religious reform movement in Arabia. Born and raised in al-ʿUyaynah, he twice travelled to the Ḥijāz and studied in Madinah, and was persecuted in Basrah. Back in Najd he lived at Ḥuraymilāʾ, then at al-ʿUyaynah, 'following the way of the Salaf, calling to pure tawḥīd'. He went to al-Dirʿiyyah in 1157, and died there.",'aclam',6,257,None,'1206',notes="al-Badr al-Ṭāliʿ has no separate entry for him; al-Ziriklī's al-Aʿlām is used instead.")
s('shawkani',"al-Shawkānī","محمد بن علي بن محمد بن عبد الله الشوكاني","",1250,
 ['shawkan:born','sana:lived','sana:died'],"A mujtahid faqīh and one of the great scholars of Yemen. He was born at Hijrat Shawkān on 28 Dhū al-Qaʿdah 1173 and raised in Ṣanʿāʾ, according to his autobiographical entry in al-Badr al-Ṭāliʿ. He became judge of Ṣanʿāʾ in 1229 and died in that office in 1250 (al-Aʿlām). He held taqlīd to be forbidden.",'badr',2,214,None,None,status='verified',notes="Birth and early life from his own entry in al-Badr al-Ṭāliʿ 2/214. His death year (1250) and judgeship are from al-Aʿlām 6/298, since he could not record his own death. Hijrat Shawkān's coordinates are approximate.")
s('siddiq',"Ṣiddīq Ḥasan Khān al-Qannawjī","محمد صديق خان بن حسن بن علي الحسيني البخاري القنوجي","Abū al-Ṭayyib",1307,
 ['qannauj:born','dihli:travelled','bhopal:lived'],"Born and raised in Qannawj in India, he studied in Delhi and then went to Bhopal, where he settled, married the ruling Begum and became a minister. He wrote over sixty works in Arabic and Persian.",'aclam',6,167,None,'1307')
s('azimabadi',"Shams al-Ḥaqq al-ʿAẓīmābādī","محمد بن علي بن مقصود علي الصديقي العظيم آبادي","Abū al-Ṭayyib",1329,
 ['azimabad:born','dihli:travelled','azimabad:died'],"A scholar of ḥadīth from ʿAẓīmābād in India, where he was born and gathered a great library of manuscripts. He studied ḥadīth in Delhi, and died at Diyānwān near ʿAẓīmābād. Al-Ziriklī notes that he did not put his own name to ʿAwn al-Maʿbūd, his commentary on Sunan Abī Dāwūd, and attributed it to his brother.",'aclam',6,301,None,'1329')
s('sadi',"ʿAbd al-Raḥmān al-Saʿdī","عبد الرحمن بن ناصر بن عبد الله السعدي التميمي","",1376,
 ['unayzah:born','unayzah:lived','unayzah:died'],"Exegete and Ḥanbalī scholar of Najd, born and died in ʿUnayzah in al-Qaṣīm, where he founded the first library (1358). Author of about thirty works, including Taysīr al-Karīm al-Raḥmān.",'aclam',3,340,None,'1376')
s('shakir',"Aḥmad Muḥammad Shākir","أحمد بن محمد شاكر بن أحمد بن عبد القادر","Abū al-Ashbāl",1377,
 ['qahirah:born','sudan:travelled','iskandariyyah:lived','qahirah:lived','qahirah:died'],"An Egyptian scholar of ḥadīth and tafsīr, born and died in Cairo; his father named him 'Aḥmad Shams al-Aʾimmah Abū al-Ashbāl'. He was educated in Sudan, Alexandria and al-Azhar, and served as a judge until 1951.",'aclam',1,253,None,'1377')
s('ibn-ibrahim',"Muḥammad ibn Ibrāhīm Āl al-Shaykh","محمد بن إبراهيم بن عبد اللطيف آل الشيخ","",1389,
 ['riyadh:born','riyadh:lived','riyadh:died'],"Ḥanbalī faqīh and the first Muftī of Saudi Arabia. Born and died in al-Riyāḍ, he lost his sight at eleven, memorised the Qurʾān and many texts, and led the judiciary and the Islamic University of Madinah.",'aclam',5,306,None,'1389')
s('shinqiti',"Muḥammad al-Amīn al-Shinqīṭī","محمد الأمين بن محمد المختار بن عبد القادر الجكني الشنقيطي","",1393,
 ['shinqit:born','madinah:taught','riyadh:taught','makkah:died'],"Exegete and teacher from Shinqīṭ (Mauritania), where he was born and educated. After making Hajj in 1367 he settled as a teacher in Madinah, then al-Riyāḍ, and finally at the Islamic University of Madinah. He died in Makkah. Author of Aḍwāʾ al-Bayān.",'aclam',6,45,None,'1393')

# ---- 15th century AH: no checked source ----
s('ibn-baz',"ʿAbd al-ʿAzīz ibn Bāz","عبد العزيز بن عبد الله بن باز","",1420,
 ['riyadh:lived','kharj:taught','madinah:taught','taif:died'],"Grand Muftī of Saudi Arabia, a leading Ḥanbalī scholar of ḥadīth and fiqh.",'none',None,None,None,None,status='unverified',notes="Not covered by any classical dictionary. Source to consult: his autobiographical note (nubdhah) in Majmūʿ Fatāwā wa-Maqālāt Mutanawwiʿah, vol. 1. That text was not available to check, so every detail here is unverified.")
s('albani',"Muḥammad Nāṣir al-Dīn al-Albānī","محمد ناصر الدين الألباني","Abū ʿAbd al-Raḥmān",1420,
 ['ishqudrah:born','dimashq:lived','madinah:taught','amman:died'],"Muḥaddith of the age in ḥadīth grading (taṣḥīḥ and taḍʿīf).",'none',None,None,None,None,status='unverified',notes="Source to consult: Ḥayāt al-Albānī wa-Āthāruh by Muḥammad ibn Ibrāhīm al-Shaybānī (published 1407 AH, before his death). Not checked. Every detail here is unverified.")
s('ibn-uthaymin',"Muḥammad ibn Ṣāliḥ al-ʿUthaymīn","محمد بن صالح العثيمين","Abū ʿAbd Allāh",1421,
 ['unayzah:born','unayzah:taught','jiddah:died'],"Faqīh of ʿUnayzah and a student of al-Saʿdī.",'none',None,None,None,None,status='unverified',notes="No published biography was checked. Every detail here is unverified.")
s('muqbil',"Muqbil ibn Hādī al-Wādiʿī","مقبل بن هادي الوادعي","Abū ʿAbd al-Raḥmān",1422,
 ['dammaj:born','madinah:travelled','dammaj:taught','jiddah:died'],"Muḥaddith of Yemen and founder of the Dār al-Ḥadīth at Dammāj.",'none',None,None,None,None,status='unverified',notes="Source to consult: his autobiography, Tarjamat Abī ʿAbd al-Raḥmān Muqbil ibn Hādī al-Wādiʿī. Not checked. Every detail here is unverified.")

EDITS = {"ibn-musayyib":[["madinah:died",None]],"ibn-sirin":[["basrah:died",None]],"ibn-uyaynah":[["makkah:died",None]],"tabari":[["amul:born","amul:origin"],["baghdad:died",None]],"khallal":[["baghdad:died",None]],"abu-yala":[["baghdad:born",None],["baghdad:died",None]],"daraqutni":[["baghdad:born",None],["baghdad:died",None]],"abu-dawud":[["sijistan:born","sijistan:origin"],["basrah:died",None]],"tabarani":[["tabariyyah:lived","tabariyyah:origin"]],"uthman-darimi":[["sijistan:born","sijistan:origin"],["harat:died",None]],"ishaq":[["marw:born","marw:origin"],["naysabur:died",None]],"lalakai":[["rayy:born","rayy:origin"]],"ibn-al-mundhir":[["naysabur:born","naysabur:origin"]],"ibn-qayyim":[["zur:lived","zur:origin"],["dimashq:died",None]],"ibn-muflih":[["qaqun:born","qaqun:origin"]],"ibn-kathir":[["busra:born","busra:origin"],["dimashq:died",None]],"shubah":[["wasit:born","wasit:origin"],["basrah:died",None]],"ibn-salah":[["shahrazur:born","shahrazur:origin"],["dimashq:died",None]],"abu-nasr-sijzi":[["sijistan:born","sijistan:origin"]],"dhahabi":[["dimashq:born",None],["dimashq:died",None]],"muslim":[["naysabur:born",None]],"malik":[["madinah:born",None]],"ibn-abd-al-barr":[["qurtubah:born",None]],"harawi":[["harat:born",None],["harat:died",None]],"qiwam-al-sunnah":[["isbahan:born",None],["isbahan:died",None]],"abd-al-rahman-ibn-mandah":[["isbahan:born",None],["isbahan:died",None]],"ibn-mandah":[["isbahan:born",None],["isbahan:died",None]],"ibn-abi-hatim":[["rayy:born",None]],"bukhari":[["bukhara:born",None]],"ahmad":[["baghdad:born",None]],"ibn-mubarak":[["marw:born",None]],"ibn-hibban":[["bust:born",None],["samarqand:taught","samarqand:lived"]],"sahnun":[["qayrawan:died",None]],"qayrawani":[["qayrawan:died",None]],"ismaili":[["jurjan:died",None]],"ibn-battah":[["ukbara:died",None]],"sabuni":[["naysabur:died",None]],"abd-al-qadir":[["baghdad:died",None]],"mundhiri":[["misr:died",None]],"abu-zurah":[["rayy:died",None]],"abu-hatim":[["rayy:died",None]],"shafii":[["misr:died",None]],"layth":[["misr:died",None]],"malik2":[],"ata":[["makkah:died",None]],"hajjawi":[["dimashq:died",None]],"sanani":[["sana:died",None]],"ibn-al-wazir":[["sana:died",None]],"tahawi":[["misr:died",None]],"ibn-khuzaymah":[["naysabur:died",None]],"marwazi":[["samarqand:died",None]],"ibn-abi-asim":[["isbahan:died",None]],"baqi":[["qurtubah:died",None]],"yahya-laythi":[["qurtubah:died",None]],"barbahari":[["baghdad:died",None]],"mizzi":[["dimashq:died",None]],"ibn-rajab":[["dimashq:died",None]],"ibn-abd-al-hadi":[["dimashq:died",None]],"miaw":[["diriyyah:lived","diriyyah:died"]]}

for x in S:
    for a,b in EDITS.get(x['id'],[]):
        if a in x['places']:
            i=x['places'].index(a)
            if b: x['places'][i]=b
            else: x['places'].pop(i)
        else: print('EDIT MISS',x['id'],a)
