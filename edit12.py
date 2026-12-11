
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
old='''    const t = e.target as Element | null;
    const g0 = t && (t as Element).closest ? (t as Element).closest("[data-city]") : null;
    downCity.current = g0 ? g0.getAttribute("data-city") : null;'''
assert s.count(old)==1
new='''    // nearest marker centre among the markers whose hit area is under the pointer (overlapping neighbours resolve to the closest)
    let best: string | null = null, bd = 1e9;
    for (const el of document.elementsFromPoint(e.clientX, e.clientY)) {
      const g = el.closest ? el.closest("[data-city]") : null; const c = g ? g.querySelector("circle") : null; if (!g || !c) continue;
      const r = c.getBoundingClientRect(); const dd = Math.hypot(r.x + r.width / 2 - e.clientX, r.y + r.height / 2 - e.clientY);
      if (dd < bd) { bd = dd; best = g.getAttribute("data-city"); }
    }
    downCity.current = best;'''
s=s.replace(old,new)
open(p,'w').write(s)
