# Rewrite specific units from LOGICAL Persian templates, reusing the English unit's tags. usage: rewrite_units.py OLD_M OLD_B NEW_M NEW_B
# Template syntax: ⟦k⟧ = k-th tag of the English unit (all functional tags must appear, in order; color tags (0,3)/(0,2) may be omitted), '_' = ZWNJ, \n = line break.
# Newline before every timing group that has no page-break (5,x) tag avoids a sentence being split across one visual line (segments display left-to-right).
import sys,re,struct,zipfile; sys.path.insert(0,'tools')
from botw_min import *
import shape,textfix,bffnt
A="/mnt/user-data/attachments/e3988272-a021-590f-b21b-178f594b23ac/"
om,ob,nm,nb=sys.argv[1:5]
SPECS=eval(open('work/rewrite_specs.py',encoding='utf-8').read())
zm=zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%om); zb=zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%ob); pre='BOTW_Persian/'
outer=zm.read(pre+'content/Pack/Bootup_EUen.pack'); _,fl=sarc_parse(maybe(outer)); n0=list(fl)[0]; ee,mw=sarc_parse(maybe(fl[n0]))
_,ol=sarc_parse(maybe(open(A+'658d3269-Bootup_EUen.pack','rb').read())); ow=sarc_parse(maybe(list(ol.values())[0]))[1]
_,Fl=sarc_parse(maybe(zm.read(pre+'content/Font/Font_EU.sbfarc'))); Fn=bffnt.parse(Fl['Normal_00.bffnt']); G=bffnt.glyphs(Fn); C=bffnt.codes(Fn)
def wfn(c):
    if c==0: return 0
    g=C.get(c); return G[g][2] if g is not None and g in G else 20
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
def en_limit(u):
    mx=cur=0; nl=0
    for it in textfix.items_of(u):
        if it[0]=='c':
            if it[1]==10: nl+=1; mx=max(mx,cur); cur=0
            elif it[1]: cur+=wfn(it[1])
    mx=max(mx,cur); return int(mx*1.08) if mx>0 and nl>0 else None
COSM={(0,3),(0,2)}
# چ: use the synthesized forms FB7A-D (iso, final, initial, medial) instead of raw U+0686
_g=shape.glyph
CHE={'iso':0xfb7a,'fin':0xfb7b,'ini':0xfb7c,'med':0xfb7d}
shape.glyph=lambda c,form: [CHE[form]] if c==0x686 else _g(c,form)
def build(name,i,tpl):
    en=raw(ow[name])[i]; eit=textfix.items_of(en); tags=[it for it in eit if it[0]!='c']
    tpl=tpl.replace('_','‌'); parts=re.split(r'(⟦\d+⟧)',tpl); items=[]; used=[]
    for p in parts:
        m=re.fullmatch(r'⟦(\d+)⟧',p)
        if m: items.append(tags[int(m.group(1))]); used.append(int(m.group(1)))
        else:
            for seg in re.split(r'(\n)',p):
                if seg=='\n': items.append(('c',10))
                elif seg: items+=[('c',c) for c in shape.reshape([ord(ch) for ch in seg])]
    need=[k for k,t in enumerate(tags) if (t[1],t[2]) not in COSM]
    assert [k for k in used if (tags[k][1],tags[k][2]) not in COSM]==need,(name,i,'functional tags mismatch',need,used)
    assert used==sorted(used),(name,i,'tag order')
    if eit and eit[-1]==('c',0): items.append(('c',0))
    unit=b''.join(textfix.pk(it) for it in items)
    miss=[hex(c[1]) for c in items if c[0]=='c' and c[1]>=32 and c[1] not in C]; assert not miss,(name,i,miss)
    return textfix.reorder_unit(unit,en_limit(en),wfn)
def setunits(name,repl):
    h,hd,secs=msbt_sections(mw[name]); secs=list(secs); k=[m for m,_ in secs].index(b'TXT2'); u=raw(mw[name])
    for i,b in repl.items(): u[i]=b
    secs[k]=(b'TXT2',build_txt2(u,'>')); mw[name]=build_msbt(hd,secs,'>')
by={}
for (name,i),tpl in SPECS.items(): by.setdefault(name,{})[i]=build(name,i,tpl)
for name,r in by.items(): setunits(name,r)
print('rewrote',sum(len(r) for r in by.values()),'units')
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
