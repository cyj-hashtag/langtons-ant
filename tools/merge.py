# merge words722.pkl into engine/templates.txt and engine/lib.h
import pickle,sys,collections
sys.path.insert(0,'tools')
M=(1<<64)-1
def h(w):
    v=1469598103934665603
    for c in w: v=((v^(2 if c=='L' else 1))*1099511628211)&M
    return v
T={}
for l in open('engine/templates.txt'):
    f=l.split(); T[(int(f[0]),'' if f[5]=='-' else f[5],int(f[1]),int(f[2]))]=[int(f[3]),int(f[4])]
n0=len(T); cnt,inst=pickle.load(open('data/words722.pkl','rb')); new=0
for k,c in cnt.items():
    if k not in T: T[k]=[c,inst[k]]; new+=1
print('templates before',n0,'added',new,'corners added',sum(1 for k in cnt if k[2]==3 and k in T and T[k][0]==cnt[k]))
import shutil; shutil.copy('engine/templates.txt','engine/templates_v1.txt'); shutil.copy('engine/lib.h','engine/lib_v1.h')
with open('engine/templates.txt','w') as f:
    for (fe,w,t,fs),(c,i) in sorted(T.items(),key=lambda z:-z[1][0]): f.write(f"{fe} {t} {fs} {c} {i} {w or '-'}\n")
# library for scoring: old entries plus new ones (hash of the word + turn)
old=[l for l in open('engine/lib_v1.h') if l.startswith('{')]; keys=set((int(l.split('ull')[0][1:]),int(l.split(',')[2])) for l in old)
add=[]
for (fe,w,t,fs),c in cnt.items():
    if len(w)<=460 and t in (0,3) and (h(w),t) not in keys: keys.add((h(w),t)); add.append((h(w),len(w),t,c))
with open('engine/lib.h','w') as f:
    f.write('#pragma once\nstatic const int NLIB=%d;\nstruct LibE{unsigned long long h;int len,turn,cnt;};\nstatic const LibE LIB[]={\n'%(len(old)+len(add))); f.writelines(old)
    for a in add: f.write('{%dull,%d,%d,%d},\n'%a)
    f.write('};\n')
print('library',len(old),'->',len(old)+len(add)); print('new corner lengths',sorted(a[1] for a in add if a[2]==3))
