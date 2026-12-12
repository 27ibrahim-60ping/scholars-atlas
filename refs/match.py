import re,pickle,json,sys,bisect
sys.path.insert(0,'.')
from arnum import years_in,norm
IDX=pickle.load(open('index.pkl','rb'))
S=json.load(open('/home/claude/scholars-atlas/scholars.json'))
def N(s):
    s=norm(s); s=re.sub('[أإآٱ]','ا',s); s=s.replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.sub(r'\s+',' ',s)
COMP_WORDS={'عبد','أبو','ابو','أبي','ابي','أم'}
def key(ar):
    ar=re.sub(r'\(.*?\)','',ar); t=N(ar).split()
    # take components: name bin name bin name (handle compound عبد X / أبو X)
    out=[];comp=0;i=0
    while i<len(t) and comp<3:
        w=t[i]
        if w in ('بن','ابن'):
            out.append('بن'); i+=1; continue
        if (w in ('عبد','ابو','ابي') or (i+1<len(t) and t[i+1]=='الله')) and i+1<len(t):
            out.append(w+' '+t[i+1]); i+=2
        else: out.append(w); i+=1
        comp+=1
        if i<len(t) and t[i] not in ('بن','ابن'): break
    k=' '.join(out)
    key.parts=out
    return k
def kre(k):
    return re.compile(re.escape(k).replace('بن','ا?بن'))
extra={'ibn-majah':['محمد بن يزيد بن ماجه'],'ishaq':['اسحاق بن ابراهيم بن مخلد','اسحاق بن راهويه'],'sahnun':['سحنون'],'ibn-madini':['علي بن عبد الله بن جعفر'],
 'hasan-basri':['الحسن بن ابي الحسن'],'ata':['عطاء بن ابي رباح'],'ayyub':['ايوب بن ابي تميمه'],'abu-hanifah':['النعمان بن ثابت'],'shafii':['محمد بن ادريس بن العباس'],
 'qurtubi':['محمد بن احمد بن ابي بكر بن فرح'],'abd-al-qadir':['عبد القادر بن ابي صالح'],'ibn-al-jawzi':['عبد الرحمن بن علي بن محمد بن علي'],'abu-yala':['محمد بن الحسين بن محمد بن خلف'],
 'nawawi':['يحيي بن شرف'],'mizzi':['يوسف بن عبد الرحمن بن يوسف'],'ibn-salah':['عثمان بن عبد الرحمن بن عثمان'],'tirmidhi':['محمد بن عيسي بن سوره'],
 'hajjawi':['موسي بن احمد بن موسي','الحجاوي'],'qadi-iyad':['عياض بن موسي'],'suyuti':['عبد الرحمن بن ابي بكر بن محمد'],'ibn-hajar':['احمد بن علي بن محمد بن محمد بن علي'],
 'ibn-kathir':['اسماعيل بن عمر بن كثير'],'ibn-rajab':['عبد الرحمن بن احمد بن رجب'],'dhahabi':['محمد بن احمد بن عثمان بن قايماز'],'ibn-qayyim':['محمد بن ابي بكر بن ايوب'],
 'ibn-taymiyyah':['احمد بن عبد الحليم بن عبد السلام'],'majd-ibn-taymiyyah':['عبد السلام بن عبد الله بن الخضر'],'ibn-muflih':['محمد بن مفلح'],'shatibi':['ابراهيم بن موسي بن محمد اللخمي']}
if __name__=='__main__':
    res={}
    for s in S:
        ah=s['death']['ah']
        if ah is None or ah>1000: continue
        keys=[key(s['name']['arabic'])]+[N(x) for x in extra.get(s['id'],[])]
        regs=[kre(k) for k in keys if len(k.split())>=2]
        cand=[]
        for w,ents in IDX.items():
            if w=='tarikh_islam': continue
            for e in ents:
                hn=N(e['head']+' '+e['text'][:350])
                if any(r.search(hn) for r in regs):
                    ys=e['years']; ok=None
                    if w in ('bidayah','shadharat') and e['sec']: ok=abs(e['sec']-ah)<=1
                    else: ok=any(abs(y-ah)<=1 for y in ys)
                    cand.append((w,ok,e['vol'],e['page'],e['head'][:90],e.get('sec'),sorted(y for y in ys if abs(y-ah)<=15)))
        res[s['id']]=dict(ah=ah,keys=keys,cand=cand)
    pickle.dump(res,open('cand.pkl','wb'))
    for i,r in res.items():
        good=[c for c in r['cand'] if c[1]]
        by={}
        for c in good: by.setdefault(c[0],[]).append(c)
        print(i,r['ah'],'|',{w:len(v) for w,v in by.items()},'| keys',r['keys'][:2])
    
