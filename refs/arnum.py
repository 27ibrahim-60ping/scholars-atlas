import re
U={'واحد':1,'إحدى':1,'احدى':1,'أحد':1,'اثنتين':2,'اثنين':2,'اثنتي':2,'اثني':2,'ثلاث':3,'ثلاثة':3,'أربع':4,'اربع':4,'أربعة':4,'خمس':5,'خمسة':5,'ست':6,'ستة':6,'سبع':7,'سبعة':7,'ثمان':8,'ثماني':8,'ثمانية':8,'تسع':9,'تسعة':9}
T={'عشر':10,'عشرة':10,'عشرين':20,'ثلاثين':30,'أربعين':40,'اربعين':40,'خمسين':50,'ستين':60,'سبعين':70,'ثمانين':80,'تسعين':90}
H={'مائة':100,'مئة':100,'ومائة':100,'ومئة':100,'مائتين':200,'ومائتين':200,'مئتين':200,'ومئتين':200,'ثلاثمائة':300,'ثلاث مائة':300,'ثلاثمئة':300,'أربعمائة':400,'أربع مائة':400,'اربعمائة':400,'خمسمائة':500,'خمس مائة':500,'ستمائة':600,'ست مائة':600,'سبعمائة':700,'سبع مائة':700,'ثمانمائة':800,'ثمان مائة':800,'ثمانمئة':800,'تسعمائة':900,'تسع مائة':900,'ألف':1000,'وألف':1000}
def norm(s):
    s=re.sub(r'[ً-ْٰـ]','',s)
    return s
def parse_year(phrase):
    """parse 'ثمان وعشرين ومائتين' style -> int or None"""
    p=norm(phrase)
    raw=[w for w in re.split(r'\s+',p) if w]; words=[]
    for w in raw:
        stop=bool(re.search(r'[،؛.,:)(\]\[]$',w))
        w=re.sub(r'[،؛.,:)(\]\[]','',w)
        if w: words.append(w)
        if stop: break
    toks=[]  # (word, had_conjunction)
    for w in words:
        conj=False
        if w.startswith('و') and (w[1:] in U or w[1:] in T or w[1:] in H or w[1:] in ('مائة','مئة')):
            conj=True; w=w[1:]
        toks.append((w,conj))
    val=0; i=0; seen=False
    while i<len(toks):
        t,c=toks[i]; nt,nc=toks[i+1] if i+1<len(toks) else ('',True)
        if t in U and nt in ('مائة','مئة') and not nc: val+=U[t]*100; i+=2; seen=True; continue
        if t in U and nt in ('عشر','عشرة') and not nc: val+=U[t]+10; i+=2; seen=True; continue
        if t in U: val+=U[t]; seen=True
        elif t in T: val+=T[t]; seen=True
        elif t in H: val+=H[t]; seen=True
        elif t in ('سنة','عام'): pass
        else: break
        i+=1
    return val if seen else None
YR=re.compile(r'(?:سنة|عام)\s+((?:[؀-ۿ]+\s*){1,7})')
def years_in(text):
    out=set()
    for m in YR.finditer(norm(text)):
        y=parse_year(m.group(1))
        if y: out.add(y)
    for m in re.finditer(r'(?<!\d)(\d{2,4})\s*ه',text):
        out.add(int(m.group(1)))
    return out
if __name__=='__main__':
    for s in ['سنة ثمان وعشرين ومائتين','سنة أربع وتسعين','سنة ست ومائة','سنة إحدى وخمسين وألف','سنة سبع وخمسين ومائة','سنة ثلاث مائة','عام ستة ومائة','سنة اثنتي عشرة ومائة']:
        print(s,parse_year(s.split(' ',1)[1]))
