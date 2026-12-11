
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:90]); s=s.replace(a,b)
# (c) wheel
rep('''      const v = live.current; const f = Math.exp(-e.deltaY * 0.0015); const s = Math.max(minS * 0.85, Math.min(minS * MAXZ, v.s * f));''','''      // pixels, lines and pages all become pixels; a mouse notch (100 px) is about 1.22x, a trackpad pinch (ctrl+wheel) is finer but scaled up
      let dy = e.deltaY * (e.deltaMode === 1 ? 33 : e.deltaMode === 2 ? vp.h : 1);
      dy = Math.max(-240, Math.min(240, dy));
      const v = live.current; const f = Math.exp(-dy * (e.ctrlKey ? 0.01 : 0.002)); const s = Math.max(minS * 0.85, Math.min(minS * MAXZ, v.s * f));''')
rep('  }, [clampV, SW, SH]);','  }, [clampV, SW, SH, vp.h]);')
# (b) no threshold: pan immediately, tap only if it stayed within 4px
rep('''    if (!g.moved && Math.hypot(dx, dy) > 4) g.moved = true;
    if (g.moved) scheduleLive({ s: live.current.s, x: g.vx + dx, y: g.vy + dy });''','''    if (!g.moved && Math.hypot(dx, dy) > 4) g.moved = true;
    scheduleLive({ s: live.current.s, x: g.vx + dx, y: g.vy + dy });''')
rep('    if (g && g.moved) endGesture();','    if (g && gest.current) endGesture();')
# (d) hover delay
rep('}, id ? 60 : 30);','}, 10);')
rep('<circle cx={p.x} cy={p.y} r={rr + 9 * u} fill="transparent" />','<circle cx={p.x} cy={p.y} r={rr + 14 * u} fill="transparent" />\n                          <circle className="atl-ring" cx={p.x} cy={p.y} r={rr + 5 * u} fill="none" stroke={fill} strokeWidth={1.4 * u} opacity={0} />')
rep('<g key={c.k} data-city={c.k} style=','<g key={c.k} className="atl-city" data-city={c.k} style=')
rep('.atl-row:hover{','.atl-city:hover .atl-ring{opacity:.9!important} .atl-row:hover{')
open(p,'w').write(s)
print('ok')
