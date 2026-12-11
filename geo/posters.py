
import json,math,sys,html
sys.path.insert(0,'/workspace/scholars-atlas/geo')
import render_map as RM
G=RM.G; P=RM.P
S=json.load(open('/workspace/scholars-atlas/scholars.json'))
COL={'early':'#9b3b25','middle':'#2d6a5f','later':'#2c4a7c'}
TITLE={'early':('I','The Early Scholars','From the Tābiʿūn to the end of the fourth century AH'),
       'middle':('II','The Middle Scholars','The fifth to the eighth centuries AH'),
       'later':('III','The Later Scholars','The ninth century AH to the present')}
CROP={'early':(-9,75,14,45.5),'middle':(-9,70,14,45.5),'later':(-16,88,12,45.5)}
SRCS={'siyar':'Siyar','durar':'Durar','daw':'Ḍawʾ','kawakib':'Kawākib','khulasa':'Khulāṣah','silk':'Silk','badr':'Badr','aclam':'Aʿlām','dsn':'Durar Saniyyah','tadhkira':'Tadhkirah','nuzhat':'Nuzhah','majmu-hammad':'Majmūʿ','wasitiyyah':'Wāsiṭiyyah intro.','mujam':'Muʿjam Jāmiʿ','none':'unverified'}
def esc(t): return html.escape(t)
def bbox(l0,l1,a0,a1):
    xs=[];ys=[]
    for lo in [l0+(l1-l0)*i/20 for i in range(21)]:
        for la in (a0,a1):
            x,y=P(lo,la); xs.append(x); ys.append(y)
    return max(0,min(xs)),max(0,min(ys)),min(G['W'],max(xs)),min(G['H'],max(ys))
def primary(s):
    d=[p for p in s['places'] if p['role']=='died']
    if d: return d[0]['key']
    l=[p for p in s['places'] if p['role'] in('lived','taught')]
    return (l[-1] if l else s['places'][-1])['key']
def ref(s):
    src=s['source']
    if s['verification']=='unverified' or src['key'] not in SRCS: return 'unverified'
    r=SRCS[src['key']]+' '+(str(src['volume'])+'/' if src['volume'] else 'p. ')+str(src['page'])
    return r
def labeler(items,u,obstacles,vb=None):
    # items: list of (key,x,y,r,text_w,text_h,lines)
    placed=list(obstacles); out=[]
    for it in items:
        k,x,y,r,w,h=it['k'],it['x'],it['y'],it['r'],it['w'],it['h']
        done=False
        for rad in [1,1.6,2.4,3.4,4.6,6]:
            for ang in [0,180,-35,35,145,-145,90,-90,-60,60,120,-120]:
                a=math.radians(ang); d=r+1.2*u+(rad-1)*7*u
                ax=x+math.cos(a)*d; ay=y+math.sin(a)*d
                if -50<ang<50 or ang in(0,): bx=ax; anchor='start'
                elif abs(ang)>130: bx=ax-w; anchor='end'
                else: bx=ax-w/2; anchor='middle'
                by=ay-h/2
                box=(bx-1*u,by-1*u,bx+w+1*u,by+h+1*u)
                if vb and (box[0]<vb[0]+2*u or box[2]>vb[2]-2*u or box[1]<vb[1]+2*u or box[3]>vb[3]-2*u): continue
                if any(not(box[2]<p[0] or box[0]>p[2] or box[3]<p[1] or box[1]>p[3]) for p in placed): continue
                placed.append(box); out.append(dict(it,bx=bx,by=by,anchor=anchor,ax=ax,ay=ay,leader=rad>1)); done=True; break
            if done: break
        if not done: out.append(dict(it,bx=x+r+2*u,by=y-h/2,anchor='start',ax=x+r,ay=y,leader=False))
    return out
