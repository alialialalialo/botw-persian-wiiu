# Patch units of the released text pack and rebuild both zips (text + RSTB). usage: patch_release.py OLD_MANUAL_VER OLD_BCML_VER NEW_MANUAL_VER NEW_BCML_VER
import sys,os,re,struct,zipfile,collections; sys.path.insert(0,'tools')
from botw_min import *
import shape,textfix,bffnt,rstb
A="/mnt/user-data/attachments/e3988272-a021-590f-b21b-178f594b23ac/"
om,ob,nm,nb=sys.argv[1:5]
zm=zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%om); zb=zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%ob)
pre='BOTW_Persian/'
outer=zm.read(pre+'content/Pack/Bootup_EUen.pack'); _,fl=sarc_parse(maybe(outer)); n0=list(fl)[0]
ee,mw=sarc_parse(maybe(fl[n0]))
_,ol=sarc_parse(maybe(open(A+'658d3269-Bootup_EUen.pack','rb').read())); _,ow=sarc_parse(maybe(list(ol.values())[0]))
fsb=zm.read(pre+'content/Font/Font_EU.sbfarc'); Fe,Fl=sarc_parse(maybe(fsb)); Fn=bffnt.parse(Fl['Normal_00.bffnt']); cmap=bffnt.codes(Fn)
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
def visual(logical):
    sh=shape.reshape([ord(c) for c in logical]); miss=[hex(c) for c in sh if c not in cmap]; assert not miss,miss
    return b''.join(struct.pack('>H',c) for c in reversed(sh))+b'\0\0'
def setunits(name,repl):
    h,hd,secs=msbt_sections(mw[name]); secs=[(m,b) for m,b in secs]
    k=[m for m,_ in secs].index(b'TXT2'); u=raw(mw[name])
    for i,b in repl.items(): u[i]=b
    secs[k]=(b'TXT2',build_txt2(u,'>')); mw[name]=build_msbt(hd,secs,'>')
# 1) untranslated region name
cur=raw(mw['StaticMsg/LocationMarker.msbt'])[169]
if cur.startswith(b'\x00C'): setunits('StaticMsg/LocationMarker.msbt',{169:visual('هایرول مرکزی')})
# 2) Japanese dev leftovers: restore the original (unreversed) bytes
J=re.compile('[぀-ヾ一-鿿]'); n=0
for name in list(mw):
    a=raw(mw[name]); b=raw(ow[name]); rep={}
    for i,(x,y) in enumerate(zip(a,b)):
        t=''.join(chr(it[1]) for it in textfix.items_of(y) if it[0]=='c' and it[1]>=32)
        tx=''.join(chr(it[1]) for it in textfix.items_of(x) if it[0]=='c' and it[1]>=32)
        if J.search(t.replace('・','')) and J.search(tx.replace('・','')) and x!=y: rep[i]=y
    if rep: setunits(name,rep); n+=len(rep)
print('restored japanese units',n)
inner=yaz0_comp(sarc_build(mw,ee,4)); newouter=sarc_build({n0:inner},'>',128)
# RSTB: Msg size unchanged class; recompute only if text grew a lot (kept same +0x20000 margin)
C=open('CREDITS.txt','rb').read()
def rules(t,o,nw): return t.replace(o,nw)
with zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%nm,'w',zipfile.ZIP_DEFLATED) as o:
    for i in zm.infolist():
        if i.is_dir(): continue
        d=zm.read(i.filename)
        if i.filename.endswith('Bootup_EUen.pack'): d=newouter
        if i.filename.endswith('rules.txt'): d=d.decode().replace('v'+om,'v'+nm).encode()
        o.writestr(i.filename,d)
with zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%nb,'w',zipfile.ZIP_DEFLATED) as o:
    for i in zb.infolist():
        if i.is_dir(): continue
        d=zb.read(i.filename)
        if i.filename.endswith('Bootup_EUen.pack'): d=newouter
        if i.filename.endswith('rules.txt'): d=d.decode().replace(ob,nb).encode()
        o.writestr(i.filename,d)
print('ok',len(newouter))
