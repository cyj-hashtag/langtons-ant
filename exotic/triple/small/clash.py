"""clash.py : where does a designed walk contradict itself?  Reports the first bad reading: pair, part of the pair, square, and who was there before"""
import sys, pickle; from partB import *
def clash(seg, h0, cycles=5):
    x = y = 0; h = h0; col = {}; who = {}; n = 0
    for m in range(cycles):
        for i, (a, k, W) in enumerate(seg):
            for name, wd in (('V', V * (a + k * m)), ('W', W)):
                for j, c in enumerate(wd):
                    u = (x, y); L = c == 'L'; o = col.get(u)
                    if o is not None and o != L: return dict(pair=m, part=(name, i), turn=j, of=len(wd), square=u, before=who[u], step=n)
                    col[u] = not L; who[u] = (m, name, i, j); h = (h + (3 if L else 1)) & 3; x += D[h][0]; y += D[h][1]; n += 1
    return None
if __name__ == '__main__':
    seen = {}
    for n, ext, w in C:
        c = copies(w)
        if seen.get(c, 0) >= 3: continue
        seen[c] = seen.get(c, 0) + 1; s = list(seg); s[5] = (s[5][0], 1, w + K); s[1] = (s[1][0] - ext, 0, s[1][2]); print(c, 'copies,', n, 'turns, constant wall', s[1][0], '->', clash(s, h0))
