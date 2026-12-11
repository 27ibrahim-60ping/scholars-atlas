
import re
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)

# 1 ogaden
rep('"zabid":["Zabīd",915.9,612.8],','"zabid":["Zabīd",915.9,612.8],"ogaden":["Ogaden",932.3,727.3],')
rep('"pl":[["zabid","travelled"],["sana","travelled"]','"pl":[["ogaden","born (approximate)"],["zabid","travelled"],["sana","travelled"]')

# 3 clamp centre
a=s.index('  const clampV = useCallback')
b=s.index('  const fit = useCallback')
s=s[:a]+'''  // the viewport centre always stays on the map, so deep zoom never lands on empty space beyond it
  const clampV = useCallback((v: View): View => {
    const s = Math.max(minS * 0.85, Math.min(minS * MAXZ, v.s));
    const cx = Math.min(MW, Math.max(0, (vp.w / 2 - v.x) / s));
    const cy = Math.min(MH, Math.max(0, (vp.h / 2 - v.y) / s));
    return { s, x: vp.w / 2 - cx * s, y: vp.h / 2 - cy * s };
  }, [minS, vp.w, vp.h]);
'''+s[b:]

# gesture engine
a=s.index('  useEffect(() => {\n    const el = vpRef.current; if (!el) return;\n    const onWheel')
b=s.index('  const filtered = useMemo')
engine='''  // Gesture engine: during drag / pinch / wheel the new view is applied as one CSS transform on a single
  // wrapper (requestAnimationFrame-throttled), with no React state update; React state is committed on gesture end,
  // which also recomputes the label layout once.
  const worldRef = useRef<HTMLDivElement | null>(null);
  const live = useRef<View>(view);
  const committed = useRef<View>(view);
  const gest = useRef(false);
  const rafId = useRef(0);
  const wheelEnd = useRef<number | null>(null);
  const paintLive = () => {
    rafId.current = 0;
    const el = worldRef.current; if (!el) return;
    const c = committed.current, L = live.current; const k = L.s / c.s;
    el.style.transform = "translate(" + (L.x - c.x * k) + "px," + (L.y - c.y * k) + "px) scale(" + k + ")";
  };
  const scheduleLive = (v: View) => {
    gest.current = true;
    live.current = clampV(v);
    if (!rafId.current) rafId.current = requestAnimationFrame(paintLive);
  };
  const endGesture = () => {
    if (rafId.current) { cancelAnimationFrame(rafId.current); rafId.current = 0; paintLive(); }
    gest.current = false;
    const L = live.current, c = committed.current;
    if (L.s !== c.s || L.x !== c.x || L.y !== c.y) { setAnim(false); setView(L); }
  };
  useLayoutEffect(() => {
    committed.current = view;
    if (!gest.current) {
      live.current = view;
      if (worldRef.current) worldRef.current.style.transform = "none";
    } else paintLive();
  }, [view]);

  useEffect(() => {
    const el = vpRef.current; if (!el) return;
    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      const r = el.getBoundingClientRect(); const mx = e.clientX - r.left, my = e.clientY - r.top;
      const v = live.current; const f = Math.exp(-e.deltaY * 0.0015); const s = v.s * f;
      scheduleLive({ s, x: mx - (mx - v.x) * (s / v.s), y: my - (my - v.y) * (s / v.s) });
      if (wheelEnd.current) window.clearTimeout(wheelEnd.current);
      wheelEnd.current = window.setTimeout(endGesture, 140);
    };
    el.addEventListener("wheel", onWheel, { passive: false });
    return () => el.removeEventListener("wheel", onWheel);
  }, [clampV]);

  const downCity = useRef<string | null>(null);
  const onDown = (e: PointerEvent<HTMLDivElement>) => {
    pts.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
    try { (e.currentTarget as HTMLDivElement).setPointerCapture(e.pointerId); } catch { /* ignore */ }
    const v = live.current;
    if (pts.current.size === 2) {
      const a = [...pts.current.values()];
      pinch.current = { d: Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y), s: v.s, cx: (a[0].x + a[1].x) / 2, cy: (a[0].y + a[1].y) / 2, vx: v.x, vy: v.y };
      drag.current = null; downCity.current = null; return;
    }
    const t = e.target as Element | null;
    const g0 = t && (t as Element).closest ? (t as Element).closest("[data-city]") : null;
    downCity.current = g0 ? g0.getAttribute("data-city") : null;
    drag.current = { id: e.pointerId, x: e.clientX, y: e.clientY, vx: v.x, vy: v.y, moved: false };
  };
  const onMove = (e: PointerEvent<HTMLDivElement>) => {
    if (!pts.current.has(e.pointerId)) return;
    pts.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pinch.current && pts.current.size === 2 && vpRef.current) {
      const a = [...pts.current.values()]; const d = Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y);
      const r = vpRef.current.getBoundingClientRect(); const p = pinch.current; const mx = p.cx - r.left, my = p.cy - r.top;
      const s = p.s * d / p.d;
      scheduleLive({ s, x: mx - (mx - p.vx) * (s / p.s), y: my - (my - p.vy) * (s / p.s) }); return;
    }
    const g = drag.current; if (!g || g.id !== e.pointerId) return;
    const dx = e.clientX - g.x, dy = e.clientY - g.y;
    if (!g.moved && Math.hypot(dx, dy) > 4) g.moved = true;
    if (g.moved) scheduleLive({ s: live.current.s, x: g.vx + dx, y: g.vy + dy });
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
    if (g && g.moved) endGesture();
    if (wasTap && ck) chooseCity(ck);
  };
  const zoomBy = (f: number) => { setAnim(true); const v = live.current; const cx = vp.w / 2, cy = vp.h / 2; const s = v.s * f; gest.current = false; setView(clampV({ s, x: cx - (cx - v.x) * (s / v.s), y: cy - (cy - v.y) * (s / v.s) })); };

'''
s=s[:a]+engine+s[b:]
open(p,'w').write(s)
print('ok')
