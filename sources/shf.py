import re,html,sys,os,time,subprocess
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
D='/workspace/scholars-atlas/sources/sh/'
os.makedirs(D,exist_ok=True)
def get(book,i):
    f=D+'%s_%s.html'%(book,i)
    if not (os.path.exists(f) and os.path.getsize(f)>5000):
        subprocess.run(['curl','-sL','-m','20','-A',UA,'-o',f,'https://shamela.ws/book/%s/%s'%(book,i)]); time.sleep(0.25)
    t=open(f,encoding='utf8',errors='ignore').read(); a=t.find('class="nass"')
    if a<0: return None,''
    m=re.search(r'data-page-num="(\d+)"',t[a:a+200]); 
    b=t.find('<div class="text-center',a); seg=t[a:b if b>0 else a+40000]
    seg=re.sub(r'</p>','\n',seg); tx=re.sub(r'[ \t]+',' ',html.unescape(re.sub(r'<[^>]+>','',seg)))
    tx=tx.split('>',1)[1] if '>' in tx[:80] else tx
    k=tx.find('تحميل الصفحة التالية')
    if k>0: tx=tx[:k]
    return (m.group(1) if m else None), tx
if __name__=='__main__':
    book=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); out=sys.argv[4]
    with open(out,'w') as fo:
        for i in range(a,b+1):
            p,t=get(book,i); fo.write('\n=====PAGE %s (id %d)=====\n%s'%(p,i,t))
