
import json
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
i=s.index('const D:'); j=s.index('\n',i); line=s[i:j]
E=json.loads(line[line.index('=')+1:].strip().rstrip(';'))
A={
"ibn-musayyib":"Ibn al-Musayyab Musayyib Said bin Musayyib",
"urwah":"Urwah Urwa bin Zubayr",
"shabi":"Shabi Shaby al-Shabi",
"mujahid":"Mujahid",
"nakhai":"Nakhai Nakhayi",
"hasan-basri":"Hasan Basri al-Hasan al-Basri",
"ibn-sirin":"Ibn Sirin",
"ata":"Ata bin Abi Rabah",
"zuhri":"Zuhri al-Zuhri",
"ayyub":"Ayub Sakhtiyani",
"abu-hanifah":"Abu Hanifa Hanifah",
"awzai":"Awzai Awzayi",
"shubah":"Shubah Shoba",
"thawri":"Thawri al-Thawri",
"malik":"Imam Malik Malik",
"layth":"Layth Laith",
"ibn-mubarak":"Ibn Mubarak",
"ibn-uyaynah":"Ibn Uyaynah",
"waki":"Waki",
"qattan":"Qattan al-Qattan",
"ibn-mahdi":"Ibn Mahdi",
"shafii":"Shafii Shafie Shafi",
"abu-ubayd":"Abu Ubayd",
"ibn-madini":"Ibn Madini",
"ibn-main":"Ibn Main",
"ahmad":"Imam Ahmad Ahmad bin Hanbal",
"ishaq":"Rahwayh",
"sahnun":"Sahnun",
"darimi":"Darimi",
"bukhari":"Bukhari al-Bukhari",
"muslim":"Imam Muslim Muslim",
"abu-zurah":"Abu Zurah Abu Zur'a",
"abu-hatim":"Abu Hatim",
"ibn-abi-hatim":"Ibn Abi Hatim",
"tirmidhi":"Tirmidhi Tirmizi",
"ibn-majah":"Ibn Majah Ibn Maja",
"nasai":"Nasai Nasayi",
"tabari":"Tabari",
"ibn-khuzaymah":"Ibn Khuzaymah",
"ibn-al-mundhir":"Ibn Mundhir",
"tahawi":"Tahawi",
"barbahari":"Barbahari",
"ibn-hibban":"Ibn Hibban",
"tabarani":"Tabarani",
"ajurri":"Ajurri",
"daraqutni":"Daraqutni",
"ibn-battah":"Ibn Battah",
"ibn-mandah":"Ibn Mandah",
"ibn-hazm":"Ibn Hazm",
"bayhaqi":"Bayhaqi",
"qadi-iyad":"Qadi Iyad Iyad",
"ibn-al-jawzi":"Ibn Jawzi Ibn al-Jawzi",
"nawawi":"Nawawi",
"ibn-hajar":"Ibn Hajar Asqalani",
"suyuti":"Suyuti",
"ibn-taymiyyah":"Ibn Taymiyah Taymiyyah",
"dhahabi":"Dhahabi al-Dhahabi Zahabi",
"ibn-kathir":"Ibn Kathir Kathir",
"ibn-qayyim":"Ibn Qayyim Ibn Qayim",
"ibn-rajab":"Ibn Rajab",
"ibn-qudamah":"Ibn Qudamah",
"mizzi":"Mizzi",
"ibn-salah":"Ibn Salah Ibn Saladin",
"baghawi":"Baghawi",
"shawkani":"Shawkani",
"sanani":"Sanani",
"ibn-baz":"Ibn Baz Bin Baz",
"ibn-uthaymin":"Ibn Uthaymin Uthaymin",
"albani":"Albani",
"fawzan":"Fawzan",
"muqbil":"Muqbil Wadii",
"abd-al-qadir":"Abdul Qadir Jilani",
"qurtubi":"Qurtubi Qurtuby Kurtubi",
"aqil":"Ibn Aqeel Aqeel Aqil Ibn Aqil",
}
a=s.index('const ALIAS: Record<string, string> = {')
b=s.index('};',a)+2
body=',\n'.join('  %s: %s'%(json.dumps(k),json.dumps(v,ensure_ascii=False)) for k,v in A.items())
# merge existing: parse existing roughly by eval? keep previous entries plus new
import re
old=s[a:b]
merged={}
for m in re.finditer(r'^\s*"?([a-z0-9-]+)"?:\s*"(.*)",?$',old,re.M):
    merged[m.group(1)]=m.group(2)
ids={x['i'] for x in E['S']}
for k,v in A.items():
    if k not in ids: print('missing id',k); continue
    merged[k]=(merged.get(k,'')+' '+v).strip()
    merged[k]=' '.join(dict.fromkeys(merged[k].split()))
body=',\n'.join('  %s: %s'%(json.dumps(k),json.dumps(v,ensure_ascii=False)) for k,v in merged.items())
s=s[:a]+'const ALIAS: Record<string, string> = {\n'+body+',\n};'+s[b:]
open(p,'w').write(s)
print(len(merged))
