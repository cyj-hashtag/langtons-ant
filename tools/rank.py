import sys,collections
sys.path.insert(0,'tools')
pre=sys.argv[1]; k0=int(sys.argv[2])
T=collections.defaultdict(lambda:[0]*8)
for k in range(k0+1,9):
    try: f=open(f'{pre}.s{k}')
    except FileNotFoundError: continue
    for l in f:
        z=l.split(); nr=int(z[0]); key=' '.join(z[5:5+k0]); T[key][min(nr,7)]+=1
R=[]
for key,h in T.items():
    n1=sum(h[1:]); n2=sum(h[2:]); n3=sum(h[3:]); n4=sum(h[4:]); R.append((n4,n3,n2,n1,key))
R.sort(reverse=True)
print('nuclei with children',len(R),' total >=1..4:',sum(r[3] for r in R),sum(r[2] for r in R),sum(r[1] for r in R),sum(r[0] for r in R))
for r in R[:25]: print(r)
