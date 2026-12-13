# Poster pipeline v2: raster backdrop (DEM relief + coast) + vector overlay; editorial index.
import json,math,sys,html,re,os,subprocess
sys.path.insert(0,'/workspace/scholars-atlas/geo')
import render_map as RM, relief as RL
from PIL import Image, ImageFont
G=RM.G; P=RM.P
ROOT='/workspace/scholars-atlas'; OUT=ROOT+'/geo/p2'; os.makedirs(OUT,exist_ok=True)
S=json.load(open(ROOT+'/scholars.json'))
COL={'early':'#9b3b25','middle':'#2d6a5f','later':'#2c4a7c'}
TITLE={'early':('I','Early','From the Tābiʿūn to the end of the fourth century AH'),
       'middle':('II','Middle','The fifth to the eighth centuries AH'),
       'later':('III','Later','The ninth century AH to the present')}
MAPW,MAPH=562,206
NUMS_PER_LINE=7
# places drawn in a closer inset are left out of a wider one
INSET_SKIP={'later':{'C':{'jizan','rukubah','najamiyyah','samitah','jaradiyah'}}}
CROP={'early':(-9.5,73,14.5,45.2),'middle':(-10.5,66,15,45.2),'later':(-16.5,89.5,4.5,45.4)}
# insets: (name, lon0,lon1,lat0,lat1, x_mm,y_mm,w_mm,h_mm, z)  position inside map frame
INSETS={
 'early':[('A','al-Shām',34.2,37.6,31.0,34.6, 6,88,92,112,10),('B','al-ʿIrāq',42.6,48.4,30.0,34.6, 104,124,120,76,7),('C','al-Andalus',-9.6,2.4,35.2,42.2, 6,6,118,76,7)],
 'middle':[('A','al-Shām',34.2,37.6,31.0,34.6, 6,88,92,112,10),('B','al-ʿIrāq and al-Jazīrah',38.6,45.6,32.6,37.4, 104,124,108,76,7),('C','al-Andalus and al-ʿUdwah',-9.6,5.6,34.0,42.2, 6,6,124,76,7)],
 'later':[('A','Najd',43.3,47.6,23.4,27.2, 150,80,104,120,10),('B','Jāzān',42.45,43.12,16.48,16.98, 334,6,104,60,10),('C','al-Yaman',43.05,44.85,13.95,17.15, 6,96,86,104,7),('D','Miṣr',29.6,31.6,29.8,31.4, 444,6,112,60,7)],
}
SRCS={'siyar':'Siyar','durar':'Durar','daw':'Ḍawʾ','kawakib':'Kawākib','khulasa':'Khulāṣah','silk':'Silk','badr':'Badr','aclam':'Aʿlām','dsn':'Durar Saniyyah','tadhkira':'Tadhkirah','nuzhat':'Nuzhah','majmu-hammad':'Majmūʿ','wasitiyyah':'Wāsiṭiyyah','mujam':'Muʿjam Jāmiʿ','watan':'al-Waṭan','royal-court':'Royal Court','jabiri-tarjamah':'Tarjamah','banna-sirah':'Sīrah','multaqa':'Multaqā','subayyil':'al-Subayyil','bayan-99':'al-Bayān','hayat-albani':'Ḥayāt al-Albānī','jami-uthaymin':'al-Jāmiʿ (al-ʿUthaymīn)','tarjamat-muqbil':'Tarjamat Muqbil','hayat-hakami':'Ḥayāt al-Ḥakamī','fatawa-afifi':'Fatāwā ʿAfīfī','tarjamat-hilali':'Tarjamat al-Hilālī','takillah':'Tarjamah (al-Takillah)','watan-luhaydan':'al-Waṭan','dibaj':'Dībāj','tarjamat-ithyubi':'Tarjamah (al-Ithyūbī)','lahz':'Laḥẓ al-Alḥāẓ','web-faqihi':'Markaz Salaf'}
FONT_I=os.path.join(os.path.dirname(__file__),'fonts_local','CormorantGaramond-Italic.ttf')
_fcache={}
def textw(t,size_mm,font=FONT_I):
    k=(font,round(size_mm*20))
    if k not in _fcache: _fcache[k]=ImageFont.truetype(font,int(size_mm*20*4))
    f=_fcache[k]; return f.getlength(t)/80*1.06
