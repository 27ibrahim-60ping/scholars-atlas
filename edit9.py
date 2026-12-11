
import re
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:90])
    s=s.replace(a,b)

# imports + const
rep('import type { PointerEvent, ChangeEvent, CSSProperties, KeyboardEvent } from "grok/canvas";','import type { PointerEvent, ChangeEvent, CSSProperties, KeyboardEvent, MouseEvent as RMouse } from "grok/canvas";')
rep('const MAXZ = 8;','const OV = 1.7; // the map layers are drawn OV x the viewport size, so a pan only moves a pre-rendered layer\nconst MAXZ = 8;')

# remove hover state
a=s.index('  const [hover, setHover] = useState<string | null>(null);')
b=s.index('  const rootRef = useRef')
s=s[:a]+s[b:]

# gesture engine
a=s.index('  // Gesture engine:')
b=s.index('  const downCity = useRef')
engine='''  // Gesture engine. The static map layers (relief, vector canvas, marker overlay) live on one "stage" that is drawn
  // OV x the viewport size and promoted to its own compositor layer. During drag / pinch / wheel the stage is only
  // moved with a CSS transform (requestAnimationFrame-throttled, no transition, no React state), so each frame costs
  // the compositor a texture move and no re-rasterisation. React state is committed on gesture end (or if the
  // pre-rendered area runs out), which redraws the layers crisply for the new zoom and recomputes labels once.
  const SW = Math.round(vp.w * OV), SH = Math.round(vp.h * OV);
  const mx = Math.round((SW - vp.w) / 2), my = Math.round((SH - vp.h) / 2);
  const stageRef = useRef<HTMLDivElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const live = useRef<View>(view);
  const committed = useRef<View>(view);
  const gest = useRef(false);
  const rafId = useRef(0);
  const wheelEnd = useRef<number | null>(null);
  const lastSoft = useRef(0);
  const applyT = (el: HTMLElement) => {
    const c = committed.current, L = live.current; const k = L.s / c.s;
    const tx0 = L.x - c.x * k, ty0 = L.y - c.y * k;
    el.style.transform = k === 1 && tx0 === 0 && ty0 === 0 ? "none" : "translate3d(" + tx0 + "px," + ty0 + "px,0) scale(" + k + ")";
  };
  const paintLive = () => { rafId.current = 0; if (stageRef.current) applyT(stageRef.current); };
  const scheduleLive = (v: View) => {
    gest.current = true;
    const L = clampV(v); live.current = L;
    const c = committed.current; const k = L.s / c.s; const tx0 = L.x - c.x * k, ty0 = L.y - c.y * k;
    const out = tx0 - k * mx > 2 || k * (SW - mx) + tx0 < vp.w - 2 || ty0 - k * my > 2 || k * (SH - my) + ty0 < vp.h - 2;
    const now = performance.now();
    if (out && now - lastSoft.current > 90) {
      lastSoft.current = now;
      if (rafId.current) { cancelAnimationFrame(rafId.current); rafId.current = 0; }
      setView(L); return;
    }
    if (!rafId.current) rafId.current = requestAnimationFrame(paintLive);
  };
  const endGesture = () => {
    if (rafId.current) { cancelAnimationFrame(rafId.current); rafId.current = 0; paintLive(); }
    gest.current = false;
    const L = live.current, c = committed.current;
    if (L.s !== c.s || L.x !== c.x || L.y !== c.y) { setAnim(false); setView(L); }
  };
  // runs in React's commit phase (before paint): the stage is re-based on the freshly committed view
  const stageRefCb = (el: HTMLDivElement | null) => {
    stageRef.current = el;
    committed.current = view;
    if (!el) return;
    if (!gest.current) { live.current = view; el.style.transform = "none"; } else applyT(el);
  };

  // static vector layers, drawn on one canvas at the device pixel ratio (crisp at every zoom, redrawn only on commit)
  const pathsRef = useRef<{ lakes: Path2D; land: Path2D; grat: Path2D; riv: [number, Path2D][] } | null>(null);
  const dpr = typeof window !== "undefined" ? Math.min(3, window.devicePixelRatio || 1) : 1;
  useEffect(() => {
    const cv = canvasRef.current; if (!cv) return;
    const ctx = cv.getContext("2d"); if (!ctx) return;
    if (!pathsRef.current) pathsRef.current = { lakes: new Path2D(VEC.lakes), land: new Path2D(VEC.land), grat: new Path2D(VEC.grat), riv: VEC.riv.map(([sr, d]) => [sr, new Path2D(d)] as [number, Path2D]) };
    const P = pathsRef.current; const sc = view.s;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.setTransform(dpr * sc, 0, 0, dpr * sc, dpr * (view.x + mx), dpr * (view.y + my));
    ctx.lineJoin = "round"; ctx.lineCap = "round";
    ctx.fillStyle = "#d3d2bd"; ctx.fill(P.lakes);
    ctx.strokeStyle = "#4b5a58"; ctx.lineWidth = 0.6 / sc; ctx.stroke(P.lakes);
    ctx.strokeStyle = "#5f7472";
    for (const [sr, path] of P.riv) { ctx.lineWidth = Math.max(0.45, Math.min(1.3, 1.45 - 0.14 * sr)) / sc; ctx.stroke(path); }
    ctx.strokeStyle = "#3a2c1c"; ctx.lineWidth = 0.9 / sc; ctx.stroke(P.land);
    ctx.globalAlpha = 0.45; ctx.strokeStyle = "#8a6d3b"; ctx.lineWidth = 0.6 / sc; ctx.setLineDash([3 / sc, 4 / sc]); ctx.stroke(P.grat);
    ctx.setLineDash([]); ctx.globalAlpha = 1;
  }, [view, vp.w, vp.h, dpr]);

  useEffect(() => {
    const el = vpRef.current; if (!el) return;
    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      const r = el.getBoundingClientRect(); const mx0 = e.clientX - r.left, my0 = e.clientY - r.top;
      const v = live.current; const f = Math.exp(-e.deltaY * 0.0015); const s = Math.max(minS * 0.85, Math.min(minS * MAXZ, v.s * f));
      scheduleLive({ s, x: mx0 - (mx0 - v.x) * (s / v.s), y: my0 - (my0 - v.y) * (s / v.s) });
      if (wheelEnd.current) window.clearTimeout(wheelEnd.current);
      wheelEnd.current = window.setTimeout(endGesture, 140);
    };
    el.addEventListener("wheel", onWheel, { passive: false });
    return () => el.removeEventListener("wheel", onWheel);
  }, [clampV, SW, SH]);

'''
s=s[:a]+engine+s[b:]

