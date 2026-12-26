import sys
sys.path.insert(0,'tools')
from lib import *
import os,pickle
def build(all_words=False):
    out={}
    for name,bl in load():
        tu,order,r=segs(bl,16000 if not all_words else 40000); last=order[-1][1]
        for (s,e,d),(s2,e2,d2) in zip(r,r[1:]):
            if e>=last or all_words: out[(tu[e:s2],(d2-d)%4)]=out.get((tu[e:s2],(d2-d)%4),0)+1
    return out
if os.path.exists('data/libw.pkl'): libw=pickle.load(open('data/libw.pkl','rb'))
else: libw=build(); pickle.dump(libw,open('data/libw.pkl','wb'))
