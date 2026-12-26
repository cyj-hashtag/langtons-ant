# pref.py N : rank the 4-square (and 3-square) beginnings by how many different tidy chains were found behind them; writes pre4.txt, pre3.txt
import glob,os,collections,sys
os.chdir('/hy-tmp/ant/runs'); N=int(sys.argv[1]); S={3:collections.defaultdict(dict),4:collections.defaultdict(dict)}
def add(sq,F,tb):
    if len(sq)<5: return
    for k in S:
        d=S[k][' '.join(sq[:k])]; key=tb//48
        if F>d.get(key,0): d[key]=F
for fn in glob.glob('*.out'):
    if fn.startswith(('n9','cen')): continue
    for l in open(fn,errors='replace'):
        f=l.split(); F=0
        for t in f[6:]:
            if t[0]=='F': F=int(t[1:])
        if F>=4: add([t for t in f[6:] if ',' in t],F,int(f[3]))
for fn in ('k6all_t1','k5_t2','k5L_t2','k4s_t3','c6_t2','ce4_t3'):
    if os.path.exists(fn+'.score'):
        for l in open(fn+'.score'):
            a,b=l.split('|'); a=a.split(); F=int(a[0])
            if F>=3: b=b.split(); add(b[3:],F,int(b[0]))
for k in S:
    sc={c:sum(3.0**(F-3) for F in d.values()) for c,d in S[k].items()}; L=sorted(sc,key=lambda c:-sc[c])[:N]; open('pre%d.txt'%k,'w').write('\n'.join(L)+'\n'); print(k,'squares:',len(sc),'beginnings; best:',' | '.join('%s (%.0f)'%(c,sc[c]) for c in L[:12])); print('   score at rank 50, 200, 500, 1000:',['%.0f'%sc[L[i]] for i in (49,199,499,999) if i<len(L)])
