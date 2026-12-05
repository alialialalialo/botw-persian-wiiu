# One-time fix (v2.1.6): reverse Persian digit runs back to LTR, un-flip parentheses on lines, Cyrillic m -> Persian meter sign.
# usage: fix_digits_parens.py OLD_MANUAL OLD_BCML NEW_MANUAL NEW_BCML  (NOT idempotent: run once per release; audit_release.py checks the result)
import sys,re,struct,zipfile; sys.path.insert(0,'tools')
from botw_min import *
import textfix,bffnt
om,ob,nm,nb=sys.argv[1:5]
zm=zipfile.ZipFile('releases/BOTW_Persian_v%s.zip'%om); zb=zipfile.ZipFile('releases/BOTW_Persian_BCML_v%s.zip'%ob); pre='BOTW_Persian/'
outer=zm.read(pre+'content/Pack/Bootup_EUen.pack'); _,fl=sarc_parse(maybe(outer)); n0=list(fl)[0]; ee,mw=sarc_parse(maybe(fl[n0]))
Fe,Fl=sarc_parse(maybe(zm.read(pre+'content/Font/Font_EU.sbfarc'))); cmap=bffnt.codes(bffnt.parse(Fl['Normal_00.bffnt']))
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
DIG=set(map(ord,'۰۱۲۳۴۵۶۷۸۹')); SEP={0x66c,0x66b}; MUL=0xd7
def fix_digits(items):
    n=0; i=0; L=len(items)
    def ok(k): return items[k][0]=='c' and (items[k][1] in DIG or items[k][1] in SEP or items[k][1]==MUL)
    while i<L:
        if ok(i):
            j=i
            while j<L and ok(j): j+=1
            run=[items[k][1] for k in range(i,j)]
            # trim separators/× at the ends unless × (kept), strip leading/trailing separators
            if any(c in DIG for c in run) and len(run)>=2 and run!=run[::-1]:
                for k,c in zip(range(i,j),run[::-1]): items[k]=('c',c)
                n+=1
            i=j
        else: i+=1
    return n
def fix_parens(items):
    # per line: if first paren is ')' and counts equal -> swap all (this is the mirrored-bracket bug)
    lines=[[]]
    for k,it in enumerate(items):
        if it[0]=='c' and it[1]==10: lines.append([])
        else: lines[-1].append(k)
    n=0
    for ks in lines:
        ps=[k for k in ks if items[k][0]=='c' and items[k][1] in (0x28,0x29)]
        if len(ps)>=2 and items[ps[0]][1]==0x29 and sum(items[k][1]==0x28 for k in ps)==sum(items[k][1]==0x29 for k in ps):
            for k in ps: items[k]=('c',0x28 if items[k][1]==0x29 else 0x29)
            n+=1
    return n
def setunits(name,repl):
    h,hd,secs=msbt_sections(mw[name]); secs=list(secs); k=[m for m,_ in secs].index(b'TXT2'); u=raw(mw[name])
    for i,b in repl.items(): u[i]=b
    secs[k]=(b'TXT2',build_txt2(u,'>')); mw[name]=build_msbt(hd,secs,'>')
stats=[0,0,0]
for name in list(mw):
    rep={}
    for i,u in enumerate(raw(mw[name])):
        its=list(textfix.items_of(u)); a=fix_digits(its); b=fix_parens(its); c=0
        for k,it in enumerate(its):
            if it==('c',0x43c): assert 0xfee1 in cmap; its[k]=('c',0xfee1); c+=1
        if a or b or c:
            new=b''.join(textfix.pk(it) for it in its)
            assert len(new)==len(u); rep[i]=new; stats[0]+=a; stats[1]+=b; stats[2]+=c
    if rep: setunits(name,rep)
print('digit runs reversed, paren lines swapped, cyrillic fixed:',stats)
inner=yaz0_comp(sarc_build(mw,ee,4)); newouter=sarc_build({n0:inner},'>',128)
for zi,dst,o,n,isb in [(zm,'releases/BOTW_Persian_v%s.zip'%nm,om,nm,False),(zb,'releases/BOTW_Persian_BCML_v%s.zip'%nb,ob,nb,True)]:
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as out:
        for i in zi.infolist():
            if i.is_dir(): continue
            d=zi.read(i.filename)
            if i.filename.endswith('Bootup_EUen.pack'): d=newouter
            if i.filename.endswith('rules.txt'): d=d.decode().replace(o if not isb else ob, n if not isb else nb).encode()
            out.writestr(i.filename,d)
print('ok')
