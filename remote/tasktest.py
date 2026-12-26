# runs one small round of every task type of evolve.py on tiny inputs, in a scratch copy of the state, and reports the sizes of the files each step wrote
import re,os,subprocess,sys
os.chdir('/hy-tmp/ant'); s=open('evolve.py').read(); s=s[:s.index("scan(); log('start:")]
s=s.replace("ST='runs/evolve.json'","ST='runs/evolve_test.json'").replace("sys.argv[1]","'1'")
exec(s)
import time
U.update({'R':[(24000,24040)],'W':[(100,130)],'M':[(20000,20300)],'N':[(20000,20200)]}); S['n']=3900
P={'A':['2,0 3,3 -2,1'],'B':['2,0 3,3 -2,1 7,-1'],'C':['2,0 3,3 -2,1 7,-1'],'D':['2,0 3,3 -2,1 7,-1 4,7'],'E':['2,0 3,3 -2,1 7,-1 4,7 1,9'],'P':['2,0 3,3 -2,1 7,-1'],'G':['2,0 3,3 -2,1']}
for t in sys.argv[2:] or ALL:
    t0=time.time(); tag=run(t,P[t]) if t in P else fresh(t); f=sorted(glob.glob(f'runs/{tag}*')); print(t,'%.0fs'%(time.time()-t0),' '.join('%s:%d'%(os.path.basename(x)[len(tag):],os.path.getsize(x)) for x in f)); L=f'runs/{tag}v.log' if os.path.exists(f'runs/{tag}v.log') else f'runs/{tag}.log'; print('    ',open(L).read().strip().split('\n')[-1][:230]); clean(tag)
    for x in glob.glob(f'runs/{tag}*'): os.remove(x)