def esc(t): return html.escape(t)
def bbox(l0,l1,a0,a1):
    xs=[];ys=[]
    for lo in [l0+(l1-l0)*i/24 for i in range(25)]:
        for la in (a0,a1): x,y=P(lo,la); xs.append(x); ys.append(y)
    for la in [a0+(a1-a0)*i/12 for i in range(13)]:
        for lo in (l0,l1): x,y=P(lo,la); xs.append(x); ys.append(y)
    return min(xs),min(ys),max(xs),max(ys)
def fitvb(ll,wmm,hmm):
    x0,y0,x1,y1=bbox(*ll); ar=wmm/hmm; w=x1-x0; h=y1-y0
    if w/h>ar: nh=w/ar; cy=(y0+y1)/2; y0,y1=cy-nh/2,cy+nh/2
    else: nw=h*ar; cx=(x0+x1)/2; x0,x1=cx-nw/2,cx+nw/2
    return (x0,y0,x1,y1)
U_REF=2.75
def hires_paths(ll,margin=0.6):
    l0,l1,a0,a1=ll[0]-margin,ll[1]+margin,ll[2]-margin,ll[3]+margin
    def ok(r):
        xs=[a for a,b in r]; ys=[b for a,b in r]
        return not(max(xs)<l0 or min(xs)>l1 or max(ys)<a0 or min(ys)>a1)
    def pth(r,close=True): return 'M'+' L'.join('%.2f,%.2f'%P(a,b) for a,b in r)+('Z' if close else '')
    land=[];lakes=[]
    for f,store,minar in [('ne_10m_land.geojson',land,0),('ne_10m_lakes.geojson',lakes,0)]:
        gj=json.load(open(ROOT+'/geo/'+f))
        for ft in gj['features']:
            g=ft['geometry']
            if not g: continue
            cs=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
            for poly in cs:
                for r in poly:
                    if ok(r): store.append(pth(r))
    return land,lakes
