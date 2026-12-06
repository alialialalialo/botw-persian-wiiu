# v2.1.8: undo the style rewrites of v2.1.7 (keep the ORIGINAL translation) and apply only minimal technical fixes.
# usage: restore_fix.py ORIGINAL_ZIP(v2.1.6 manual) OLD_M OLD_B NEW_M NEW_B     (base = releases/ OLD zips)
import sys,re,struct,zipfile; sys.path.insert(0,'tools')
from botw_min import *
import shape,textfix,bffnt
orig_zip,om,ob,nm,nb=sys.argv[1:6]
def loadmw(z):
    _,fl=sarc_parse(maybe(z.read('BOTW_Persian/content/Pack/Bootup_EUen.pack'))); n0=list(fl)[0]; e,m=sarc_parse(maybe(fl[n0])); return n0,e,m
zm=zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%om); zb=zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%ob)
n0,ee,mw=loadmw(zm); _,_,omw=loadmw(zipfile.ZipFile(orig_zip))
A="/mnt/user-data/attachments/e3988272-a021-590f-b21b-178f594b23ac/"
_,ol=sarc_parse(maybe(open(A+'658d3269-Bootup_EUen.pack','rb').read())); ow=sarc_parse(maybe(list(ol.values())[0]))[1]
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
def setunits(name,repl):
    h,hd,secs=msbt_sections(mw[name]); secs=list(secs); k=[m for m,_ in secs].index(b'TXT2'); u=raw(mw[name])
    for i,b in repl.items(): u[i]=b
    secs[k]=(b'TXT2',build_txt2(u,'>')); mw[name]=build_msbt(hd,secs,'>')
# 1) restore original units (the v2.1.7 rewrites were not confirmed technical defects)
RESTORE={'DemoMsg/Demo105_0.msbt':[1,4,8],'DemoMsg/Demo132_0.msbt':[0],'EventFlowMsg/StolenBook.msbt':[16],'EventFlowMsg/Npc_Kakariko002.msbt':[8]}
for name,idx in RESTORE.items(): setunits(name,{i:raw(omw[name])[i] for i in idx})
# 2) Kakariko002 #8: the quote uses ASCII " (also English) while the rest of the text uses guillemets: line end = opening (», visual right), next line start = closing («)
u=raw(mw['EventFlowMsg/Npc_Kakariko002.msbt'])[8]; its=list(textfix.items_of(u))
q=[k for k,it in enumerate(its) if it==('c',0x22)]; assert len(q)==2,q
its[q[0]]=('c',0xbb); its[q[1]]=('c',0xab)
new=b''.join(textfix.pk(it) for it in its); assert len(new)==len(u); setunits('EventFlowMsg/Npc_Kakariko002.msbt',{8:new})
# 3) Hateno031 #66: three quote marks (one extra) and the verb missing -> same words, add «ختم بشه», one quote pair
_,Fl=sarc_parse(maybe(zm.read('BOTW_Persian/content/Font/Font_EU.sbfarc'))); Fn=bffnt.parse(Fl['Normal_00.bffnt']); G=bffnt.glyphs(Fn); C=bffnt.codes(Fn)
def wfn(c):
    if c==0: return 0
    g=C.get(c); return G[g][2] if g is not None and g in G else 20
en=raw(ow['EventFlowMsg/Npc_HatenoVillage031.msbt'])[66]; eit=textfix.items_of(en)
mx=cur=0
for it in eit:
    if it[0]=='c':
        if it[1]==10: mx=max(mx,cur); cur=0
        elif it[1]: cur+=wfn(it[1])
mx=max(mx,cur); limit=int(mx*1.08)
tag=[it for it in eit if it[0]!='c'][-1]; assert (tag[1],tag[2])==(1,4)
_g=shape.glyph; CHE={'iso':0xfb7a,'fin':0xfb7b,'ini':0xfb7c,'med':0xfb7d}
shape.glyph=lambda c,form: [CHE[form]] if c==0x686 else _g(c,form)   # synthesized che forms
txt='رئیس، بولسون، قانون استخدام سخت‌گیرانه‌ای داره: اسم باید به «سون» ختم بشه. هیچ استثنایی هم نداره.'
items=[('c',c) for c in shape.reshape([ord(ch) for ch in txt])]+[tag]+[('c',0)]*(1 if eit[-1]==('c',0) else 0)
miss=[hex(c[1]) for c in items if c[0]=='c' and c[1]>=32 and c[1] not in C]
assert not miss,miss
unit=b''.join(textfix.pk(it) for it in items)
setunits('EventFlowMsg/Npc_HatenoVillage031.msbt',{66:textfix.reorder_unit(unit,limit,wfn)})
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
