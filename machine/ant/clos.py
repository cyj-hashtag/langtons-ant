# clos.py PRE N tag [KT] [gap] [hmax] : every completion of the first N beginnings of PRE to KT squares; prints how many real near misses (tidy corners F, loose L) each group gives
import sys,subprocess,os,re,collections
os.chdir('/hy-tmp/ant'); P,N,T=sys.argv[1],int(sys.argv[2]),sys.argv[3]; KT=sys.argv[4] if len(sys.argv)>4 else '8'; W=sys.argv[5] if len(sys.argv)>5 else '2100'; HM=sys.argv[6] if len(sys.argv)>6 else '5100'; D=((0,1),(1,0),(0,-1),(-1,0)); L=[l.strip() for l in open(P)][:N]; R=f'runs/{T}'
with open(R+'.cores','w') as f:
    for s in L:
        sq=set(tuple(map(int,u.split(','))) for u in s.split()); m=set(sq); bl=set(sq); x=y=h=0; n=0
        while m:
            u=(x,y); m.discard(u)
            if u in bl: bl.remove(u); h=(h-1)%4
            else: bl.add(u); h=(h+1)%4
            x+=D[h][0]; y+=D[h][1]; n+=1
        f.write(f'1 1 {n+3} {n-1} 0 {len(sq)} {s}\n')
subprocess.run(f'rm -f {R}.out*',shell=True); o=subprocess.run(f'./gpu/gclose6 {R}.cores {KT} {W} {W} {R}.out 0 64 9216 10000000 24 /hy-tmp/ant 2>&1',shell=True,capture_output=True,text=True,env=dict(os.environ,GF='800',GA='450',GR='1200',GTE='12000',HMAX=HM,SL='4',L5='15360',CHUNK='1',MINOUT='8',SCORE=R+'.score')).stdout
print((re.findall(r'DONE.*',o) or [o[-300:]])[-1][:420]); F=collections.Counter(); LL=collections.Counter(); per=collections.defaultdict(int); seen=set()
for l in open(R+'.out'):
    f=l.split(); k=' '.join(sorted(f[6:-2]))
    if k in seen: continue
    seen.add(k); a=int(f[-2][1:]); b=int(f[-1][1:]); F[a]+=1; LL[b]+=1; c=' '.join(f[6:11]); per[c]=max(per[c],a)
print('tidy',{k:F[k] for k in sorted(F) if k>=4},'loose',{k:LL[k] for k in sorted(LL) if k>=6}); print('beginnings with best tidy chain:',dict(sorted(collections.Counter(per.values()).items())),'of',len(L))
