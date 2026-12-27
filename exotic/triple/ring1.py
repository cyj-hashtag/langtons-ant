"""ring1.py : a complete single spiral whose four corners repeat on every lap, built from relatives of O (NOT NEW: the same corners as in Gundersen's first spiral, see first741.py).  The path of lap m is V^(n1+m) C1 V^(n2+m) C2 V^(n3+m) C3 V^(n4+m) C4; the board is read off the path; then the real ant and tools/certify.py decide."""
import sys, pickle, itertools, time; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as ce
from lab import D, V
def runs(w):
    """copies of V beginning in phase 0"""
    out = []; i = w.find(V)
    while i >= 0:
        j = i + 32
        while w.startswith(V, j): j += 32
        out.append((i, j)); i = w.find(V, j)
    return out
def disp(w, h=0):
    x = y = 0
    for c in w: h = (h + (1 if c == 'R' else 3)) % 4; x += D[h][0]; y += D[h][1]
    return x, y, h
def corner_word(P):
    """turns between the last whole V of the right wall and the first whole V of the top wall, with displacement in the frame north -> west"""
    w = ''.join(p[3] for p in P); r = runs(w); a = [z for z in r if P[z[0]][0] - 0 is not None and disp(V, P[z[0]][2])[:2] == (0, 4)]; b = [z for z in r if disp(V, P[z[0]][2])[:2] == (-4, 0) and z[0] >= a[-1][1] and z[1] - z[0] >= 64]
    i, j = a[-1][1], b[0][0]; u = w[i:j]; h = P[i][2]; dx, dy, h2 = disp(u, h); return u, (dx, dy), h, h2
if __name__ == '__main__':
    F = pickle.load(open('fam.pkl', 'rb')); C = {}
    for q in F:
        try: u, d, h, h2 = corner_word(q['path'])
        except IndexError: continue
        C[q['id']] = (u, d, h, h2)
    print(len(C), 'corners; displacement of O', C[1][1], 'c4', C[4][1], 'headings', C[1][2:], 'classes mod 4:', sorted({(d[0] % 4, d[1] % 4) for u, d, h, h2 in C.values()}))
    R = lambda v: (-v[1], v[0]); pick = sorted(C, key=lambda i: len(C[i][0]))[:14]; best = None
    for t in itertools.product(pick, repeat=4):
        s = [0, 0]
        for k, i in enumerate(t):
            v = C[i][1]
            for _ in range(k): v = R(v)
            s[0] += v[0]; s[1] += v[1]
        if s[0] % 4 == 2 and s[1] % 4 == 2:
            L = sum(len(C[i][0]) for i in t)
            if best is None or L < best[0]: best = (L, t, s)
    print('closing combination (turns in the corners, corners, sum of displacements):', best)
    if best:
        L, t, s = best; W = [C[i][0] for i in t]; h0 = C[t[0]][2]; dx, dy = (2 - s[0]) // 4, (-2 - s[1]) // 4                      # 4(n4-n2)=2-s0, 4(n1-n3)=-2-s1
        for base in range(6, 60):
            n = [base + max(dy, 0), base + max(-dx, 0), base + max(-dy, 0), base + max(dx, 0)]; laps = 30; x = y = 0; h = h0; first = {}; seen = {}; ok = True; word = []
            for m in range(laps):
                for k in range(4): word.append(V * (n[k] + m) + W[k])
            word = ''.join(word); col = {}
            for i, c in enumerate(word):
                u = (x, y)
                if u not in col: first[u] = (c == 'L'); col[u] = (c == 'L')
                if col[u] != (c == 'L'): ok = False; break
                col[u] = not col[u]; h = (h + (1 if c == 'R' else 3)) % 4; x += D[h][0]; y += D[h][1]
            if ok: break
        print('walls at the start (copies of V):', n, 'path consistent for', laps, 'laps:', ok)
        if ok:
            # squares first visited late must be white: the board is finite
            col = set(); x = y = 0; h = h0; late = 0; Lm = [sum(32 * (n[k] + m) + len(W[k]) for k in range(4)) for m in range(laps)]; board = {u for u, b in first.items() if b}; print('black squares:', len(board))
            b = [(x, y) for x, y in board]
            for _ in range(h0): b = [(-y, x) for x, y in b]
            print('ant heading at the start', h0); a = ce.Ant(b); T = a.run(200000); hw = T[-1040:] == T[-1144:-104]; print('real ant, 200,000 steps: same as designed:', ''.join('L' if z else 'R' for z in T[:min(len(word), 200000)]) == word[:200000], 'highway:', hw)
            for t0, seg in ce.guess(ce.Ant(b).run(400000)):
                try: print('PROVED:', ce.check(b, t0, seg)); pickle.dump(sorted(b), open('ring1.pkl', 'wb')); break
                except ce.Fail as e: print('   not with', len(seg), 'runs:', e)
