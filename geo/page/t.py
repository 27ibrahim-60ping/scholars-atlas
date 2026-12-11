import json
M=json.load(open('../map_ext.json'))
def svg(body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="500 250 1100 400" width="2200" height="800"><rect x="-3000" y="-3000" width="9000" height="9000" fill="#ffffff"/>'+body+'</svg>'
riv=''.join('<path d="'+d+'" fill="none" stroke="#0000ff" stroke-width="1"/>' for sr,d,nm in M['rivers'])
lak=''.join('<path d="'+d+'" fill="none" stroke="#ff0000" stroke-width="1"/>' for d in M['lakes'])
grat=''.join('<path d="'+d+'" fill="none" stroke="#00aa00" stroke-width="1"/>' for d in M['grat'])
land=''.join('<path d="'+d+'" fill="none" stroke="#000000" stroke-width="1"/>' for d in M['land'])
open('L_riv.html','w').write(svg(riv)); open('L_lak.html','w').write(svg(lak)); open('L_grat.html','w').write(svg(grat)); open('L_land.html','w').write(svg(land))
