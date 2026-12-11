
p='canvas_round3.tsx'
s=open(p).read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i)
    assert i>=0 and j>i
    s=s[:i]+new+s[j:]

new_clamp = r'''  // loose bounds: at least KEEP of the viewport (in each axis) stays over the map, so the map can be
  // dragged freely in any direction at any zoom, including when the whole map fits the viewport
  const clampV = useCallback((v: View): View => {
    const s = Math.max(minS * 0.85, Math.min(minS * 14, v.s));
    const cw = MW * s, ch = MH * s;
    const KEEP = 0.18;
    const kx = Math.min(vp.w * KEEP, cw * 0.5), ky = Math.min(vp.h * KEEP, ch * 0.5);
    const x = Math.min(vp.w - kx, Math.max(kx - cw, v.x));
    const y = Math.min(vp.h - ky, Math.max(ky - ch, v.y));
    return { s, x, y };
  }, [minS, vp.w, vp.h]);
'''
cut('  const clampV = useCallback(','  const fit = useCallback(',new_clamp)

new_ptr = r'''  const downCity = useRef<string | null>(null);
  const onDown = (e: PointerEvent<HTMLDivElement>) => {
    pts.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
    try { (e.currentTarget as HTMLDivElement).setPointerCapture(e.pointerId); } catch { /* ignore */ }
    if (pts.current.size === 2) {
      const a = [...pts.current.values()];
      pinch.current = { d: Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y), s: view.s, cx: (a[0].x + a[1].x) / 2, cy: (a[0].y + a[1].y) / 2, vx: view.x, vy: view.y };
      drag.current = null; downCity.current = null; return;
    }
    const t = e.target as Element | null;
    const g0 = t && (t as Element).closest ? (t as Element).closest("[data-city]") : null;
    downCity.current = g0 ? g0.getAttribute("data-city") : null;
    drag.current = { id: e.pointerId, x: e.clientX, y: e.clientY, vx: view.x, vy: view.y, moved: false };
  };
  const onMove = (e: PointerEvent<HTMLDivElement>) => {
    if (!pts.current.has(e.pointerId)) return;
    pts.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pinch.current && pts.current.size === 2 && vpRef.current) {
      const a = [...pts.current.values()]; const d = Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y);
      const r = vpRef.current.getBoundingClientRect(); const p = pinch.current; const mx = p.cx - r.left, my = p.cy - r.top;
      const s = p.s * d / p.d; setAnim(false);
      setView(clampV({ s, x: mx - (mx - p.vx) * (s / p.s), y: my - (my - p.vy) * (s / p.s) })); return;
    }
    const g = drag.current; if (!g || g.id !== e.pointerId) return;
    const dx = e.clientX - g.x, dy = e.clientY - g.y;
    if (!g.moved && Math.hypot(dx, dy) > 4) g.moved = true;
    if (g.moved) { setAnim(false); setView(clampV({ s: view.s, x: g.vx + dx, y: g.vy + dy })); }
  };
  const onUp = (e: PointerEvent<HTMLDivElement>) => {
    const g = drag.current;
    const wasTap = !!g && g.id === e.pointerId && !g.moved && !pinch.current && e.type !== "pointercancel";
    const ck = downCity.current;
    pts.current.delete(e.pointerId);
    try { (e.currentTarget as HTMLDivElement).releasePointerCapture(e.pointerId); } catch { /* ignore */ }
    if (pts.current.size < 2) pinch.current = null;
    if (g && g.id === e.pointerId) drag.current = null;
    downCity.current = null;
    if (wasTap && ck) chooseCity(ck);
  };
'''
cut('  const onDown = (e: PointerEvent<HTMLDivElement>) => {','  const zoomBy = (f: number)',new_ptr)
open(p,'w').write(s)
print('ok')