# camVB
a=s.index('  const camVB =')
b=s.index('\n',a)
s=s[:a]+'  const camVB = (-(view.x + mx) / view.s).toFixed(3) + " " + (-(view.y + my) / view.s).toFixed(3) + " " + (SW / view.s).toFixed(3) + " " + (SH / view.s).toFixed(3);'+s[b:]

# Row
rep('''  const Row = ({ s, extra }: { s: Sch; extra?: string }) => {
    const on = hover === s.i;
    return (
      <div role="button" tabIndex={0} onClick={() => choose(s.i)} onKeyDown={(e: KeyboardEvent<HTMLDivElement>) => { if (e.key === "Enter") choose(s.i); }} onMouseEnter={() => hoverSoon(s.i)} onMouseLeave={() => hoverSoon(null)}
        style={{ cursor: "pointer", padding: "10px 8px 10px 12px", position: "relative", background: on ? "rgba(176,141,74,0.08)" : "transparent", transition: "background .2s", borderBottom: "1px solid rgba(106,88,67,0.13)" }}>
        <span style={{ position: "absolute", left: 0, top: 10, bottom: 10, width: 2, background: on ? pcol(s.p) : "transparent", transition: "background .2s" }} />''','''  const Row = ({ s, extra }: { s: Sch; extra?: string }) => {
    return (
      <div key={s.i} className="atl-row" data-sid={s.i} role="button" tabIndex={0} onClick={() => choose(s.i)} onKeyDown={(e: KeyboardEvent<HTMLDivElement>) => { if (e.key === "Enter") choose(s.i); }}
        style={{ cursor: "pointer", padding: "10px 8px 10px 12px", position: "relative", background: "transparent", borderBottom: "1px solid rgba(106,88,67,0.13)", ["--pc" as string]: pcol(s.p) } as CSSProperties}>
        <span className="atl-bar" style={{ position: "absolute", left: 0, top: 10, bottom: 10, width: 2, background: "transparent" }} />''')
