import re,json,pickle,sys
sys.path.insert(0,'.')
from locate import Work,rx
from match import N,extra
from arnum import years_in
w=sys.argv[1]
S=json.load(open('/home/claude/scholars-atlas/scholars.json'))
R=pickle.load(open('valid.pkl','rb'))
LIM={'tabaqat':240,'tahdhib':330,'tarikh_baghdad':463,'wafayat':681,'tarikh_islam':700,'bidayah':767,'shadharat':1000}
EX={'awzai':['عبد الرحمن بن عمرو'],'layth':['الليث بن سعد'],'shubah':['شعبة بن الحجاج'],'abu-dawud':['سليمان بن الأشعث'],'tirmidhi':['محمد بن عيسى بن سورة'],
'ibn-abi-hatim':['عبد الرحمن بن محمد بن إدريس','عبد الرحمن بن أبي حاتم'],'nasai':['أحمد بن شعيب'],'tabari':['محمد بن جرير'],'ahmad':['أحمد بن محمد بن حنبل','أحمد بن حنبل'],
'bukhari':['محمد بن إسماعيل بن إبراهيم'],'muslim':['مسلم بن الحجاج'],'malik':['مالك بن أنس'],'thawri':['سفيان بن سعيد'],'shafii':['محمد بن إدريس بن العباس'],
'daraqutni':['علي بن عمر بن أحمد بن مهدي'],'ibn-hibban':['محمد بن حبان'],'tabarani':['سليمان بن أحمد بن أيوب'],'ibn-khuzaymah':['محمد بن إسحاق بن خزيمة'],
'abu-zurah':['عبيد الله بن عبد الكريم'],'abu-hatim':['محمد بن إدريس بن المنذر'],'darimi':['عبد الله بن عبد الرحمن بن الفضل'],'ibn-mahdi':['عبد الرحمن بن مهدي'],
'waki':['وكيع بن الجراح'],'qattan':['يحيى بن سعيد بن فروخ','يحيى بن سعيد القطان'],'ibn-mubarak':['عبد الله بن المبارك بن واضح','عبد الله بن المبارك'],'hasan-basri':['الحسن بن أبي الحسن'],
'ibn-taymiyyah':['أحمد بن عبد الحليم'],'ibn-qayyim':['محمد بن أبي بكر بن أيوب'],'dhahabi':['محمد بن أحمد بن عثمان بن قايماز','محمد بن أحمد بن عثمان'],'mizzi':['يوسف بن عبد الرحمن بن يوسف'],
'ibn-salah':['عثمان بن عبد الرحمن بن عثمان'],'nawawi':['يحيى بن شرف'],'ibn-qudamah':['عبد الله بن أحمد بن محمد بن قدامة'],'abd-al-ghani':['عبد الغني بن عبد الواحد'],
'diya':['محمد بن عبد الواحد بن أحمد'],'silafi':['أحمد بن محمد بن أحمد بن محمد بن إبراهيم','أبو طاهر السلفي'],'ibn-abd-al-barr':['يوسف بن عبد الله بن محمد بن عبد البر'],
'ibn-hazm':['علي بن أحمد بن سعيد بن حزم'],'khatib':['أحمد بن علي بن ثابت'],'bayhaqi':['أحمد بن الحسين بن علي'],'baghawi':['الحسين بن مسعود'],'qadi-iyad':['عياض بن موسى'],
'ibn-al-jawzi':['عبد الرحمن بن علي بن محمد'],'abu-yala':['محمد بن الحسين بن محمد بن خلف'],'ibn-rajab':['عبد الرحمن بن أحمد بن رجب'],'abd-al-qadir':['عبد القادر بن أبي صالح'],
'ajurri':['محمد بن الحسين بن عبد الله'],'majd-ibn-taymiyyah':['عبد السلام بن عبد الله بن الخضر'],'zuhri':['محمد بن مسلم بن عبيد الله'],'shatibi':['إبراهيم بن موسى'],
'ibn-musayyib':['سعيد بن المسيب'],'urwah':['عروة بن الزبير'],'nakhai':['إبراهيم بن يزيد'],'ayyub':['أيوب بن أبي تميمة','أيوب السختياني'],'hammad-zayd':['حماد بن زيد'],'hammad-salamah':['حماد بن سلمة'],
'ibn-sukkarah':['الحسين بن محمد بن فيره','الحسين بن محمد بن فيرة'],'ibn-al-arabi':['محمد بن عبد الله بن محمد بن عبد الله بن أحمد','أبو بكر بن العربي'],'sahnun':['عبد السلام بن سعيد','سحنون'],
'abu-ubayd':['القاسم بن سلام'],'ibn-main':['يحيى بن معين'],'ibn-madini':['علي بن عبد الله بن جعفر'],'ishaq':['إسحاق بن إبراهيم بن مخلد','إسحاق بن راهويه'],'ibn-abi-shaybah':['عبد الله بن محمد بن إبراهيم','أبو بكر بن أبي شيبة'],
'humaydi':['عبد الله بن الزبير بن عيسى','الحميدي'],'abd-al-razzaq':['عبد الرزاق بن همام'],'mundhiri':['عبد العظيم بن عبد القوي'],'harawi':['عبد الله بن محمد بن علي بن محمد','أبو إسماعيل الأنصاري'],
'ibn-qutaybah':['عبد الله بن مسلم بن قتيبة'],'ibn-battah':['عبيد الله بن محمد بن محمد بن حمدان','ابن بطة'],'lalakai':['هبة الله بن الحسن'],'sabuni':['إسماعيل بن عبد الرحمن بن أحمد'],
'ibn-mandah':['محمد بن إسحاق بن محمد بن يحيى'],'abd-al-rahman-ibn-mandah':['عبد الرحمن بن محمد بن إسحاق'],'ibn-abi-asim':['أحمد بن عمرو بن أبي عاصم'],'marwazi':['محمد بن نصر'],
'tahawi':['أحمد بن محمد بن سلامة'],'barbahari':['الحسن بن علي بن خلف','البربهاري'],'khallal':['أحمد بن محمد بن هارون'],'ibn-al-mundhir':['محمد بن إبراهيم بن المنذر'],'uthman-darimi':['عثمان بن سعيد بن خالد','عثمان بن سعيد الدارمي'],
'qurtubi':['محمد بن أحمد بن أبي بكر بن فرح'],'ibn-abd-al-hadi':['محمد بن أحمد بن عبد الهادي'],'ibn-muflih':['محمد بن مفلح'],'ibn-kathir':['إسماعيل بن عمر بن كثير'],'tawus':['طاووس بن كيسان','طاوس بن كيسان'],
'mujahid':['مجاهد بن جبر'],'shabi':['عامر بن شراحيل'],'ata':['عطاء بن أبي رباح'],'kharijah':['خارجة بن زيد'],'qasim-ibn-muhammad':['القاسم بن محمد بن أبي بكر'],'sulayman-ibn-yasar':['سليمان بن يسار'],
'ubayd-allah-ibn-abd-allah':['عبيد الله بن عبد الله بن عتبة'],'abu-bakr-ibn-abd-al-rahman':['أبو بكر بن عبد الرحمن بن الحارث'],'ibn-sirin':['محمد بن سيرين'],'abu-hanifah':['النعمان بن ثابت'],
'ibn-uyaynah':['سفيان بن عيينة'],'yahya-laythi':['يحيى بن يحيى بن كثير'],'baqi':['بقي بن مخلد'],'ibn-majah':['محمد بن يزيد بن ماجه','ابن ماجه'],'qiwam-al-sunnah':['إسماعيل بن محمد بن الفضل'],
'ibn-bashkuwal':['خلف بن عبد الملك بن مسعود'],'jayyani':['الحسين بن محمد بن أحمد الغساني'],'abd-al-haqq':['عبد الحق بن عبد الرحمن'],'talamanki':['أحمد بن محمد بن عبد الله بن أبي عيسى','أبو عمر الطلمنكي'],
'ibn-faradi':['عبد الله بن محمد بن يوسف'],'dani':['عثمان بن سعيد بن عثمان','أبو عمرو الداني'],'abu-nasr-sijzi':['عبيد الله بن سعيد بن حاتم'],'asili':['عبد الله بن إبراهيم بن محمد','الأصيلي'],
'qayrawani':['عبد الله بن أبي زيد','ابن أبي زيد'],'ibn-abi-zamanin':['محمد بن عبد الله بن عيسى'],'qasim-asbagh':['قاسم بن أصبغ'],'ibn-ayman':['محمد بن عبد الملك بن أيمن'],
'ibn-jabbab':['أحمد بن خالد بن يزيد','أحمد بن خالد'],'ibn-waddah':['محمد بن وضاح'],'khushani':['محمد بن عبد السلام بن ثعلبة','محمد بن عبد السلام الخشني'],'ismaili':['أحمد بن إبراهيم بن إسماعيل'],
'ibn-hajar':['أحمد بن علي بن محمد'],'suyuti':['عبد الرحمن بن أبي بكر بن محمد'],'hajjawi':['موسى بن أحمد بن موسى'],}
W=Work(w)
heads=[m.start() for m in re.finditer(r'^###(?! *\$\$)' if w in ('tabaqat','tahdhib','tarikh_baghdad','wafayat','shadharat') else r'^#',W.t,re.M)]
import bisect
out={}
for s in S:
    i=s['id']; ah=s['death']['ah']
    if not ah or ah>LIM[w] or R.get(i,{}).get(w,('X',))[0]=='OK': continue
    keys=[N(x) for x in EX.get(i,[])+extra.get(i,[])]
    if not keys: continue
    hit=None
    for k in keys:
        r=rx(k)
        for m in r.finditer(W.t):
            ls=heads[bisect.bisect_right(heads,m.start())-1]
            pre=W.t[ls:m.start()]
            pre2=re.sub(r'PageV\d+P\d+|ms\d+|~~|#+|\$|\|+|AUT|BIO_MAN|\(\d+\)|\[\d+\]|\d+\s*-|[\s:،,.\-]+',' ',pre).split()
            yearwork=w in('bidayah','shadharat','tarikh_islam')
            if len(pre2)>(14 if yearwork else 6): continue
            sec=W.sec(m.start())
            seg=W.t[m.start():m.start()+(300000 if w in('tahdhib','tarikh_baghdad','tabaqat','wafayat') else 9000)]
            a,b=W.span(m.start()); seg=seg[:max(200,b-m.start())] if b>m.start() else seg
            ys=years_in(seg)
            ok=(sec is not None and abs(sec-ah)<=1) or any(abs(y-ah)<=1 or (y<100 and abs(y-ah%100)<=1) for y in ys)
            if ok:
                hit=(W.page(m.start()),re.sub(r'\s+',' ',W.t[ls:m.start()+90]).replace('\n',' '),sec); break
        if hit: break
    if hit:
        out[i]=hit; print(f"{i[:22]:22}|{ah}|{hit[0][0]}/{hit[0][1]}|sec={hit[2]}|{hit[1][-120:]}")
pickle.dump(out,open(f'p2_{w}.pkl','wb'))
print('found',len(out))