def backdrop(tag,vb,wmm,hmm,dpi,z,exag,ll=None):
    x0,y0,x1,y1=vb; wpx=int(round(wmm/25.4*dpi)); hpx=int(round(hmm/25.4*dpi))
    if os.environ.get('REUSE_BD') and os.path.exists(f'{OUT}/{tag}_bd.jpg'): return f'{tag}_bd.jpg'
    rel=f'{OUT}/{tag}_relief.jpg'; RL.render(vb,wpx,hpx,z,exag,rel,quality=92)
    saved=(RM.G['land'],RM.G['lakes'])
    if ll is not None:
        land,lakes=hires_paths(ll); RM.G['land']=land; RM.G['lakes']=lakes
    s=RM.svg(include_regions=False, relief=(os.path.basename(rel),x0,y0,x1-x0,y1-y0))
    RM.G['land'],RM.G['lakes']=saved
    k=((x1-x0)/wmm)/U_REF
    s=re.sub(r'stroke-width="([\d.]+)"',lambda m:'stroke-width="%.3f"'%(float(m.group(1))*k),s)
    s=re.sub(r'stroke-dasharray="([\d. ]+)"',lambda m:'stroke-dasharray="%s"'%' '.join('%.3f'%(float(v)*k) for v in m.group(1).split()),s)
    s=re.sub(r'<svg ([^>]*?)viewBox="[^"]*" width="[^"]*" height="[^"]*">',lambda m:'<svg '+m.group(1)+f'viewBox="{x0:.2f} {y0:.2f} {x1-x0:.2f} {y1-y0:.2f}" width="{wpx}" height="{hpx}" preserveAspectRatio="none">',s,count=1)
    s=s.replace(f'<rect width="{G["W"]:.1f}" height="{G["H"]}" fill="#d3d2bd"/>','<rect x="-4000" y="-4000" width="9000" height="9000" fill="#d3d2bd"/>')
    hf=f'{OUT}/{tag}_bd.html'; open(hf,'w').write('<html><body style="margin:0;overflow:hidden">'+s+'</body></html>')
    png=f'{OUT}/{tag}_bd.png'
    subprocess.run(['timeout','240','google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--virtual-time-budget=3000','--force-device-scale-factor=1',f'--window-size={wpx},{hpx}',f'--screenshot={png}','file://'+hf],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    jpg=f'{OUT}/{tag}_bd.jpg'; Image.open(png).convert('RGB').save(jpg,quality=86,optimize=True); os.remove(png)
    return os.path.basename(jpg)
def primary(s):
    d=[p for p in s['places'] if p['role']=='died'] or [p for p in s['places'] if p['role']=='buried']
    if d: return d[0]['key']
    l=[p for p in s['places'] if p['role'] in('lived','taught')]
    return (l[-1] if l else s['places'][-1])['key']
def ref(s):
    src=s['source']
    if src['key'] not in SRCS:
        # marked † (owner decision, 11 Dec 2026): no source was consulted
        if s['verification']=='unverified': return 'no source consulted'
        raise SystemExit('poster: no short name for source '+src['key']+' ('+s['id']+'); add it to SRCS')
    if s['verification']=='unverified': return SRCS[src['key']]
    if src['volume']: return SRCS[src['key']]+' '+str(src['volume'])+'/'+str(src['page'])
    if src['page']: return SRCS[src['key']]+' p. '+str(src['page'])
    return SRCS[src['key']]
def star(cx,cy,r,col,sw=0.25,fill='none'):
    pts=[]
    for i in range(16):
        a=math.pi/8*i - math.pi/2; rr=r if i%2==0 else r*0.72
        pts.append('%.2f,%.2f'%(cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
def ornament_svg(col,w=60,h=6):
    return (f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}"><line x1="0" y1="{h/2}" x2="{w/2-5}" y2="{h/2}" stroke="#b08d4a" stroke-width="0.25"/>'
            f'<line x1="{w/2+5}" y1="{h/2}" x2="{w}" y2="{h/2}" stroke="#b08d4a" stroke-width="0.25"/>'+star(w/2,h/2,2.6,col,0.3)+star(w/2,h/2,1.2,'#b08d4a',0.2,'#b08d4a')+'</svg>')
def place_labels(items,obst,frame,u):
    placed=list(obst); out=[]
    for it in items:
        x,y,r,w,h=it['x'],it['y'],it['r'],it['w'],it['h']; done=None
        for ring_i,dist in enumerate([0.9,2.2,4.0,6.5,9.5,13.0,17.0,22.0]):
            for ang in [0,180,-30,30,150,-150,-90,90,-60,60,-120,120]:
                a=math.radians(ang); d=r+dist*u
                ax=x+math.cos(a)*d; ay=y+math.sin(a)*d
                if abs(ang)<60: bx=ax
                elif abs(ang)>120: bx=ax-w
                else: bx=ax-w/2
                by=ay-h/2 if abs(ang) not in (90,) else (ay-h if ang<0 else ay)
                box=(bx-0.5*u,by-0.3*u,bx+w+0.5*u,by+h+0.3*u)
                if box[0]<frame[0]+1.5*u or box[2]>frame[2]-1.5*u or box[1]<frame[1]+1.5*u or box[3]>frame[3]-1.5*u: continue
                if any(not(box[2]<p[0] or box[0]>p[2] or box[3]<p[1] or box[1]>p[3]) for p in placed): continue
                done=dict(it,bx=bx,by=by,leader=ring_i>=1); placed.append(box); break
            if done: break
        if not done: done=dict(it,bx=x+r+0.8*u,by=y-h/2,leader=False,forced=True)
        if not done.get('bx') is None and done.get('forced') and os.environ.get('DEBUG_LABELS'): print('  forced:',it['name'])
        out.append(done)
    return out
def overlay(period,sch,vb,wmm,col,insets_mm=(),legend_mm=None,inset_boxes=(),label_all=True,region_labels=True,skip=(),msc=1.0):
    x0,y0,x1,y1=vb; u=(x1-x0)/wmm
    cities={}; died={}
    for s in sch:
        for p in s['places']:
            cities.setdefault(p['key'],set()).add(s['num'])
            if p['role'] in ('died','buried'): died.setdefault(p['key'],set()).add(s['num'])
    o=[]
    def inside(c): return x0<=c['x']<=x1 and y0<=c['y']<=y1
    # region + sea labels (vector)
    if region_labels:
        for t,lo,la,sz,ls in RM.REG:
            x,y=P(lo,la)
            if x0<x<x1 and y0<y<y1: o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Cormorant SC" font-weight="500" font-size="{sz*1.0:.1f}" letter-spacing="{sz*ls:.1f}" fill="#5b4527" fill-opacity="0.55">{esc(t)}</text>')
        for t,lo,la,sz,rot in RM.SEA:
            x,y=P(lo,la)
            if x0<x<x1 and y0<y<y1: o.append(f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({rot} {x:.1f} {y:.1f})" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="{sz:.1f}" letter-spacing="{sz*0.22:.1f}" fill="#2f4b52" fill-opacity="0.7">{esc(t)}</text>')
    obst=[]
    for (bx,by,bw,bh) in list(insets_mm)+([legend_mm] if legend_mm else []):
        obst.append((x0+bx*u-2*u,y0+by*u-2*u,x0+(bx+bw)*u+2*u,y0+(by+bh)*u+2*u))
    def in_inset_box(c):
        return any(a<=c['x']<=b and cc<=c['y']<=d for (a,cc,b,d) in inset_boxes)
    items=[]; marks=[]; counts=[]; drawn=[]
    for k,nums in sorted(cities.items(),key=lambda kv:-len(kv[1])):
        c=G['cities'][k]
        if not inside(c) or k in skip: continue
        n=len(nums); r=(1.05+0.55*math.sqrt(n))*u*msc
        small=in_inset_box(c)
        if small:
            marks.append(f'<circle cx="{c["x"]}" cy="{c["y"]}" r="{0.75*u:.2f}" fill="{col}" stroke="#f6efdc" stroke-width="{0.25*u:.2f}"/>'); continue
        obst.append((c['x']-r-0.3*u,c['y']-r-0.3*u,c['x']+r+0.3*u,c['y']+r+0.3*u))
        marks.append(f'<circle cx="{c["x"]}" cy="{c["y"]}" r="{r+0.45*u:.2f}" fill="#f6efdc" fill-opacity="0.92"/><circle cx="{c["x"]}" cy="{c["y"]}" r="{r:.2f}" fill="{col}"/>')
        overl=any(math.hypot(c['x']-ox,c['y']-oy)<(r+orr)*0.85 for ox,oy,orr in drawn)
        drawn.append((c['x'],c['y'],r))
        if n>=2 and not overl: counts.append(f'<text x="{c["x"]}" y="{c["y"]+r*0.36:.2f}" text-anchor="middle" font-family="EB Garamond" font-weight="600" font-size="{min(r*1.05,2.6*u):.2f}" fill="#f6efdc">{n}</text>')
        fs=(3.1 if n<3 else 3.5 if n<8 else 4.0)*u
        nm=c['name']; fsn=max(3.3*u,fs*0.96)
        ns=sorted(nums); per=NUMS_PER_LINE
        chunks=[ns[i:i+per] for i in range(0,len(ns),per)]
        dk=died.get(k,set())
        wn=max(textw(', '.join(map(str,ch)),fsn/u)*u*1.3 for ch in chunks)
        w=max(textw(nm,fs/u)*u,wn); h=fs*1.0+len(chunks)*fsn*1.08
        items.append(dict(k=k,x=c['x'],y=c['y'],r=r,w=w,h=h,name=nm,fs=fs,n=n,fsn=fsn,chunks=chunks,dk=dk))
    for (a,cc,b,d) in inset_boxes:
        o.append(f'<rect x="{a:.1f}" y="{cc:.1f}" width="{b-a:.1f}" height="{d-cc:.1f}" fill="none" stroke="#5a4426" stroke-width="{0.22*u:.2f}" stroke-dasharray="{1.0*u:.2f} {0.7*u:.2f}"/>')
    lab=place_labels(items,obst,(x0,y0,x1,y1),u)
    lines=[];texts=[]
    for l in lab:
        tx=l['bx']; ty=l['by']+l['h']*0.78
        if l['leader']:
            qx=min(max(l['x'],l['bx']),l['bx']+l['w']); qy=min(max(l['y'],l['by']),l['by']+l['h'])
            dd=math.hypot(qx-l['x'],qy-l['y']) or 1
            sx=l['x']+(qx-l['x'])/dd*(l['r']+0.3*u); sy=l['y']+(qy-l['y'])/dd*(l['r']+0.3*u)
            ex=qx-(qx-l['x'])/dd*0.6*u; ey=qy-(qy-l['y'])/dd*0.6*u
            lines.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{ex:.2f}" y2="{ey:.2f}" stroke="#2e2215" stroke-width="{0.2*u:.2f}" stroke-opacity="0.9"/>')
        ty=l['by']+l['fs']*0.8
        texts.append(f'<text x="{tx:.2f}" y="{ty:.2f}" font-family="Cormorant Garamond" font-style="italic" font-weight="{700 if l["n"]>=3 else 600}" font-size="{l["fs"]:.2f}" fill="#241a10" stroke="#f3ead4" stroke-opacity="0.9" stroke-width="{0.55*u:.2f}" stroke-linejoin="round" paint-order="stroke">{esc(l["name"])}</text>')
        yy=l['by']+l['fs']*1.0
        for ch in l['chunks']:
            yy+=l['fsn']*1.0
            parts=[]
            for j,nn in enumerate(ch):
                sep=', ' if j<len(ch)-1 else ''
                if nn in l['dk']: parts.append(f'<tspan font-weight="800" fill="{col}">{nn}</tspan><tspan>{sep}</tspan>')
                else: parts.append(f'<tspan>{nn}{sep}</tspan>')
            texts.append(f'<text x="{tx:.2f}" y="{yy:.2f}" font-family="EB Garamond" font-weight="600" font-size="{l["fsn"]:.2f}" fill="#1f160c" style="font-variant-numeric:lining-nums" stroke="#f6eedb" stroke-opacity="0.97" stroke-width="{0.62*u:.2f}" stroke-linejoin="round" paint-order="stroke">{"".join(parts)}</text>')
            yy+=l['fsn']*0.08
    return ''.join(o)+''.join(lines)+''.join(marks)+''.join(counts)+''.join(texts), sum(1 for l in lab if l.get('forced'))
def mapsvg(bd,vb,wmm,hmm,ov):
    x0,y0,x1,y1=vb
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {x1-x0:.2f} {y1-y0:.2f}" width="{wmm}mm" height="{hmm}mm">'
            f'<image href="{bd}" x="{x0:.2f}" y="{y0:.2f}" width="{x1-x0:.2f}" height="{y1-y0:.2f}" preserveAspectRatio="none"/>{ov}</svg>')
def fmt_d(s):
    d=s['death']
    if d['ah']: return f"d. {d['ah']}"
    return 'living' if (d['note'] or '').startswith('Living') else '—'
def poster(period,dpi=230):
    sch=[s for s in S if s['period']==period]
    sch.sort(key=lambda s:(s['death']['ah'] or {'ali-miaw':1243}.get(s['id']) or (1450 if period=='later' else 650)))
    for i,s in enumerate(sch): s['num']=i+1; s['prim']=primary(s)
    num,word,sub=TITLE[period]; col=COL[period]
    vb=fitvb(CROP[period],MAPW,MAPH); u=(vb[2]-vb[0])/MAPW
    insets=INSETS[period]
    ins_mm=[(i[6],i[7],i[8],i[9]) for i in insets]
    leg_mm=(MAPW-6-104,MAPH-6-34,104,34)
    ins_boxes=[]; ins_html=[]; forced=0
    for (L,title,l0,l1,a0,a1,ix,iy,iw,ih,z) in insets:
        ivb=fitvb((l0,l1,a0,a1),iw,ih-7); ins_boxes.append(ivb)
        bd=backdrop(f'{period}_{L}',ivb,iw,ih-7,300,z,3.0 if z>=10 else 7.0,ll=(l0,l1,a0,a1) if (l1-l0)*(a1-a0)<40 else None)
        ov,f=overlay(period,sch,ivb,iw,col,region_labels=False,msc=0.8,skip=INSET_SKIP.get(period,{}).get(L,set())); forced+=f
        ins_html.append(f'<div class="inset" style="left:{ix}mm;top:{iy}mm;width:{iw}mm;height:{ih}mm"><div class="it"><b>{L}</b>&ensp;{esc(title)}</div>{mapsvg(bd,ivb,iw,ih-7,ov)}</div>')
        # letter tag on main map
    bd=backdrop(f'{period}_main',vb,MAPW,MAPH,dpi,7,14.0)
    ov,f=overlay(period,sch,vb,MAPW,col,ins_mm,leg_mm,ins_boxes); forced+=f
    tags=''.join(f'<text x="{b[0]+0.8*u:.1f}" y="{b[1]-0.9*u:.1f}" font-family="Cormorant SC" font-weight="600" font-size="{2.6*u:.1f}" fill="#5a4426">{L}</text>' for (L,*_),b in zip(insets,ins_boxes))
    main=mapsvg(bd,vb,MAPW,MAPH,ov+tags)
    # index
    flags={'partial':'<sup class="fl">‡</sup>','unverified':'<sup class="fl">†</sup>'}
    rows=[]
    for s in sch:
        fl=flags.get(s['verification'],'')
        r=ref(s); rc=' u' if r=='not verified' else ''
        place=G['cities'][s['prim']]['name']
        rows.append(f'<div class="e"><div class="n">{s["num"]}</div><div class="b"><div class="nm"><span class="nt">{esc(s["name"]["translit"])}{fl}</span><span class="dd">{fmt_d(s)}</span></div><div class="mt"><span class="pc">{esc(place)}</span><span class="r{rc}">{esc(r)}</span></div></div></div>')
    gaz={}
    for s in sch: gaz.setdefault(s['prim'],[]).append(s['num'])
    def sk(k): return re.sub(r'^(al-|ʿ|Ḥ)','',G['cities'][k]['name']).lower()
    gz=' <span class="sep">·</span> '.join(f'<span class="gk">{esc(G["cities"][k]["name"])}</span>&nbsp;{", ".join(map(str,v))}' for k,v in sorted(gaz.items(),key=lambda kv:sk(kv[0])))
    nsiy=sum(1 for s in sch if s['source']['key']=='siyar'); nun=sum(1 for s in sch if s['verification']=='unverified'); npar=sum(1 for s in sch if s['verification']=='partial')
    srcnote={'early':'Every entry is cited from al-Dhahabī’s Siyar Aʿlām al-Nubalāʾ, by volume and page of the Risālah edition (3rd ed., 1405/1985).',
             'middle':'Entries to 656 AH are cited from Siyar (Risālah edition); al-Nawawī from Tadhkirat al-Ḥuffāẓ; al-Qurṭubī from Ibn Farḥūn’s al-Dībāj al-Mudhahhab; eighth-century scholars from Ibn Ḥajar’s al-Durar al-Kāminah (Hyderabad); al-Shāṭibī from al-Ziriklī’s al-Aʿlām.',
             'later':'Siyar ends c. 660 AH. Each scholar is cited from the work used, chiefly vol. 16 of Ibn Qāsim’s al-Durar al-Saniyyah for Najd; modern entries from published biographies, official statements and obituaries, marked ‡ where the source is not a printed tarjamah.'}[period]
    ncols=7 if len(sch)>66 else 6 if len(sch)>40 else 4
    css=open(ROOT+'/geo/poster2.css').read().replace('$COL',col).replace('$NCOLS',str(ncols))
    if len(sch)<=40: css+='\n.e{padding:1.3mm 0 1.9mm}.e .n,.e .nm{font-size:13.4pt}.mt{font-size:10.4pt;line-height:1.3}.mt .r{font-size:10pt}.nm .dd{font-size:12pt}.cols{column-gap:10mm}.gz{font-size:10.4pt;margin-top:5mm;padding-top:2.6mm}.ix{margin-top:6mm}.ixh{margin-bottom:3.6mm}'
    leg=(f'<div class="leg" style="left:{leg_mm[0]}mm;top:{leg_mm[1]}mm;width:{leg_mm[2]}mm;height:{leg_mm[3]}mm">'
         f'<div class="lk">Key</div><div class="lrow"><svg width="22mm" height="7mm" viewBox="0 0 22 7">'
         f'<circle cx="2.5" cy="3.5" r="1.6" fill="{col}"/><circle cx="8.2" cy="3.5" r="2.1" fill="{col}"/><circle cx="15.4" cy="3.5" r="2.9" fill="{col}"/></svg>'
         f'<span>A place named in a scholar’s entry, sized by how many scholars of this plate it names. The numbers beside it are those scholars in the index; <b style="color:{col}">bold</b> marks where one died or was buried.</span></div>'
         f'<div class="lrow2"><span class="dash"></span><span>Area shown enlarged in an inset (lettered).</span></div></div>')
    htm=f'''<html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="sheet">
<header><div class="hl"><div class="kick">The Scholars of Ahl al-Sunnah <span>·</span> A Historical Atlas</div>
<h1>The <i>{word}</i> Scholars</h1><div class="sub">{esc(sub)} <span class="sep">·</span> {len(sch)} scholars</div></div>
<div class="hr">{ornament_svg(col,46,10)}<div class="num">{num}</div><div class="pl">Plate {num} of III</div></div></header>
<div class="map">{main}{''.join(ins_html)}{leg}</div>
<section class="ix"><div class="ixh"><span>Index of scholars</span><em>in order of death · name and year of death (AH) · place of death or last residence · source</em></div>
<div class="cols">{''.join(rows)}</div>
<div class="gz"><span class="gzh">Gazetteer</span> {gz}</div></section>
<footer><span>{esc(srcnote)} {nsiy} from Siyar · {len(sch)-nsiy} from other named sources{(' ('+str(npar)+' ‡ partly verified)') if npar else ''}{('; † '+str(nun)+' whose named work was not consulted, or for whom no source was consulted') if nun else ''}.</span><span>Relief: AWS Terrain Tiles (SRTM, GMTED, ETOPO1) · Coastlines: Natural Earth · Lambert conformal conic</span></footer>
</div></body></html>'''
    fn=f'{ROOT}/geo/p2/poster_{period}.html'; open(fn,'w').write(htm)
    print(period,len(sch),'forced labels:',forced)
    return fn
if __name__=='__main__':
    for p in sys.argv[1:]: poster(p)
