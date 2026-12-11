
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
old='return D.S.filter((s) => (period === "all" || s.p === period) && matches(s, qt))'
assert s.count(old)==1
s=s.replace(old,'return D.S.filter((s) => (qt.length > 0 || period === "all" || s.p === period) && matches(s, qt))')
a=s.index('const ALIAS')
b=s.index('};',a)
add='''  dhahabi: "Dhahabi Zahabi al-Dhahabi",
  qurtubi: "Qurtubi Qurtuby Kurtubi al-Qurtubi",
  aqil: "Ibn Aqeel Aqeel Aqil Ibn Aqil Aqeil",
  "abu-dawud": "Sijistani Sijistaani Abu Dawud Abu Dawood",
  suyuti: "Suyuti Soyuti",
  "ibn-hajar": "Ibn Hajar Asqalani",
  tabari: "Tabari",
  "ibn-qudamah": "Ibn Qudamah",
  "ibn-rajab": "Ibn Rajab",
  "ibn-salah": "Ibn Salah",
  shawkani: "Shawkani",
  baghawi: "Baghawi",
'''
s=s[:b]+add+s[b:]
open(p,'w').write(s)
print('ok')
