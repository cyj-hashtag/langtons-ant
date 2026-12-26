import sys,collections,random
sys.path.insert(0,'tools')
from lib import *
from libw import libw
def parse(l):
    f=l.split(); return f,[tuple(map(int,c.split(','))) for c in f[8:]]
if __name__=='__main__':
    ls=open(sys.argv[1]).read().split('\n')[:-1]; n=int(sys.argv[2]); random.seed(5)
    if len(ls)>n: ls=random.sample(ls,n)
    c=collections.Counter(); ex={}
    for l in ls:
        f,cells=parse(l); tu,order,r=segs(cells,int(f[2])+40); best=[]
        for (s,e,d),(s2,e2,d2) in zip(r,r[1:]):
            w=(tu[e:s2],(d2-d)%4)
            if w in libw: k=(len(w[0]),'scxb'[{0:0,3:1,1:2,2:3}[w[1]]],(e-s)//10*10); c[k[:2]]+=1; ex.setdefault(k[:2],[]).append((e-s,e2-s2,e,l))
    for k,v in c.most_common(30): 
        x=ex[k]; print(k,v,'mean wall before %.0f'%(sum(q[0] for q in x)/len(x)),'walls>=60: %d'%sum(q[0]>=60 for q in x),'ex:',x[0][:3],x[0][3].split()[8:])
