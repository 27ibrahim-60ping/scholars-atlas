import re,sys
ROOT='/home/claude/scholars-atlas'
x=sys.argv[1]; pats=sys.argv[2:]
t=re.sub(r'\s+',' ',open(f'{ROOT}/sources/ent_{x}.txt',encoding='utf-8').read())
for p in pats:
    ms=list(re.finditer(p,t))
    print(f'== {x} / {p}: {len(ms)}')
    for m in ms[:4]: print('   …'+t[max(0,m.start()-140):m.end()+40]+'…')
