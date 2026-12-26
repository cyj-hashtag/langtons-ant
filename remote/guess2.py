# 9-square runs, group by group: near misses and real spirals; and the discovery curve of the self-steering search
import glob,os,re,collections
os.chdir('/hy-tmp/ant'); T=collections.defaultdict(collections.Counter); seen=collections.defaultdict(set); ends={}
for fn in glob.glob('runs/*.out'):
    b=os.path.basename(fn)[:-4]
    if b[0] in 'uw': continue
    for l in open(fn,errors='replace'):
        f=l.split()
        if len(f)<9: continue
        F=next((int(t[1:]) for t in f[6:] if t[0]=='F' and t[1:].isdigit()),0); sq=[t for t in f[6:] if ',' in t]
        if F<6 or len(sq)!=9: continue
        sig=(' '.join(sq[:4]),F,int(f[2])//24,int(f[3])//24)
        if sig in seen[b]: continue
        seen[b].add(sig); T[b][min(F,20)]+=1
        if F>=20: ends.setdefault(b,[]).append(' '.join(sq))
for b in sorted(T,key=lambda b:-sum(T[b].values())): print(b,dict(sorted(T[b].items())),'log:',(re.search(r'DONE.*?boards \S+',open('runs/%s.log'%b,errors='replace').read()) or [''])[0][-60:] if os.path.exists('runs/%s.log'%b) else '',ends.get(b,''))
L=[l for l in open('runs/evolve.log',errors='replace') if ' total ' in l]; pts=[]
for l in L:
    m=re.search(r'(\d+:\d+:\d+).*?([\d.]+) min.*total (\d+)',l)
    if m: pts.append((m.group(1),float(m.group(2)),int(m.group(3))))
acc=0; out=[]
for i,(t,mn,tot) in enumerate(pts):
    acc+=mn
    if i%12==0 or i==len(pts)-1: out.append('%.0f min:%d'%(acc,tot))
print('self-steering search, GPU minutes : near misses so far'); print('  '.join(out))
