# evolve.py HOURS : self-steering search. Beginnings (first 3..6 squares) are ranked by the tidy chains found behind them; the best unsearched ones are searched completely.
# tasks: A 3 squares -> all clean 6-square cores to step 2000, best ones closed; B 4 squares -> clean 7-square cores to 1800 + 1; C 4 squares -> every 8-square board to 2600;
#        D 5 squares -> every 8-square board to 4000; E 6 squares -> every 8-square board to 6500. The task with the best yield (new spirals per minute) is preferred.
# P 4 squares -> every 8-square board to 1400; G 3 squares -> clean 7-square cores to 1400 + 1
import os,sys,glob,subprocess,time,collections,json,random
os.chdir('/hy-tmp/ant'); END=time.time()+float(sys.argv[1])*3600; R='0 64 9216 10000000 48 /hy-tmp/ant'; ENV=dict(os.environ,L5='15360',SFAST='1')
SZ={'A':250,'B':1500,'C':10,'D':150,'E':2500,'P':120,'G':40,'H':2}; K={'A':3,'B':4,'C':4,'D':5,'E':6,'P':4,'G':3,'H':4}; ST='runs/evolve.json'
def cut(a,b,n): return [(a+(b-a)*i//n,a+(b-a)*(i+1)//n) for i in range(n)]
# global scans that bring new beginnings: R 6 squares to 1000, first corner regular; W 6 squares, last at 1001-1200, known corner; M 5 squares to 1500, any corner; N 5 squares, last at 1501-2100, any corner
U={'R':cut(6100,24351,14),'W':cut(0,19300,18),'M':cut(0,46010,6),'N':cut(0,85000,24)}; ALL=[t for t in SZ if t!='A']+list(U)   # the global scans R W M N and task A gave almost nothing (26 Dec, 21:55) and are switched off; H = 4 squares, every 8-square board to 4000
S=json.load(open(ST)) if os.path.exists(ST) else {'done':{},'n':0,'yield':{},'unit':{}}
for t in ALL: S['yield'].setdefault(t,[0,0.0])
for t in U: S.setdefault('unit',{}).setdefault(t,0)
for t in list(S['yield']): 
    if t not in ALL: del S['yield'][t]
done={t:set(S['done'].get(t,[])) for t in SZ}; score={k:collections.defaultdict(dict) for k in (3,4,5,6)}; seen=set(); pos={}; best=collections.Counter()
def log(s): print(time.strftime('%H:%M:%S'),s,flush=True)
def sh(cmd,env,t=900):
    try: subprocess.run(cmd,shell=True,env=dict(ENV,**env),timeout=t,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    except subprocess.TimeoutExpired: subprocess.run('pkill -x gfull6p; pkill -x gclose6',shell=True); log('timeout: '+cmd[:80])
def scan():
    """read new lines of all result files; returns the number of new spirals (weighted 1, 5, 25 for 6, 7, 8+ tidy corners)"""
    new=0
    for fn in glob.glob('runs/*.out'):
        b=os.path.basename(fn)
        if b.startswith(('n9','cen','k5r')): continue
        z=os.path.getsize(fn); p=pos.get(fn,0)
        if z<p: p=0
        if z==p: continue
        with open(fn,errors='replace') as f:
            f.seek(p); txt=f.read(); pos[fn]=p+len(txt.encode())
        for l in txt.split('\n'):
            f=l.split()
            if len(f)<10: continue
            F=next((int(t[1:]) for t in f[6:] if t[0]=='F'),0); sq=[t for t in f[6:] if ',' in t]
            if F<4 or len(sq)<6: continue
            tb=int(f[3])
            for k in score:
                d=score[k][' '.join(sq[:k])]; q=tb//48
                if F>d.get(q,0): d[q]=F
            if len(sq)==8 and F>=6:
                sig=(' '.join(sq[:4]),F,int(f[2])//24,tb//24)
                if sig not in seen: seen.add(sig); best[F]+=1; new+=1 if F==6 else 5 if F==7 else 25
    return new
def rank(k,t,n):
    c=[(sum(3.0**(F-4) for F in d.values()),p) for p,d in score[k].items() if p not in done[t]]; c.sort(reverse=True); return [p for s,p in c[:n]]
def fresh(t):
    S['n']+=1; tag='ev%d%s'%(S['n']%4000,t); a,b=U[t][S['unit'][t]]; S['unit'][t]+=1; X=f'{a} {b} runs/{tag}.out {R} > runs/{tag}.log 2>&1'; W8=dict(SL='4',GF='600',GA='450',GTE='12000',HMAX='9000')
    if t=='R':
        sh(f'./gpu/gfull6p 6 8 1000 0 24351 {X}',dict(REG='1',KEEP='4',GF0='640')); sh(f'./gpu/gclose6 runs/{tag}.out.kept 8 2000 1500 runs/{tag}v.out {R} > runs/{tag}v.log 2>&1',dict(W8,CHUNK='400'))
    elif t=='W':
        sh(f'./gpu/gfull6p 6 8 1200 1001 32095 {X}',dict(NOGROW='1',GF0='500')); sh(f'./gpu/gclose6 runs/{tag}.out.nuclei 7 1500 600 runs/{tag}s.out {R} > runs/{tag}s.log 2>&1',dict(SL='3',SCORE=f'runs/{tag}.score',GF='500',GA='400'))
        sh(f'python3 rankf.py runs/{tag}.cores 6000 runs/{tag}.score',{}); sh(f'./gpu/gclose6 runs/{tag}.cores 8 2500 2000 runs/{tag}v.out {R} > runs/{tag}v.log 2>&1',dict(W8,CHUNK='400'))
    else:
        T,m,n=('1500','0','46010') if t=='M' else ('2100','1501','85000'); env=dict(ENV); env.pop('SFAST'); e2=dict(LOOSE='1',KEEP='3',GF0='1000')
        try: subprocess.run(f'./gpu/gfull6p 5 8 {T} {m} {n} {X}',shell=True,env=dict(env,**e2),timeout=900)
        except subprocess.TimeoutExpired: log('timeout')
        sh(f'./gpu/gclose6 runs/{tag}.out.kept 7 1100 600 runs/{tag}s.out {R} > runs/{tag}s.log 2>&1',dict(SL='3',SCORE=f'runs/{tag}.score',GF='500',GA='400'))
        sh(f'python3 rankf.py runs/{tag}.cores 500 runs/{tag}.score',{}); sh(f'./gpu/gclose6 runs/{tag}.cores 8 2000 1000 runs/{tag}v.out {R} > runs/{tag}v.log 2>&1',dict(W8,CHUNK='8'))
    return tag
def clean(tag):
    for e in ('nuclei','kept','score','cores','done'):
        for x in glob.glob(f'runs/{tag}[.sv]*.{e}')+glob.glob(f'runs/{tag}.{e}'):
            try: os.remove(x)
            except OSError: pass
def run(t,P):
    S['n']+=1; tag='ev%d%s'%(S['n']%4000,t); open(f'runs/{tag}.pre','w').write('\n'.join(P)+'\n'); G=f'0 64 0 0 runs/{tag}.out {R} runs/{tag}.pre'
    if t in 'CDEPH': sh(f"./gpu/gfull6p 8 8 {dict(C=2600,D=4000,E=6500,P=1400,H=4000)[t]} {G} > runs/{tag}.log 2>&1",dict(MC0='4',GF0='600',GA0='450',GR0='1200',GTE='10500'))
    elif t in 'BG':
        sh(f'./gpu/gfull6p 7 8 {1800 if t=="B" else 1400} {G} > runs/{tag}.log 2>&1',dict(NOGROW='1',GF0='800')); sh(f'./gpu/gclose6 runs/{tag}.out.nuclei 8 2500 2000 runs/{tag}v.out {R} > runs/{tag}v.log 2>&1',dict(SL='4',GF='600',GA='450',GTE='12000',HMAX='9000'))
    else:
        sh(f'./gpu/gfull6p 6 8 2000 {G} > runs/{tag}.log 2>&1',dict(NOGROW='1',GF0='800')); sh(f'./gpu/gclose6 runs/{tag}.out.nuclei 7 1500 600 runs/{tag}s.out {R} > runs/{tag}s.log 2>&1',dict(SL='3',SCORE=f'runs/{tag}.score',GF='500',GA='400'))
        sh(f'python3 rankf.py runs/{tag}.cores 6000 runs/{tag}.score',{}); sh(f'./gpu/gclose6 runs/{tag}.cores 8 2500 2000 runs/{tag}v.out {R} > runs/{tag}v.log 2>&1',dict(SL='4',GF='600',GA='450',GTE='12000',HMAX='9000',CHUNK='400'))
    return tag
if os.path.exists('runs/pre4k.txt'): done['P']|=set(open('runs/pre4k.txt').read().split('\n'))
done['H'].add('-2,1 3,4 4,4 5,5'); scan(); log('start: %d spirals known, tidy %s'%(len(seen),sorted(best.items())))
while time.time()<END:
    Y=S['yield']; order=sorted([t for t in ALL if t in SZ or S['unit'][t]<len(U[t])],key=lambda t:-(Y[t][0]+20)/(Y[t][1]+0.5)); t=order[0] if random.random()<0.75 else random.choice(order); P=rank(K[t],t,SZ[t]) if t in SZ else ['%d-%d'%U[t][S['unit'][t]]]
    if t in SZ and len(P)<max(1,SZ[t]//10): Y[t][1]+=0.5; time.sleep(0.2); continue
    t0=time.time(); tag=run(t,P) if t in SZ else fresh(t)
    if t in SZ: done[t]|=set(P)
    g=scan(); clean(tag); m=(time.time()-t0)/60
    for x in Y: Y[x][0]*=0.97; Y[x][1]*=0.97
    Y[t][0]+=g; Y[t][1]+=m
    log('%s %s: %d beginnings (first %s), %.1f min, gain %d | total %d, tidy %s | per minute %s'%(tag,t,len(P),P[0],m,g,len(seen),sorted(best.items()),' '.join('%s:%.0f'%(x,Y[x][0]/max(Y[x][1],0.01)) for x in Y)))
    S['done']={x:sorted(v) for x,v in done.items()}; json.dump(S,open(ST,'w'))
    if os.path.exists('evolve.stop'): break
