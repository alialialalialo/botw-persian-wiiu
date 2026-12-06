# Rebuild fonts only, reusing text from the released v2.1.2 Bootup pack. usage: build_font_only.py VERSION_MANUAL VERSION_BCML
import sys,os,shutil,collections,zipfile; sys.path.insert(0,'tools')
from botw_min import *
import bffnt,swfont,fontbuild,rstb,textfix,che_synth
A="/mnt/user-data/attachments/e3988272-a021-590f-b21b-178f594b23ac/"
SW=os.environ['SWFONT']
vm,vb=sys.argv[1],sys.argv[2]
z=zipfile.ZipFile('releases/BOTW_Persian_v2.1.7.zip'); outer=z.read('BOTW_Persian/content/Pack/Bootup_EUen.pack')
_,fl=sarc_parse(maybe(outer)); n0=list(fl)[0]; _,mw=sarc_parse(maybe(fl[n0]))
used=collections.Counter()
for n,d in mw.items():
    for u in txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>'):
        for it in textfix.items_of(u):
            if it[0]=='c': used[it[1]]+=1
e,wl=sarc_parse(maybe(open(A+"6fa730f3-Font_EU.sbfarc",'rb').read()))
e2,sl=sarc_parse(maybe(open(SW,'rb').read()))
files=dict(wl)
_n=swfont.parse(sl['Normal_00.bffnt']); che_synth.NORMAL=(_n,swfont.sheets(sl['Normal_00.bffnt'],_n),swfont.glyphs(_n),swfont.codes(_n))
for n,r in [('Normal',39/105),('NormalS',30/105),('Caption',22/49),('Special',71/52)]:
    nd,i=fontbuild.build(wl[n+'_00.bffnt'],sl[n+'_00.bffnt'],used,r,n)
    open('work/%s_new.bffnt'%n,'wb').write(nd); files[n+'_00.bffnt']=nd
fraw=sarc_build(files,'>',8192); fsb=yaz0_comp(fraw); assert maybe(fsb)==fraw
base=maybe(open(A+"459a7954-ResourceSizeTable.product.srsizetable",'rb').read())
b2=rstb.setv(base,'Font/Font_EU.bfarc',9191776+(len(fraw)-9183576)+0x10000)
b2=rstb.setv(b2,"Message/Msg_EUen.product.sarc",rstb.get(b2,"Message/Msg_EUen.product.sarc")+0x20000)
rs=yaz0_comp(b2)
os.makedirs('releases',exist_ok=True)
rules=z.read('BOTW_Persian/rules.txt').decode().replace('v2.1.7','v'+vm)
with zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%vm,'w',zipfile.ZIP_DEFLATED) as o:
    o.writestr('BOTW_Persian/rules.txt',rules); o.writestr('BOTW_Persian/CREDITS.txt',open('CREDITS.txt','rb').read())
    o.writestr('BOTW_Persian/content/Font/Font_EU.sbfarc',fsb)
    o.writestr('BOTW_Persian/content/Pack/Bootup_EUen.pack',outer)
    o.writestr('BOTW_Persian/content/System/Resource/ResourceSizeTable.product.srsizetable',rs)
zb=zipfile.ZipFile('releases/BOTW_Persian_BCML_v2.2.5.zip'); br=zb.read('rules.txt').decode().replace('2.2.5',vb)
with zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%vb,'w',zipfile.ZIP_DEFLATED) as o:
    o.writestr('rules.txt',br); o.writestr('CREDITS.txt',open('CREDITS.txt','rb').read()); o.writestr('content/Font/Font_EU.sbfarc',fsb); o.writestr('content/Pack/Bootup_EUen.pack',zb.read('content/Pack/Bootup_EUen.pack'))
print('ok',len(fsb))
