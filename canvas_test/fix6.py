
p='r5.mjs'
s=open(p).read()
s=s.replace('window.__f=[];var last','window.__f=[];document.documentElement.__f=window.__f;var last')
s=s.replace('const w = window; const arr = w.__f || [];','const arr = document.documentElement.__f || [];')
s=s.replace('w.__f = [];','arr.length = 0;')
# guard undefined
s=s.replace('+f[Math.floor(f.length/2)].toFixed(1)','+(f[Math.floor(f.length/2)]||0).toFixed(1)')
s=s.replace('+f[Math.floor(f.length*0.9)].toFixed(1)','+(f[Math.floor(f.length*0.9)]||0).toFixed(1)')
s=s.replace('+f[f.length-1].toFixed(1)','+(f[f.length-1]||0).toFixed(1)')
open(p,'w').write(s)
