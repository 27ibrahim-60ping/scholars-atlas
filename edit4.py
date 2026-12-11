
p='canvas_round3.tsx'
s=open(p).read()
a='''                <div style={{ position: "absolute", left: 0, top: 0, width: MW, height: MH, transformOrigin: "0 0", transform: "translate(" + view.x + "px," + view.y + "px) scale(" + view.s + ")", transition: anim ? "transform .9s cubic-bezier(.22,.8,.22,1)" : "none", willChange: "transform" }}>
                  <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}><Image src="asset:basemap3.jpg" alt="Shaded-relief map of the historical Islamic world from al-Andalus to al-Hind" width={MW} ratio="4800/1923" /></div>
                  <svg viewBox={"0 0 " + MW + " " + MH} width={MW} height={MH} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
'''
assert s.count(a)==1
b='''                {/* coastal lining in the sea, drawn under the relief so only the seaward half shows */}
                <svg viewBox={camVB} width={vp.w} height={vp.h} style={{ position: "absolute", left: 0, top: 0, pointerEvents: "none" }} aria-hidden="true">
                  {LINING.map(([w, col, op], i) => <path key={"ln" + i} d={VEC.land} fill="none" stroke={col} strokeOpacity={op} strokeWidth={w} vectorEffect="non-scaling-stroke" strokeLinejoin="round" />)}
                </svg>
                {/* shaded relief: laid out at its on-screen size (no CSS transform), so the browser resamples the source at device resolution */}
                <div style={{ position: "absolute", left: view.x, top: view.y, width: MW * view.s, height: MH * view.s, pointerEvents: "none" }}>
                  <Image src="asset:relief4.webp" alt="Shaded-relief map of the historical Islamic world from al-Andalus to al-Hind, south to the Horn of Africa" width={MW * view.s} ratio="1600/780" />
                </div>
                <svg viewBox={camVB} width={vp.w} height={vp.h} style={{ position: "absolute", left: 0, top: 0, overflow: "hidden" }}>
                  <path d={VEC.lakes} fill="#d3d2bd" stroke="#4b5a58" strokeWidth={0.6} vectorEffect="non-scaling-stroke" pointerEvents="none" />
                  <g fill="none" stroke="#5f7472" strokeLinecap="round" pointerEvents="none">
                    {VEC.riv.map(([sr, d]) => <path key={"rv" + sr} d={d} strokeWidth={Math.max(0.45, Math.min(1.3, 1.45 - 0.14 * sr))} vectorEffect="non-scaling-stroke" />)}
                  </g>
                  <path d={VEC.land} fill="none" stroke="#3a2c1c" strokeWidth={0.9} vectorEffect="non-scaling-stroke" strokeLinejoin="round" pointerEvents="none" />
                  <path d={VEC.grat} fill="none" stroke="#8a6d3b" strokeOpacity={0.45} strokeWidth={0.6} strokeDasharray="3 4" vectorEffect="non-scaling-stroke" pointerEvents="none" />
'''
s=s.replace(a,b)
# closing: svg close + wrapper close
a2='''                    ))}
                  </svg>
                </div>
                <div style={{ position: "absolute", right: 10, top: 10, display: "flex", flexDirection: "column", gap: 4 }}'''
assert s.count(a2)==1
s=s.replace(a2,'''                    ))}
                </svg>
                <div style={{ position: "absolute", right: 10, top: 10, display: "flex", flexDirection: "column", gap: 4 }}''')
s=s.replace('<g key={c.k} style={{ cursor: "pointer", transition: "opacity .4s" }} opacity={dim ? 0.24 : 1} onClick={() => chooseCity(c.k)}>','<g key={c.k} data-city={c.k} style={{ cursor: "pointer", transition: "opacity .4s" }} opacity={dim ? 0.24 : 1}>')
# camera
anchor='  const u = 1 / view.s; // map units per screen px\n'
assert s.count(anchor)==1
s=s.replace(anchor, anchor+'''  const camVB = (-view.x / view.s).toFixed(3) + " " + (-view.y / view.s).toFixed(3) + " " + (vp.w / view.s).toFixed(3) + " " + (vp.h / view.s).toFixed(3);
''')
open(p,'w').write(s)
print('ok')
