# Audit a released manual zip against the vanilla Bootup pack. usage: audit_release.py releases/BOTW_Persian_vX.zip
import sys,re,zipfile,collections; sys.path.insert(0,'tools')
from botw_min import *
import textfix,bffnt
A="/mnt/user-data/attachments/e3988272-a021-590f-b21b-178f594b23ac/"
z=zipfile.ZipFile(sys.argv[1]); pre='BOTW_Persian/'
_,fl=sarc_parse(maybe(z.read(pre+'content/Pack/Bootup_EUen.pack'))); n0=list(fl)[0]; _,mw=sarc_parse(maybe(fl[n0]))
_,ol=sarc_parse(maybe(open(A+'658d3269-Bootup_EUen.pack','rb').read())); _,ow=sarc_parse(maybe(list(ol.values())[0]))
_,Fl=sarc_parse(maybe(z.read(pre+'content/Font/Font_EU.sbfarc')))
cm={n:bffnt.codes(bffnt.parse(Fl[n+'_00.bffnt'])) for n in ['Normal','NormalS','Caption','Special']}
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
st=lambda u: ''.join(chr(it[1]) if it[0]=='c' and it[1]>=32 else ('\n' if it[0]=='c' and it[1]==10 else '¤') for it in textfix.items_of(u))
tr=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'); R=re.compile('[۰-۹]+')
bad=collections.Counter(); ex=collections.defaultdict(list); units=0
assert list(mw)==list(ow) or set(mw)==set(ow)
for n,d in mw.items():
    a=raw(d); b=raw(ow[n]); assert len(a)==len(b),n
    sa=dict(msbt_sections(d)[2]); sb=dict(msbt_sections(ow[n])[2])
    for k in sa:
        if k!=b'TXT2': assert sa[k]==sb[k],(n,k)
    for i,u in enumerate(a):
        units+=1; t=st(u); en=re.findall(r'\d+',st(b[i]).replace(',',''))
        for c in set(textfix.items_of(u)):
            if c[0]=='c' and c[1]>=32 and c[1] not in cm['Normal'] and c[1] not in (0x20,): bad['unmapped']+=1; ex['unmapped'].append((n,i,hex(c[1])))
        for m in R.finditer(t):
            x=m.group(0).translate(tr)
            if len(x)>=2 and x!=x[::-1] and x[::-1] in en and x not in en: bad['reversed digits']+=1; ex['reversed digits'].append((n,i,m.group(0)))
        for line in t.split('\n'):
            p=[c for c in line if c in '()']
            if len(p)>=2 and p[0]==')' and p.count('(')==p.count(')'): bad['flipped parens']+=1; ex['flipped parens'].append((n,i,line[:40]))
        if re.search('[Ѐ-ӿ]',t) and not re.search('[Ѐ-ӿ]',st(b[i]))==False: bad['cyrillic']+=1; ex['cyrillic'].append((n,i))
        if '<br>' in t or '⟦' in t: bad['leak']+=1
print('units',units,'problems',dict(bad))
for k,v in ex.items(): print(k,v[:6])

# ---- overflow audit: per-unit max line width (font glyph advances) and line count vs the English original ----
if '--overflow' in sys.argv:
    Fn=bffnt.parse(Fl['Normal_00.bffnt']); G=bffnt.glyphs(Fn); C=bffnt.codes(Fn)
    def wf(c):
        if c==0: return 0
        g=C.get(c); return G[g][2] if g is not None and g in G else 20
    def stats(u):
        L=[0]; 
        for it in textfix.items_of(u):
            if it[0]=='c':
                if it[1]==10: L.append(0)
                elif it[1]: L[-1]+=wf(it[1])
        return max(L),len(L)
    wide=[]; tall=[]; n=0
    for name,d in mw.items():
        a=raw(d); b=raw(ow[name])
        for i,(x,y) in enumerate(zip(a,b)):
            wx,lx=stats(x); wy,ly=stats(y)
            if wy>0 and wx>wy*1.08+1 and ly>1: wide.append((wx/wy,name,i,wx,wy))
            if ly>=1 and lx>ly and wy>0: tall.append((lx-ly,name,i,lx,ly))
            n+=1
    wide.sort(reverse=True); tall.sort(reverse=True)
    print('overflow audit over',n,'units: wider than 1.08x English (multi-line units):',len(wide),'| more lines than English:',len(tall))
    for w in wide[:15]: print(' wide',round(w[0],2),w[1],w[2])
    for t in tall[:15]: print(' tall +%d'%t[0],t[1],t[2],'(%d vs %d lines)'%(t[3],t[4]))
