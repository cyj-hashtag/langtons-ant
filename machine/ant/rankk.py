# rankk.py FILE NKNOWN : position (in per cent of all) of the first NKNOWN beginnings for each column of a sampl result
import sys
L=[l.split('|') for l in open(sys.argv[1])]; K=int(sys.argv[2]); A=[[int(x) for x in q[0].split()[1:]]+[int(x) for x in q[1].split()] for q in L]; n=len(A)
for c in range(len(A[0])):
    v=[a[c] for a in A]; r=[]
    for i in range(K): r.append(100*(sum(x>v[i] for x in v)+0.5*(sum(x==v[i] for x in v)-1))/n)
    print('chain' if c<5 else 'tidy ',c%5,'values',v[:K],'top %:',' '.join('%.2f'%x for x in r),'| mean of all %.3f'%(sum(v)/n))
