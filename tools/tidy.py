# tidy.py [n] file... : longest run of tidy steps (known word, or regular phases with gap <= 200) after the last square, one representative per family and end time
import sys,collections,re
sys.path.insert(0,'tools')
from lib import *
src=open('engine/wallconst.h').read()
arr=lambda name:[int(v,0) for v in re.search(r'\b'+name+r'\s*\[[^\]]*\]\s*=\s*\{([^}]*)\}',src).group(1).replace('u','').split(',') if v.strip()]
HT,HP=arr('HT'),arr('HP'); PL={5,6,15}; PE={2,8,17,18,24,27,29}
lib=set()
for l in open('engine/libwords.txt'):
    a=l.split(); lib.add(('' if a[1]=='-' else a[1],int(a[0])))
def phase(tu,s):
    w=int(tu[s:s+32].replace('L','1').replace('R','0'),2); i=((w*0x4f193f01)&0xFFFFFFFF)>>27; return HP[i] if HT[i]==w else -1
def tidy(sq,N,after=True):
    tu,o,r=segs(sq,N); t0=max(t for _,t in o) if after else 0; best=cur=0; bk=ck=0; end=0
    r=[x for x in r if x[1]-x[0]>=32]
    for (s1,e,d),(s2,e2,d2) in zip(r,r[1:]):
        g=s2-e; tn=(d2-d)%4; w=(tu[e:s2],tn); known=w in lib; ok=known
        if not ok and tn in(0,3) and g<=200: ok=(phase(tu,s1)+e-s1)%32 in PL and phase(tu,s2) in PE
        if ok and s2>t0:
            if tn==3: cur+=1; ck+=known
        elif s2>t0: cur=ck=0
        if cur>best: best,bk,end=cur,ck,s2
    return best,bk,end
if __name__=='__main__':
    n=int(sys.argv[1]); pick={}
    for fn in sys.argv[2:]:
        for l in open(fn):
            f=l.split(); L=0
            if f[-1][0]=='L': L=int(f[-1][1:]); f=f[:-1]
            if len(f)<9: continue
            k=int(f[5]); sq=f[6:6+k]; key=(' '.join(sq[:4]),int(f[4])//192); v=(int(f[1])*3+max(int(f[0]),L),)
            if key not in pick or v>pick[key][0]: pick[key]=(v,sq,int(f[4]),f[0],f[1],L)
    P=sorted(pick.values(),key=lambda z:z[0],reverse=True)[:n]; print(len(pick),'representatives, testing',len(P)); out=[]
    for v,sq,te,cb,st,L in P: out.append((tidy([tuple(map(int,c.split(','))) for c in sq],min(te+200,12000)),sq,cb,st,L))
    out.sort(key=lambda z:(-z[0][0],-z[0][1])); fam=collections.Counter()
    for (b,k,e),sq,cb,st,L in out:
        q=' '.join(sq[:4]); fam[q]+=1
        if fam[q]<=2 and b>=3: print('tidy %2d (known %2d) until %5d | regular %s strict %s loose %s | %s'%(b,k,e,cb,st,L,' '.join(sq)))
