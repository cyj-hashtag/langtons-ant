"""test2.py part parts : builds the best solutions of solve2 as walks, enlarges them if parts are in each other's way, counts black squares; writes good_<part>.pkl"""
import sys, pickle, time; from solve2 import *; from shrink import count
def segment(z, a=0, b=0):
    cost, r, t, ks, dl, j, bw, turns = z; C = [OUT[q][k][0] for q, k in zip(t, ks)]; H = [INN[t[1]][dl[0]][2], INN[t[2]][dl[1]][2], INN[t[3]][dl[2]][2], INN[t[4]][dl[3]][2]]; W = [C[0], X + H[0], H[1], H[2], H[3], bw + K, C[1], C[2], C[3], C[4]]; g = [1, 0, 1, 1, 1, 1, 0, 1, 1, 1]; up = [b, 0, a, b, a, b, 0, a, b, a]; return [(r[i] + up[i], g[i], W[i]) for i in range(10)]
if __name__ == '__main__':
    part, parts = int(sys.argv[1]), int(sys.argv[2]); B = pickle.load(open('best_0.pkl', 'rb')); t0 = time.time(); good = []; seen = set()
    for i, z in list(enumerate(B))[part::parts]:
        if time.time() - t0 > 70: break
        for s in sorted(((a, b) for a in range(0, 13, 2) for b in range(0, 13, 2)), key=sum):
            if good and sum(s) * 16 + z[0] > good[0][0] + 600: break
            seg = segment(z, *s); r = board(build(seg, 3), H0)[0]
            if r is None: continue
            c = count(seg, H0, 40)
            if c is None: continue
            good.append((c[0], i, s, seg, c[1][-3:])); good.sort(key=lambda g: g[0]); break
    pickle.dump(good[:20], open(f'good_{part}.pkl', 'wb')); print(part, len(good), 'consistent', f'{time.time()-t0:.0f} s', [(g[0], g[1], g[2], g[4]) for g in good[:4]])
