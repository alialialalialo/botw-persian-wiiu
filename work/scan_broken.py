# Scan for the Npc_Kakariko002 #8 bug class: a timing/page tag in the MIDDLE of a visual line (text on both sides) where the Persian segment before it
# does not end a sentence. Segments are displayed left-to-right but Persian reads right-to-left, so a sentence cut at a mid-line tag reads in the wrong order.
# (A cut at the end of a line is harmless.) usage: scan_broken.py [zip]
import sys,re,collections; sys.path.insert(0,'work'); sys.path.insert(0,'tools')
from viewunit import *
BOUND={(0,4),(1,0),(5,0),(5,1),(5,2)}
TERM=set('.؟?!…»"”؛;:)—،,')
def find(fa):
    flag=[]
    for n in fa:
        if n.startswith('Tips/'): continue   # tip titles are headings, not cut sentences
        for i,u in enumerate(raw(fa[n])):
            toks=[]
            for it in textfix.items_of(u):
                if it[0]=='c': toks.append(('n',) if it[1]==10 else ('t',it[1]))
                elif (it[1],it[2]) in BOUND: toks.append(('b',))
            for k,t in enumerate(toks):
                if t[0]!='b': continue
                a=k-1
                while a>=0 and toks[a][0]!='n': a-=1
                z=k+1
                while z<len(toks) and toks[z][0]!='n': z+=1
                before=[x[1] for x in toks[a+1:k] if x[0]=='t' and x[1]>32]
                after=[x[1] for x in toks[k+1:z] if x[0]=='t' and x[1]>32]
                if not before or not after: continue
                # logical end of the segment on this line = visual start of the text before the boundary (go back to previous boundary)
                p=k-1
                while p>a and toks[p][0]!='b': p-=1
                seg=[x[1] for x in toks[p+1:k] if x[0]=='t' and x[1]>=32]
                text=''.join(map(chr,shape.unshape(list(reversed(seg))))).strip()
                if text and text[-1] not in TERM: flag.append((n,i,text[-28:])); break
    return flag
if __name__=='__main__':
    zn=sys.argv[1] if len(sys.argv)>1 else 'releases/BOTW_Persian_v2.1.7.zip'
    fl=find(mw_of(zn)); print('flagged units',len(fl))
    print(collections.Counter(f[0] for f in fl).most_common(10))
    for f in fl[:30]: print(f)
