# v2.1.9: Npc_Goron030 #10 «متروكهست» -> «متروكه‌ست» (ZWNJ between ه and س; ه becomes final form, س initial form). Only this unit changes.
# usage: fix_goron030.py OLD_M OLD_B NEW_M NEW_B
import sys,zipfile; sys.path.insert(0,'tools')
from botw_min import *
import textfix
om,ob,nm,nb=sys.argv[1:5]
zm=zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%om); zb=zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%ob)
_,fl=sarc_parse(maybe(zm.read('BOTW_Persian/content/Pack/Bootup_EUen.pack'))); n0=list(fl)[0]; ee,mw=sarc_parse(maybe(fl[n0]))
name='EventFlowMsg/Npc_Goron030.msbt'
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
u=raw(mw[name]); its=list(textfix.items_of(u[10]))
cs=[it[1] if it[0]=='c' else None for it in its]
hits=[k for k in range(len(cs)-3) if cs[k:k+4]==[0xfe96,0xfeb4,0xfeec,0xfedb]]   # visual: ت(fin) س(med) ه(med) ک(ini)
assert len(hits)==1,hits
k=hits[0]; its[k+1]=('c',0xfeb3); its[k+2]=('c',0xfeea); its.insert(k+2,('c',0x200c))
u[10]=b''.join(textfix.pk(it) for it in its)
h,hd,secs=msbt_sections(mw[name]); secs=list(secs); j=[m for m,_ in secs].index(b'TXT2'); secs[j]=(b'TXT2',build_txt2(u,'>')); mw[name]=build_msbt(hd,secs,'>')
inner=yaz0_comp(sarc_build(mw,ee,4)); newouter=sarc_build({n0:inner},'>',128)
for zi,dst,o,n,isb in [(zm,'releases/BOTW_Persian_v%s.zip'%nm,om,nm,False),(zb,'releases/BOTW_Persian_BCML_v%s.zip'%nb,ob,nb,True)]:
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as out:
        for i in zi.infolist():
            if i.is_dir(): continue
            d=zi.read(i.filename)
            if i.filename.endswith('Bootup_EUen.pack'): d=newouter
            if i.filename.endswith('rules.txt'): d=d.decode().replace(ob if isb else o, nb if isb else n).encode()
            out.writestr(i.filename,d)
print('ok')