def overlay(period,scholars,crop,u,inset=None):
    # build city -> list
    cities={}
    for s in scholars:
        for p in s['places']:
            cities.setdefault(p['key'],set()).add(s['num'])
    prim={}
    for s in scholars: prim.setdefault(s['prim'],[]).append(s['num'])
    o=[]; col=COL[period]
    x0,y0,x1,y1=crop
    def inside(k):
        c=G['cities'][k]; return x0<=c['x']<=x1 and y0<=c['y']<=y1
    def inInset(k):
        if not inset: return False
        c=G['cities'][k]; a,b,cc,d=inset; return a<=c['x']<=cc and b<=c['y']<=d
    # arcs
    for s in scholars:
        ks=[]; [ks.append(p['key']) for p in s['places'] if p['key'] not in ks]
        for a,b in zip(ks,ks[1:]):
            A=G['cities'][a];B=G['cities'][b]; mx=(A['x']+B['x'])/2; my=(A['y']+B['y'])/2; dx=B['x']-A['x']; dy=B['y']-A['y']; L=math.hypot(dx,dy) or 1; off=min(50,L*0.18)
            o.append(f'<path d="M{A["x"]},{A["y"]} Q{mx-dy/L*off:.1f},{my+dx/L*off:.1f} {B["x"]},{B["y"]}" fill="none" stroke="{col}" stroke-opacity="0.32" stroke-width="{0.9*u:.2f}"/>')
    items=[]; obst=[]
    if inset and not period=='__':
        a,b,cc,d=inset; obst.append((a,b,cc,d))
    for k,nums in sorted(cities.items(),key=lambda kv:-len(kv[1])):
        if not inside(k): continue
        c=G['cities'][k]; n=len(nums); r=(2.6+0.9*math.sqrt(n))*u
        obst.append((c['x']-r,c['y']-r,c['x']+r,c['y']+r))
        if inInset(k):
            o.append(f'<circle cx="{c["x"]}" cy="{c["y"]}" r="{r*0.7:.2f}" fill="{col}" stroke="#f3ead4" stroke-width="{0.5*u:.2f}"/>'); continue
        o.append(f'<circle cx="{c["x"]}" cy="{c["y"]}" r="{r+1.1*u:.2f}" fill="#f3ead4" fill-opacity="0.9"/><circle cx="{c["x"]}" cy="{c["y"]}" r="{r:.2f}" fill="{col}" stroke="#f3ead4" stroke-width="{0.5*u:.2f}"/>')
        pn=sorted(prim.get(k,[]))
        fs=6.2*u; ns=4.6*u
        name=c['name']; numtxt=' · '.join(map(str,pn))
        w=max(len(name)*fs*0.46, len(numtxt)*ns*0.5 if pn else 0); h=fs*1.05+(ns*1.15 if pn else 0)
        items.append(dict(k=k,x=c['x'],y=c['y'],r=r,w=w,h=h,name=name,num=numtxt,fs=fs,ns=ns))
    lab=labeler(items,u,obst,(x0,y0,x1,y1))
    for l in lab:
        qx=min(max(l['x'],l['bx']),l['bx']+l['w']); qy=min(max(l['y'],l['by']),l['by']+l['h'])
        dd=math.hypot(qx-l['x'],qy-l['y'])
        if dd>l['r']+3*u:
            sx=l['x']+(qx-l['x'])/dd*l['r']; sy=l['y']+(qy-l['y'])/dd*l['r']
            o.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{qx:.1f}" y2="{qy:.1f}" stroke="#3a2c1c" stroke-width="{0.35*u:.2f}" stroke-opacity="0.8"/><circle cx="{qx:.1f}" cy="{qy:.1f}" r="{0.5*u:.2f}" fill="#3a2c1c"/>')
        tx={'start':l['bx'],'end':l['bx']+l['w'],'middle':l['bx']+l['w']/2}[l['anchor']]
        y=l['by']+l['fs']*0.85
        o.append(f'<text x="{tx:.1f}" y="{y:.1f}" text-anchor="{l["anchor"]}" font-family="Cormorant Garamond" font-style="italic" font-weight="700" font-size="{l["fs"]:.2f}" fill="#2a2016" stroke="#efe5cb" stroke-width="{1.2*u:.2f}" paint-order="stroke">{esc(l["name"])}</text>')
        if l['num']:
            o.append(f'<text x="{tx:.1f}" y="{y+l["ns"]*1.2:.1f}" text-anchor="{l["anchor"]}" font-family="Cormorant Garamond" font-weight="700" font-size="{l["ns"]:.2f}" fill="{col}" stroke="#efe5cb" stroke-width="{1.0*u:.2f}" paint-order="stroke">{esc(l["num"])}</text>')
    if inset:
        a,b,cc,d=inset
        o.append(f'<rect x="{a}" y="{b}" width="{cc-a}" height="{d-b}" fill="none" stroke="#7d6230" stroke-width="{0.6*u:.2f}" stroke-dasharray="{2*u:.2f} {1.5*u:.2f}"/>')
    return ''.join(o)