rep('<Source s={s} />','{Source({ s })}')
rep('.map((x) => <Row key={x.s.i} s={x.s} extra={x.roles.map((r) => ROLE[r] ?? r).join(" · ")} />)','.map((x) => Row({ s: x.s, extra: x.roles.map((r) => ROLE[r] ?? r).join(" · ") }))')
rep('{g.items.map((s) => <Row key={s.i} s={s} />)}','{g.items.map((s) => Row({ s }))}')

# hover/flag
rep("  const hovS = hover ? D.S.find((s) => s.i === hover) ?? null : null;\n","")
rep("  const flagS = hovS ?? selS;\n",'''  const flagS = selS;
  // Hover is delegated: one listener on the root, no React state, no per-marker handlers. Row highlight and timeline
  // stroke are CSS :hover; the flag label and the marker pulses are written straight to the DOM after a short debounce.
  const pulseRef = useRef<SVGGElement | null>(null);
  const hovFlagRef = useRef<SVGGElement | null>(null);
  const selFlagRef = useRef<SVGGElement | null>(null);
  const hoverId = useRef<string | null>(null);
  const hoverTimer = useRef<number | null>(null);
  const latest = useRef({ cities, u });
  latest.current = { cities, u };
  const applyHover = (id: string | null) => {
    hoverId.current = id;
    const pg = pulseRef.current, fg = hovFlagRef.current, sf = selFlagRef.current;
    if (pg) while (pg.firstChild) pg.removeChild(pg.firstChild);
    const z = id ? D.S.find((q0) => q0.i === id) ?? null : null;
    if (fg) {
      if (z && z.d != null) {
        const x = tx(z.d); const an: Anchor = x > TW * 0.8 ? "end" : x < TW * 0.2 ? "start" : "middle";
        const t = fg.querySelector("text"), c = fg.querySelector("circle");
        if (t && c) { c.setAttribute("cx", String(x)); t.setAttribute("x", String(x)); t.setAttribute("text-anchor", an); t.textContent = z.n + ", d. " + z.d; }
        fg.style.display = ""; if (sf) sf.style.display = "none";
      } else { fg.style.display = "none"; if (sf) sf.style.display = ""; }
    }
    if (pg && z) {
      const { cities: cs, u: uu } = latest.current;
      for (const k of uniqCities(z)) {
        const c = cs.find((y) => y.k === k); if (!c) continue; const p = city(k);
        const el = document.createElementNS("http://www.w3.org/2000/svg", "circle");
        el.setAttribute("cx", String(p.x)); el.setAttribute("cy", String(p.y)); el.setAttribute("r", String(rad(c.list.length) * uu * 2));
        el.setAttribute("fill", "none"); el.setAttribute("stroke", pcol(z.p)); el.setAttribute("stroke-width", String(1.2 * uu));
        el.style.animation = "pulse 1.4s ease-out 2"; pg.appendChild(el);
      }
    }
  };
  const onHoverEvt = (e: RMouse<HTMLDivElement>) => {
    if (gest.current) return;
    const t = e.target as Element | null;
    const el = t && t.closest ? t.closest("[data-sid]") : null;
    const id = el ? el.getAttribute("data-sid") : null;
    if (id === hoverId.current && !hoverTimer.current) return;
    if (hoverTimer.current) window.clearTimeout(hoverTimer.current);
    hoverTimer.current = window.setTimeout(() => { hoverTimer.current = null; if (id !== hoverId.current) applyHover(id); }, id ? 60 : 30);
  };
  useEffect(() => { applyHover(null); }, [selS, cityKey, period, q]);
''')
rep("const isH = hover === s.i; return (","return (")
rep('<g key={s.i} style={{ cursor: "pointer" }} onClick={() => choose(s.i)} onMouseEnter={() => hoverSoon(s.i)} onMouseLeave={() => hoverSoon(null)}>','<g key={s.i} className="atl-tlg" data-sid={s.i} style={{ cursor: "pointer" }} onClick={() => choose(s.i)}>')
rep('y1={isS || isH ? 28 : 37} y2={isS || isH ? 66 : 61} stroke={isS || isH ? PARCH : pcol(s.p)} strokeWidth={isS || isH ? 2 : 1.3} opacity={on ? 1 : 0.16} style={{ filter: on ? "none" : "none" }} />','y1={isS ? 28 : 37} y2={isS ? 66 : 61} stroke={isS ? PARCH : pcol(s.p)} strokeWidth={isS ? 2 : 1.3} opacity={on ? 1 : 0.16} />')
rep('''          <g pointerEvents="none"><circle cx={x} cy={26} r={2.4} fill={PARCH} /><text x={x} y={18} textAnchor={an} fontFamily={SERIF} fontStyle="italic" fontSize={15.3} fill={PARCH}>{flagS.n + ", d. " + flagS.d}</text></g>); })()}''','''          <g ref={selFlagRef} pointerEvents="none"><circle cx={x} cy={26} r={2.4} fill={PARCH} /><text x={x} y={18} textAnchor={an} fontFamily={SERIF} fontStyle="italic" fontSize={15.3} fill={PARCH}>{flagS.n + ", d. " + flagS.d}</text></g>); })()}
        <g ref={hovFlagRef} pointerEvents="none" style={{ display: "none" }}><circle cy={26} r={2.4} fill={PARCH} /><text y={18} fontFamily={SERIF} fontStyle="italic" fontSize={15.3} fill={PARCH} /></g>''')

