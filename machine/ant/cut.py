# cut.py IN OUT N "w0,w1,.." : best N beginnings of a sampl result, known ones always kept (control)
import sys
KN=[' '.join(l.split()[:5]) for l in open('/hy-tmp/ant/t5b.pre')][:8]; w=[float(x) for x in sys.argv[4].split(',')]; q=[]
for l in open(sys.argv[1]):
    a=l.split('|'); c=[int(x) for x in a[0].split()[1:]]; q.append((sum(x*y for x,y in zip(c,w)),a[3].strip(),c))
q.sort(key=lambda z:-z[0]); r={z[1]:i for i,z in enumerate(q)}; n=int(sys.argv[3]); print('of',len(q),'ranks of the known:',[r[k]+1 if k in r else '-' for k in KN]); print('their numbers:',[next(z[2] for z in q if z[1]==k)[:4] if k in r else '-' for k in KN])
o=[z[1] for z in q[:n]]; o+=[k for k in KN if k not in o]; open(sys.argv[2],'w').write('\n'.join(o)+'\n')
