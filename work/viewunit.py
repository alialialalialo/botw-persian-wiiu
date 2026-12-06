# show a unit: English original and Persian in LOGICAL order (tags as ¤). usage: viewunit.py FILE IDX [zip]
import sys,zipfile; sys.path.insert(0,'tools')
from botw_min import *
import textfix,shape
A="/mnt/user-data/attachments/e3988272-a021-590f-b21b-178f594b23ac/"
def mw_of(zn):
    z=zipfile.ZipFile(zn); _,fl=sarc_parse(maybe(z.read('BOTW_Persian/content/Pack/Bootup_EUen.pack'))); return sarc_parse(maybe(fl[list(fl)[0]]))[1]
raw=lambda d: txt2_units(dict(msbt_sections(d)[2])[b'TXT2'],'>')
def lines(u):
    L=[[]]
    for it in textfix.items_of(u):
        if it[0]=='c':
            if it[1]==10: L.append([])
            elif it[1]: L[-1].append(it[1])
        else: L[-1].append(0xE000)
    return L
def logical(u): return [''.join(map(chr,shape.unshape(list(reversed(l))))).replace('','¤') for l in lines(u)]
def english(u): return [''.join('¤' if c==0xE000 else chr(c) for c in l) for l in lines(u)]
if __name__=='__main__':
    n,i=sys.argv[1],int(sys.argv[2]); zn=sys.argv[3] if len(sys.argv)>3 else 'releases/BOTW_Persian_v2.1.7.zip'
    fa=mw_of(zn)
    _,ol=sarc_parse(maybe(open(A+'658d3269-Bootup_EUen.pack','rb').read())); ow=sarc_parse(maybe(list(ol.values())[0]))[1]
    print('EN:',*english(raw(ow[n])[i]),sep='\n   '); print('FA:',*logical(raw(fa[n])[i]),sep='\n   ')
