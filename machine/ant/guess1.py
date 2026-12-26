# 1) by number of squares: distinct boards by tidy corners F, and real spirals (F>=20).  2) which groups of runs found the 8-square near misses, and how much do independent groups overlap?
import glob,os,re,collections
os.chdir('/hy-tmp/ant'); H=collections.defaultdict(collections.Counter); seen=set(); G=collections.defaultdict(set); size=collections.Counter()
for fn in glob.glob('runs/*.out'):
    b=os.path.basename(fn)[:-4]
    if b[0] in 'uw' : continue
    m=re.match(r'ev\d+([A-Z])',b); g='ev'+m.group(1) if m else re.sub(r'[\d_]+.*','',b)+(re.search(r'\d*',b[len(re.sub(r'[\d_]+.*','',b)):]).group(0) if not m else '')
    for l in open(fn,errors='replace'):
        f=l.split()
        if len(f)<9: continue
        F=next((int(t[1:]) for t in f[6:] if t[0]=='F' and t[1:].isdigit()),0); sq=[t for t in f[6:] if ',' in t]; k=len(sq)
        if F<6: continue
        sig=(k,' '.join(sq[:4]),F,int(f[2])//24,int(f[3])//24)
        if sig not in seen: seen.add(sig); H[k][min(F,20)]+=1
        if k==8: G[g].add(sig); size[g]+=1
for k in sorted(H): print(k,'squares:',dict(sorted(H[k].items())))
gs=sorted(G,key=lambda g:-len(G[g])); print('groups (distinct 8-square near misses, F>=6):',{g:len(G[g]) for g in gs})
print('overlap table'); print('%8s'%''+''.join('%7s'%g for g in gs[:12]))
for a in gs[:12]: print('%8s'%a+''.join('%7d'%len(G[a]&G[b]) for b in gs[:12]))
