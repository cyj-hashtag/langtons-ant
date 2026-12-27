"""moment.py part parts : for every candidate the best moment to start: number of squares that will still be read black first; writes mom_<part>.pkl"""
import sys, pickle, time; from ring2 import *; from assemble import H0
def best_moment(seg, h0, cycles=40, early=3):
    ws = build(seg, cycles); w = ''.join(ws); n = len(w); x = y = 0; h = h0; pos = []; hd = []
    for c in w: pos.append((x, y)); hd.append(h); h = (h + (3 if c == 'L' else 1)) & 3; x += D[h][0]; y += D[h][1]
    nx = {}; cnt = 0; lim = sum(len(z) for z in ws[:early]); best = (10**9, 0)
    for t in range(n - 1, -1, -1):
        u = pos[t]; c = w[t] == 'L'; o = nx.get(u, False); nx[u] = c; cnt += c - o
        if t < lim and cnt < best[0]: best = (cnt, t)
    k, t = best; seen = {}; 
    for i in range(t, n):
        if pos[i] not in seen: seen[pos[i]] = w[i] == 'L'
    B = [u for u, b in seen.items() if b]; X0, Y0 = pos[t]; return k, t, [(a - X0, b - Y0) for a, b in B], hd[t], cnt
if __name__ == '__main__':
    part, parts = int(sys.argv[1]), int(sys.argv[2]); G = pickle.load(open('goodall.pkl', 'rb')); t0 = time.time(); out = []
    for i, (n, seg) in list(enumerate(G))[part::parts]:
        if time.time() - t0 > 60: break
        k, t, B, h, c0 = best_moment(seg, H0); out.append((k, i, t, h, B, seg, n))
    out.sort(key=lambda z: z[0]); pickle.dump(out[:8], open(f'mom_{part}.pkl', 'wb')); print(part, len(out), [(z[0], 'instead of', z[6], 'step', z[2]) for z in out[:4]], f'{time.time()-t0:.0f} s')
