
import re
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
a=s.index('const ALIAS: Record<string, string> = {'); b=s.index('};',a)+2
blk=s[a:b]
blk=re.sub(r'^  ([a-z0-9]+(?:-[a-z0-9]+)+):', r'  "\1":', blk, flags=re.M)
s=s[:a]+blk+s[b:]
open(p,'w').write(s)
