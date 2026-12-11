
p='/workspace/scholars-atlas/canvas_round3.tsx'
s=open(p).read()
# remove canvas effect + refs
a=s.index('  // static vector layers, drawn on one canvas')
b=s.index('  useEffect(() => {\n    const el = vpRef.current; if (!el) return;\n    const onWheel')
s=s[:a]+s[b:]
s=s.replace('  const canvasRef = useRef<HTMLCanvasElement | null>(null);\n','')
a=s.index('<canvas ref={canvasRef}')
b=s.index('\n',a)
s=s[:a].rstrip(' ')+s[b+1:]
vec='''                  <path d={VEC.lakes} fill="#d3d2bd" stroke="#4b5a58" strokeWidth={0.6} vectorEffect="non-scaling-stroke" pointerEvents="none" />
                  <g fill="none" stroke="#5f7472" strokeLinecap="round" pointerEvents="none">
                    {VEC.riv.map(([sr, d]) => <path key={"rv" + sr} d={d} strokeWidth={Math.max(0.45, Math.min(1.3, 1.45 - 0.14 * sr))} vectorEffect="non-scaling-stroke" />)}
                  </g>
                  <path d={VEC.land} fill="none" stroke="#3a2c1c" strokeWidth={0.9} vectorEffect="non-scaling-stroke" strokeLinejoin="round" pointerEvents="none" />
                  <path d={VEC.grat} fill="none" stroke="#8a6d3b" strokeOpacity={0.45} strokeWidth={0.6} strokeDasharray="3 4" vectorEffect="non-scaling-stroke" pointerEvents="none" />
'''
k='                    <g pointerEvents="none" opacity={regFade'
assert s.count(k)==1
s=s.replace(k,vec+k)
s=s.replace('const dpr =','const dpr0 =') if 'const dpr =' in s else s
open(p,'w').write(s)
