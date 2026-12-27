"""close.py part parts : which outer corners make all wall lengths whole?  Keeps the smallest ones and tests the walk"""
import sys; from diag import *
from shrink import count
part, parts = int(sys.argv[1]), int(sys.argv[2]); keys = sorted(R1, key=lambda k: len(R1[k])); t0 = time.time(); good = []; n = 0
combos = sorted(itertools.product(range(4), repeat=5), key=sum)[part::parts]
for H in ([w6, w2, w2, w2], [w2, w2, w2, w2]):
    for cb in combos:
        if time.time() - t0 > 50: break
        C = [R1[keys[i]] for i in cb]
        for o in attempt(C, H, w6)[:4]:
            n += 1
            if len(o) == 4 and all(abs(z - round(z)) < 1e-6 for z in o[3]): good.append((sum(len(c) for c in C), cb, H is not None and [hd[w] for w in H], o[0], o[1], o[2], [int(round(z)) for z in o[3]])); break
        if len(good) >= 6: break
print(part, n, 'tested', len(good), 'whole', f'{time.time()-t0:.0f} s'); 
for g in sorted(good)[:4]: print('   ', g)