# root events + css
rep('<div ref={rootRef} style={{ background: NAVY,','<div ref={rootRef} onMouseOver={onHoverEvt} onMouseOut={onHoverEvt} style={{ background: NAVY,')
rep('.atl-scroll::-webkit-scrollbar{width:8px}','.atl-row:hover{background:rgba(176,141,74,.08)!important} .atl-row:hover .atl-bar{background:var(--pc)!important} .atl-tlg:hover line{stroke:#f3ead4;stroke-width:2.2px} .atl-scroll::-webkit-scrollbar{width:8px}')

# map JSX
rep('<div ref={worldRef} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%", transformOrigin: "0 0" }}>','<div ref={stageRefCb} style={{ position: "absolute", left: -mx, top: -my, width: SW, height: SH, transformOrigin: mx + "px " + my + "px", willChange: "transform" }}>')
rep('left: view.x, top: view.y, width: MW * view.s','left: view.x + mx, top: view.y + my, width: MW * view.s')
rep('<svg viewBox={camVB} width={vp.w} height={vp.h} style={{ position: "absolute", left: 0, top: 0, overflow: "hidden" }}>','<canvas ref={canvasRef} width={Math.round(SW * dpr)} height={Math.round(SH * dpr)} style={{ position: "absolute", left: 0, top: 0, width: SW, height: SH, pointerEvents: "none" }} />\n                <svg viewBox={camVB} width={SW} height={SH} style={{ position: "absolute", left: 0, top: 0, overflow: "hidden" }}>')
# drop vector svg paths
a=s.index('                  <path d={VEC.lakes}')
b=s.index('                    <g pointerEvents="none" opacity={regFade')
s=s[:a]+s[b:]
rep('                      const hv = hover ? c.list.some((x) => x.s.i === hover) : false;\n','')
rep('{(hv || isCity) && <circle cx={p.x} cy={p.y} r={rr * 2} fill="none" stroke={fill} strokeWidth={1.2 * u} style={{ animation: "pulse 1.4s ease-out infinite" }} />}','{isCity && <circle cx={p.x} cy={p.y} r={rr * 2} fill="none" stroke={fill} strokeWidth={1.2 * u} style={{ animation: "pulse 1.4s ease-out 3" }} />}')
rep('                    ))}\n                </svg>\n                </div>','                    ))}\n                    <g ref={pulseRef} pointerEvents="none" />\n                </svg>\n                </div>')
# legend
rep('maxWidth: narrow ? 230 : 420 }}>','maxWidth: "min(420px, calc(100% - 68px))", boxSizing: "border-box" }}>')
open(p,'w').write(s)
print('ok')
