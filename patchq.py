
p='copy_fix.py'
s=open(p).read()
a=s.index('        if t[max(0,k-8):k]')
b=s.index('\n',a)
s=s[:a]+'        if prev == "s" and not inq and t[max(0,k-7):k] == "editors":'+s[b:]
open(p,'w').write(s)
