# for the runs that completed beginnings to 8 squares: cores, boards, GPU seconds, distinct near misses
import os,re,glob,collections
os.chdir('/hy-tmp/ant')
def near(b):
    s=collections.Counter(); seen=set(); fn='runs/%s.out'%b
    if not os.path.exists(fn): return s
    for l in open(fn,errors='replace'):
        f=l.split()
        if len(f)<9: continue
        F=next((int(t[1:]) for t in f[6:] if t[0]=='F' and t[1:].isdigit()),0); sq=[t for t in f[6:] if ',' in t]
        if F<5 or len(sq)!=8: continue
        sig=(' '.join(sq[:4]),F,int(f[2])//24,int(f[3])//24)
        if sig in seen: continue
        seen.add(sig); s[F]+=1
    return s
for b in ['k5r8','k5w','k5wide','cl5_8c','dp5','dp6','k6v','k6a_c','k6all_c','k6allv','k6_c','c6v','c6_c','c7v','c7_c','k4sv','kx5','kx6']:
    lg='runs/%s.log'%b
    if not os.path.exists(lg): continue
    t=open(lg,errors='replace').read(); d=re.findall(r'(\d+)s cores (\d+)/(\d+) boards ([0-9.e+]+)',t); s=near(b)
    print('%-9s'%b,'last line:',d[-1] if d else None,'| near misses by corners',dict(sorted(s.items())),'| F>=6:',sum(v for k,v in s.items() if k>=6))
print([os.path.basename(x) for x in glob.glob('runs/k5*.out')+glob.glob('runs/k6*.out')+glob.glob('runs/c[67]*.out')])
print({x:sum(1 for _ in open(x)) for x in ['runs/k5.out.nuclei','runs/k5L.out.kept','runs/k6all.cores','runs/k6all_top.cores','runs/super5.cores','runs/c7.cores'] if os.path.exists(x)})
