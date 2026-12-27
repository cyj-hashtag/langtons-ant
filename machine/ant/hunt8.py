# hunt8.py [PARTS] [hours] [TM] [TMIN] : hunt for 8-square starts from scratch, part after part in random order.
# 1 stage1: every beginning with 5 squares met by step TM, every sixth square up to 1800 steps later; keep those with a clean corner.  2 grow: keep those that one more square can give a second clean corner.
# 3 closure: EVERY two further squares (each up to 2100 steps after the last square or last corner, by step 7000).  4 for every start with >= 5 tidy corners: every completion of its first five squares.
# Everything with >= 6 tidy corners or still regular at step 12,000 is run 300,000 steps by a separate plain simulator. Stop: touch hunt8.stop
import subprocess,os,sys,json,time,random,re,collections
os.chdir('/hy-tmp/ant'); PARTS=int(sys.argv[1]) if len(sys.argv)>1 else 400; H=float(sys.argv[2]) if len(sys.argv)>2 else 24; TM=sys.argv[3] if len(sys.argv)>3 else '800'; T0=time.time(); SF=f'runs/hunt8_{TM}.json'; R='runs/h8'
S=json.load(open(SF)) if os.path.exists(SF) else {'done':[],'near':{},'boards':0,'core':{},'seen':[]}; seen=set(S['seen']); D=((0,1),(1,0),(0,-1),(-1,0))
def log(s): open('runs/hunt8.log','a').write(time.strftime('%d-%H:%M:%S ')+s+'\n')
def sh(c,env={},t=1500): return subprocess.run(c,shell=True,env=dict(os.environ,**{k:str(v) for k,v in env.items()}),capture_output=True,text=True,timeout=t).stdout
def last(s):
    sq=[tuple(map(int,u.split(','))) for u in s.split()]; m=set(sq); bl=set(sq); x=y=h=0; n=0
    while m:
        u=(x,y); m.discard(u)
        if u in bl: bl.remove(u); h=(h-1)%4
        else: bl.add(u); h=(h+1)%4
        x+=D[h][0]; y+=D[h][1]; n+=1
    return n-1
def close(cores,out,hm,chunk):
    sh(f'rm -f {out}*'); o=sh(f'./gpu/gclose6 {cores} 8 2100 2100 {out} 0 64 9216 10000000 40 /hy-tmp/ant 2>&1',dict(GF=800,GA=450,GR=1200,GTE=12000,HMAX=hm,SL=4,L5=15360,CHUNK=chunk,MINOUT=7,SCORE=out+'.score'),3000); m=re.findall(r'DONE.*?boards ([0-9.e+]+)',o)
    if not m: log('closure failed: '+o[-200:])
    S['boards']+=float(m[-1]) if m else 0; r=[]
    for l in open(out) if os.path.exists(out) else []:
        f=l.split(); k=' '.join(sorted(f[6:14]))
        if k in seen or len(f)<16: continue
        F=int(f[-2][1:]); L=int(f[-1][1:]); lng=int(f[4])>=12000
        if F>=5 or L>=9 or lng: seen.add(k); r.append((F,L,l.strip(),lng))
    return r
order=list(range(PARTS)); random.Random(8).shuffle(order); best=max([int(k) for k in S['near']] or [0])
for p in order:
    if p in S['done']: continue
    if os.path.exists('hunt8.stop') or time.time()-T0>H*3600: log('stopped'); break
    t=[time.time()]; a=sh(f'./gpu/stage1 {TM} 5 {p} {PARTS} 9 1800 {R}_6.txt 40 2>/dev/null',{'CLEAN':1}).strip().split('\n')[-1]; t.append(time.time())
    if not a.startswith('DONE'): log('stage1 failed: '+a[:200]); break
    S['boards']+=0; g=sh(f'./gpu/grow {R}_6.txt {R}_7.txt 1800 2>/dev/null').strip().split('\n')[-1]; n6=0; K=[]
    for l in open(f'{R}_7.txt'):
        n6+=1; q=l.split('|')[1].split()
        if int(q[2])>0: K.append(l)
    open(f'{R}.cores','w').writelines(K); t.append(time.time()); near=close(f'{R}.cores',f'{R}_c.out',7000,400) if K else []; t.append(time.time()); c5=[]
    for F,L,l,g_ in near:
        c=' '.join(l.split()[6:11])
        if F>=5 and c not in S['core']: S['core'][c]=F; c5.append(c)
    if c5:
        with open(f'{R}_5.cores','w') as f:
            for c in c5: u=last(c); f.write(f'1 1 {u+4} {u} 0 5 {c}\n')
        n2=close(f'{R}_5.cores',f'{R}_d.out',5500,1)
        for F,L,l,g_ in n2:
            c=' '.join(l.split()[6:11]); S['core'][c]=max(S['core'].get(c,0),F)
        near+=n2
    t.append(time.time()); near.sort(key=lambda z:(-z[0],-z[1])); T=[z for z in near if z[0]>=6 or z[3]]
    if T:
        open(f'{R}.cand','w').write('\n'.join(z[2].rsplit(' F',1)[0] for z in T)+'\n'); v=sh(f'./engine/verify {R}.cand 300000 6'); al=[l for l in v.split('\n') if l.startswith('ALIVE')]
        if al: open('runs/hunt8_found.txt','a').write('\n'.join(al)+'\n'); log('ALIVE after 300,000 steps: '+' | '.join(al[:3]))
    if near: open('runs/hunt8_near.txt','a').write('\n'.join(z[2] for z in near)+'\n')
    for z in near: S['near'][str(z[0])]=S['near'].get(str(z[0]),0)+1
    S['done'].append(p); S['seen']=list(seen); json.dump(S,open(SF,'w')); w=[round(t[i+1]-t[i]) for i in range(len(t)-1)]
    log(f'TM {TM} part {len(S["done"])}/{PARTS}: clean {n6}, second corner {len(K)}, deeper {len(c5)}, near misses {len(near)}, best {near[0][:2] if near else "-"}; seconds {w}; 8-square starts {S["boards"]:.3g}, tidy corners {dict(sorted(S["near"].items(),key=lambda z:int(z[0])))}')
else: log(f'finished TM {TM}')
