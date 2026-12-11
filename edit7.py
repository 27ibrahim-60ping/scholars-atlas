
p='canvas_round3.tsx'
s=open(p).read()
s=s.replace('  const [hover, setHover] = useState<string | null>(null);','''  const [hover, setHover] = useState<string | null>(null);
  const hoverT = useRef<number | null>(null);
  const hoverSoon = (k: string | null) => {
    if (hoverT.current) window.clearTimeout(hoverT.current);
    hoverT.current = window.setTimeout(() => { hoverT.current = null; if (!gest.current) setHover(k); }, k ? 70 : 30);
  };''',1)
n=s.count('onMouseEnter={() => setHover(s.i)}')
s=s.replace('onMouseEnter={() => setHover(s.i)}','onMouseEnter={() => hoverSoon(s.i)}').replace('onMouseLeave={() => setHover(null)}','onMouseLeave={() => hoverSoon(null)}')
print('hover',n)
# notes
a=s.index('["Gaps",')
b=s.index('"]',a)
old=s[a:b+2]
new='["How to read this atlas","The three periods follow the year of death: early (up to 400 AH), middle (401–800 AH) and later (801 AH onwards), each in its own colour on the map, the directory and the chronology. A circle marks a place named by the source; the number inside counts the scholars linked to it, and for a selected scholar the numbered markers show the order in which the entry names his places, not a journey. Source badges: “Verified in Siyar” means the entry was checked in Siyar Aʿlām al-Nubalāʾ; “Named source” cites another biographical work; ‡ marks an entry checked only in part. Dates are Hijri (AH) years of death, with the corresponding CE year beside them."],["Principal sources used","Siyar Aʿlām al-Nubalāʾ (Risālah ed., 3rd ed., 1405/1985) for the early and middle periods; al-Durar al-Kāminah, al-Ḍawʾ al-Lāmiʿ, al-Kawākib al-Sāʾirah, al-Badr al-Ṭāliʿ and al-Aʿlām for later scholars; vol. 16 of Ibn Qāsim’s al-Durar al-Saniyyah for Najd; al-Subayyil and al-Muʿallim’s Tarjamat al-Shaykh Muḥammad ibn ʿAbd Allāh al-Ṣūmālī and the obituary in Majallat al-Bayān (issue 99) for recent scholars. Period divisions and the later-period selection are editorial."]'
s=s[:a]+new+s[b+2:]
open(p,'w').write(s)
import re
print([m.start() for m in re.finditer(r'[Gg]aps?\b',s)][:20])
