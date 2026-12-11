
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
old='tadhkira: "Tadhkirat al-Ḥuffāẓ",'
assert s.count(old)==1
s=s.replace(old,'dibaj: "al-Dībāj al-Mudhahhab", takillah: "Tarjamah by al-Takillah", '+old,1)
old='  return t.length > 3 && t.startsWith("al") ? t.slice(2) : t;'
assert s.count(old)==1
s=s.replace(old,'  const u = t.length > 3 && t.startsWith("al") ? t.slice(2) : t;\n  return u.length > 3 && u.endsWith("y") ? u.slice(0, -1) + "i" : u;')
open(p,'w').write(s)
print('ok')
