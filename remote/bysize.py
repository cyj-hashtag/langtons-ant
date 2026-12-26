# near misses and boards tested, separately for 7 and 8 squares
import glob,os,re
os.chdir('/hy-tmp/ant'); seen={6:{},7:{},8:{}}
for fn in glob.glob('runs/*.out'):
    b=os.path.basename(fn)
    if b.startswith(('n9','cen','k5r','u','w')): continue
    for l in open(fn,errors='replace'):
        f=l.split()
        if len(f)<9: continue
        F=next((int(t[1:]) for t in f[6:] if t[0]=='F'),0); sq=[t for t in f[6:] if ',' in t]; k=len(sq)
        if F<5 or k not in seen: continue
        sig=(' '.join(sq[:4]),F,int(f[2])//24,int(f[3])//24); seen[k][sig]=F
tested={}
for fn in glob.glob('runs/*.log'):
    b=os.path.basename(fn)
    if b.startswith(('n9','cen','k5r','u','w','evolve','queue')): continue
    t=open(fn,errors='replace').read(); m=re.search(r'KT (\d+)',t) or re.search(r'KT[= ]+(\d+)',t); d=re.findall(r'DONE.*?boards ([0-9.e+]+)',t)
    if m and d: tested.setdefault(int(m.group(1)),[0,0]); tested[int(m.group(1))][0]+=float(d[-1]); tested[int(m.group(1))][1]+=1
for k in (6,7,8):
    h={}
    for F in seen[k].values(): h[F]=h.get(F,0)+1
    print(k,'squares: distinct near misses by number of tidy corners',dict(sorted(h.items())))
print('boards tested when squares were added to good beginnings, by final size:',{k:('%.3g'%v[0],v[1]) for k,v in sorted(tested.items())})
