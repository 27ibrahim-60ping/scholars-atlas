
p='r5.mjs'
s=open(p).read()
a=s.index('window.__f = []; let last')
b=s.index('});',a)
s=s[:a]+'''const sc = document.createElement("script");
    sc.textContent = "window.__f=[];var last=performance.now();(function loop(t){window.__f.push(t-last);last=t;requestAnimationFrame(loop)})(performance.now());";
    document.body.appendChild(sc);
  '''+s[b:]
s=s.replace('const f = window.__f.slice(3).sort((a,b)=>a-b); window.__f=[];','const w = window; const arr = w.__f || []; const f = arr.slice(3).sort((a,b)=>a-b); w.__f = [];')
s=s.replace('return { n: f.length,','return { n: f.length, raw: arr.length,')
open(p,'w').write(s)
