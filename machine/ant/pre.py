import collections
R='/hy-tmp/ant/runs/'
def load(f):
    d={}
    for l in open(R+f):
        a,b=l.split('|'); a=list(map(int,a.split())); d[' '.join(b.split()[3:])]=a
    return d
t2=load('k5_t2.score'); h1=load('k5_h1.score'); good={c:a[0] for c,a in t2.items() if a[0]>=3}
print('strict 5-square cores with tidy>=3 at two extra squares:',len(good),sorted(collections.Counter(good.values()).items()))
for T in(3,4,5):
    g=[c for c,v in good.items() if v>=T]; print(' tidy>=%d: %d, of which with one extra square loose>=3: %d, loose>=4: %d'%(T,len(g),sum(c in h1 and h1[c][0]>=3 for c in g),sum(c in h1 and h1[c][0]>=4 for c in g)))
print('all strict cores 1180284, with loose>=3 at one extra square:',sum(a[0]>=3 for a in h1.values()),' >=4:',sum(a[0]>=4 for a in h1.values()))
