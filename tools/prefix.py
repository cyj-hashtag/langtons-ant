import sys,collections
f=sys.argv[1]
c2=collections.Counter();c3=collections.Counter();c4=collections.Counter(); n=0
for l in open(f):
    z=l.split()[6:]
    if len(z)<5: continue
    n+=1; c2[tuple(z[:2])]+=1; c3[tuple(z[:3])]+=1; c4[tuple(z[:4])]+=1
print('nuclei',n)
for nm,c in (('pairs',c2),('triples',c3),('quads',c4)):
    v=sorted(c.values(),reverse=True); tot=sum(v); 
    print(nm,'distinct',len(v),'top:',[(' '.join(k),x) for k,x in c.most_common(10)]); print('   share of top 10/100/1000: %.3f %.3f %.3f'%tuple(sum(v[:m])/tot for m in (10,100,1000)))
