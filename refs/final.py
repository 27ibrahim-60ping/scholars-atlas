import pickle,json,re,sys
sys.path.insert(0,'.')
R=pickle.load(open('valid.pkl','rb'))
REJ={('tahawi','tarikh_baghdad'),('talamanki','tarikh_baghdad'),('ibn-majah','tarikh_baghdad'),('ajurri','tarikh_baghdad'),('ismaili','tarikh_baghdad'),
('abu-yala','shadharat'),('dhahabi','shadharat'),('bayhaqi','shadharat'),('daraqutni','shadharat'),('ajurri','shadharat'),('yahya-laythi','tabaqat'),
('ibn-mandah','wafayat'),('abd-al-ghani','wafayat'),('humaydi','wafayat'),('abd-al-razzaq','tabaqat'),('humaydi','tabaqat')}
TI_OK={'ibn-musayyib','urwah','kharijah','shabi','mujahid','qasim-ibn-muhammad','abu-ubayd','ibn-main','ibn-abi-asim','khallal','ibn-hibban','ismaili','lalakai','ibn-sukkarah','ibn-al-arabi'}
BI_OK={'ubayd-allah-ibn-abd-allah','nakhai','sulayman-ibn-yasar','ata','zuhri','abu-hanifah','awzai','shafii','ishaq','ibn-abi-asim','marwazi','ajurri','ismaili','ibn-battah','khatib','baghawi','qiwam-al-sunnah','silafi','ibn-qudamah','ibn-salah','ibn-hazm','bayhaqi','qadi-iyad','ibn-al-jawzi'}
NAME_OK={('silafi','bidayah'),('ibn-salah','bidayah'),('ibn-al-jawzi','bidayah'),('ibn-taymiyyah','shadharat'),('hajjawi','shadharat'),('kharijah','tarikh_islam'),('ibn-abi-asim','bidayah')}
out={}
for i,d in R.items():
    for w,(st,e) in d.items():
        if (i,w) in REJ: continue
        if w=='tarikh_islam' and i not in TI_OK: continue
        if w=='bidayah' and i not in BI_OK: continue
        if st=='OK' or (i,w) in NAME_OK: out.setdefault(i,{})[w]=f"{e['vol']}/{e['page']}"
ADD={'qattan':{'tarikh_islam':'13/463','tahdhib':'31/329'},'ibn-madini':{'tarikh_islam':'17/276'},
'ayyub':{'shadharat':'2/135'},'ibn-mahdi':{'shadharat':'2/467'},'sahnun':{'shadharat':'3/182','wafayat':'3/180'},'ibn-waddah':{'shadharat':'3/362'},
'ibn-abi-hatim':{'shadharat':'4/139'},'ibn-taymiyyah':{'shadharat':'8/142','bidayah':'18/295'},'awzai':{'tabaqat':'7/339'},
'shubah':{'tahdhib':'12/479'},'abu-dawud':{'tahdhib':'11/355'},'abu-yala':{'tarikh_baghdad':'3/55'},'tawus':{'wafayat':'2/509'},
'nakhai':{'wafayat':'1/25'},'ishaq':{'wafayat':'1/199'},'ibn-musayyib':{'wafayat':'2/375'},'shabi':{'wafayat':'3/12'},'ubayd-allah-ibn-abd-allah':{'wafayat':'3/115'},
'ibn-al-jawzi':{'wafayat':'3/140'},'urwah':{'wafayat':'3/255'},'qasim-ibn-muhammad':{'wafayat':'4/59'},'abu-ubayd':{'wafayat':'4/60'},'layth':{'wafayat':'4/127','tahdhib':'24/255'},
'ibn-al-arabi':{'wafayat':'4/296'},'ibn-abd-al-barr':{'wafayat':'7/66'},'bukhari':{'wafayat':'4/188'},'ahmad':{'wafayat':'1/63'},'nasai':{'wafayat':'1/77'},'ibn-mubarak':{'wafayat':'3/32'},
'ibn-qayyim':{'bidayah':'18/523'},'dhahabi':{'bidayah':'18/500'},'ibn-abd-al-hadi':{'bidayah':'18/466'},'daraqutni':{'bidayah':'15/459'},'ibn-khuzaymah':{'bidayah':'15/9'},
'mundhiri':{'bidayah':'17/378'},'tabarani':{'bidayah':'15/331'},'tahawi':{'bidayah':'15/71'},'harawi':{'bidayah':'16/112'}}
for i,d in ADD.items():
    for w,v in d.items(): out.setdefault(i,{})[w]=v
json.dump(out,open('xrefs.json','w'),ensure_ascii=False,indent=1)
print(len(out),'scholars',sum(len(v) for v in out.values()),'refs')
for w in ['tabaqat','tahdhib','tarikh_baghdad','wafayat','tarikh_islam','bidayah','shadharat']: print(w,sum(1 for v in out.values() if w in v))