def mapsvg(period,scholars,ll,wmm,hmm,inset_ll=None,is_inset=False):
    x0,y0,x1,y1=bbox(*ll)
    # fit aspect
    ar=wmm/hmm; w=x1-x0; h=y1-y0
    if w/h>ar: nh=w/ar; cy=(y0+y1)/2; y0,y1=cy-nh/2,cy+nh/2
    else: nw=h*ar; cx=(x0+x1)/2; x0,x1=cx-nw/2,cx+nw/2
    u=(x1-x0)/wmm*1.0  # map units per mm
    inset=None
    if inset_ll and not is_inset: inset=bbox(*inset_ll)
    ov=overlay(period,scholars,(x0,y0,x1,y1),u,inset)
    base=RM.svg(include_regions=not is_inset)
    import re
    base=re.sub(r'<svg ([^>]*?)viewBox="[^"]*" width="[^"]*" height="[^"]*">', lambda m:'<svg '+m.group(1)+f'viewBox="{x0:.1f} {y0:.1f} {x1-x0:.1f} {y1-y0:.1f}" width="{wmm}mm" height="{hmm}mm" preserveAspectRatio="xMidYMid slice">', base, count=1)
    base=base.replace(f'<rect width="{G["W"]:.1f}" height="{G["H"]}" fill="#d3d2bd"/>',f'<rect x="-2000" y="-2000" width="6000" height="5000" fill="#d3d2bd"/>')
    return base.replace('</svg>',ov+'</svg>')
