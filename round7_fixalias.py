
import re
old=open('/workspace/scholars-atlas/canvas_pre_r7.tsx').read()
a=old.index('const ALIAS: Record<string, string> = {'); b=old.index('};',a)+2
base=old[a:b]
extra='''
  "dhahabi": "Dhahabi Zahabi",
  "qurtubi": "Qurtubi Qurtuby Kurtubi",
  "aqil": "Ibn Aqeel Aqeel Aqil Ibn Aqil Aqeil",
  "abu-dawud": "Sijistani Sijistaani Abu Dawud Abu Dawood",
  "suyuti": "Suyuti Soyuti",
  "ibn-hajar": "Asqalani",
  "ibn-kathir": "Kathir Kaseer",
  "shabi": "Shaby",
  "awzai": "Awzayi",
  "shubah": "Shoba",
  "tirmidhi": "Tirmizi",
  "nasai": "Nasayi",
  "layth": "Laith",
  "urwah": "Urwa",
  "abu-zurah": "Zurah",
  "ibn-majah": "Ibn Maja",
  "ibn-qayyim": "Ibn Qayim",
};
'''
new=base[:-2].rstrip().rstrip(',')+',\n'+extra.lstrip('\n')
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
a2=s.index('const ALIAS: Record<string, string> = {'); b2=s.index('};',a2)+2
s=s[:a2]+new+s[b2:]
open(p,'w').write(s)
print(new)