def poster(period):
    sch=[s for s in S if s['period']==period]
    sch.sort(key=lambda s:(s['death']['ah'] or {'ali-miaw':1243}.get(s['id']) or (1450 if period=='later' else 650)))
    for i,s in enumerate(sch): s['num']=i+1; s['prim']=primary(s)
    num,title,sub=TITLE[period]; col=COL[period]
    ll=CROP[period]; inset_ll=(43.2,47.9,23.2,27.3) if period=='later' else (33.6,37.6,30.9,34.6)
    main=mapsvg(period,sch,ll,562,255,inset_ll)
    IW,IH=((150,92) if period=='later' else (96,104))
    ins=mapsvg(period,sch,inset_ll,IW,IH,None,True)
    inscss=('.inset{top:5mm;bottom:auto;width:150mm;height:100mm}' if period=='later' else '')
    nsiy=sum(1 for s in sch if s['source']['key']=='siyar'); nun=sum(1 for s in sch if s['verification']=='unverified'); noth=len(sch)-nsiy-nun
    rows=[]
    for s in sch:
        d=s['death']; dd=f"d. {d['ah']} / {d['ce']}" if d['ah'] else ('d. living' if (d['note'] or '').startswith('Living') else 'd. — (not stated)')
        r=ref(s); badge='' if s['source']['key']=='siyar' else (' class="o"' if s['verification']!='unverified' else ' class="u"')
        rows.append(f'<div class="e"><span class="n">{s["num"]}</span><span class="nm">{esc(s["name"]["translit"])}</span><span class="d">{dd.replace("d. ","")}</span><span class="r"{badge}>{esc(r)}</span></div>')
    cols=5 if len(sch)>30 else 3
    srcnote={'early':'All entries are cited from Siyar Aʿlām al-Nubalāʾ by volume and page of the Risālah edition.',
             'middle':'Up to 656 AH, entries are cited from Siyar (Risālah edition). Siyar has no entries for the 8th century, so those scholars are cited from Ibn Ḥajar’s al-Durar al-Kāminah (Hyderabad, 2nd ed.). Al-Nawawī is cited from al-Dhahabī’s Tadhkirat al-Ḥuffāẓ.',
             'later':'None of these scholars is in Siyar. Each is cited from the work used, chiefly vol. 16 of Ibn Qāsim’s al-Durar al-Saniyyah for the scholars of Najd. “Muʿjam Jāmiʿ” is an online compilation (partly verified). Entries marked unverified could not be checked against their named source.'}[period]
    css=f'''@page{{size:594mm 420mm;margin:0}} *{{box-sizing:border-box}} body{{margin:0;width:594mm;height:420mm;background:#0e1a2b;font-family:'Cormorant Garamond',serif;color:#2a2016;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.sheet{{position:absolute;left:9mm;top:9mm;width:576mm;height:402mm;background:#f1e7cf;border:0.6mm solid #b08d4a;outline:0.25mm solid #d6bd86;outline-offset:1.6mm;padding:7mm 7mm 6mm}}
.hd{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:0.35mm solid #b08d4a;padding-bottom:3mm;height:34mm}}
.k{{font-family:'Cormorant SC';letter-spacing:.32em;font-size:13pt;color:#7d6230}} h1{{font-weight:500;font-size:44pt;margin:1mm 0 0;line-height:1}} h1 i{{color:{col}}} .sub{{font-style:italic;font-size:16pt;color:#6a5843;margin-top:1mm}}
.num{{font-family:'Cormorant SC';font-size:60pt;color:{col};line-height:.9;text-align:right}} .num small{{display:block;font-size:12pt;letter-spacing:.25em;color:#6a5843}}
.map{{position:relative;margin-top:4mm;border:0.4mm solid #2a2016;outline:0.2mm solid #b08d4a;outline-offset:1mm;width:562mm;height:255mm;overflow:hidden}}
.inset{{position:absolute;right:5mm;bottom:5mm;width:96mm;height:112mm;background:#f1e7cf;border:0.4mm solid #2a2016;padding:0;box-shadow:0 0 0 1mm #f1e7cf}}
.inset .t{{position:absolute;left:0;right:0;top:0;height:8mm;font-family:'Cormorant SC';letter-spacing:.2em;font-size:10pt;text-align:center;line-height:8mm;color:#6a5843;border-bottom:0.25mm solid #b08d4a;background:#f1e7cf;z-index:2}}
.inset svg{{position:absolute;top:8mm;left:0}}
.leg{{position:absolute;left:5mm;bottom:5mm;background:rgba(241,231,207,.93);border:0.3mm solid #b08d4a;padding:2.5mm 4mm;font-size:11pt;max-width:120mm}} .leg b{{font-family:'Cormorant SC';letter-spacing:.18em;font-weight:500;color:#6a5843;font-size:10pt}}
.dot{{display:inline-block;width:3.2mm;height:3.2mm;border-radius:50%;background:{col};vertical-align:-0.5mm;margin-right:1.5mm}}
.list{{margin-top:4.5mm;column-count:{cols};column-gap:7mm;column-rule:0.2mm solid rgba(176,141,74,.6);font-size:10.2pt;line-height:1.3}}
.e{{display:grid;grid-template-columns:6mm 1fr auto auto;column-gap:1.5mm;break-inside:avoid;padding:0.35mm 0;border-bottom:0.1mm solid rgba(106,88,67,.18)}}
.e .n{{font-weight:700;color:{col};text-align:right}} .e .nm{{font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}} .e .d{{color:#6a5843;font-style:italic;font-size:9.4pt;white-space:nowrap}} .e .r{{align-self:center;font-family:'Cormorant SC';font-size:9pt;letter-spacing:.06em;color:#6a5843;white-space:nowrap}}
.e .r.o{{color:#7d6230;border:0.2mm solid #b08d4a;padding:0 1mm}} .e .r.u{{color:#9b3b25;border:0.2mm solid #9b3b25;padding:0 1mm}}
.ft{{position:absolute;left:7mm;right:7mm;bottom:5mm;display:flex;justify-content:space-between;font-size:9.5pt;font-style:italic;color:#6a5843;border-top:0.2mm solid rgba(176,141,74,.6);padding-top:1.5mm}}
'''
    htm=f'''<html><head><meta charset="utf-8"><style>{css}{inscss}</style></head><body><div class="sheet">
<div class="hd"><div><div class="k">The Scholars of Ahl al-Sunnah · A historical atlas</div><h1>{title.split(' ',1)[0]} <i>{esc(title.split(' ',1)[1])}</i></h1><div class="sub">{esc(sub)} · {len(sch)} scholars</div></div><div class="num">{num}<small>Plate {num} of III</small></div></div>
<div class="map">{main}
<div class="inset"><div class="t">Inset · {'Najd' if period=='later' else 'al-Shām and Filasṭīn'}</div>{ins}</div>
<div class="leg"><b>Key</b><br><span class="dot"></span>City named in a scholar’s entry, sized by the number of scholars. The figures under a city name are the scholars who died there or settled there last, numbered as in the list below. Thin arcs join each scholar’s places in the order the source gives them.</div>
</div>
<div class="list">{''.join(rows)}</div>
<div class="ft"><span>{esc(srcnote)} {nsiy} in Siyar · {noth} other named sources · {nun} unverified.</span><span>Coastlines and relief: Natural Earth · Lambert conformal conic projection</span></div>
</div></body></html>'''
    fn=f'/workspace/scholars-atlas/geo/poster_{period}.html'
    open(fn,'w').write(htm); return fn
for p in sys.argv[1:]: print(poster(p))
