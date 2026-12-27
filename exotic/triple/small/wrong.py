from crosskit2 import *; from collections import Counter
def wrongs(paths, S=(2, 2), margin=130):
    cnt = [Counter((x, y) for x, y, h, c in p) for p in paths]; bad = []
    for k, p in enumerate(paths):
        seen = set()
        for i, (x, y, h, c) in enumerate(p):
            if (x, y) in seen: continue
            seen.add((x, y))
            if i < margin or i > len(p) - margin: continue
            v = sum(cnt[q].get((x + S[0] * j, y + S[1] * j), 0) for q in range(len(paths)) for j in range(0 if q < k else 1, 140))
            if (v % 2) != (c == 'L'): bad.append(('AB'[k], i, (x, y), x - y))
    return bad
if __name__ == '__main__':
    sA, wA = lapA(); A = path(sA, wA + WA + V * 14); sB, wB = lapB(2, O481); B = path(sB, wB); b = wrongs([A, B]); print(len(b)); [print('  ', z) for z in b]; print('B: climb begins at turn', 32 * 12, 'crossing at', 32 * 12 + len(r), 'then V x 2 at', 32 * 12 + len(r) + len(K), '; A: crossing part begins at', 32 * 12); w2 = wrongs([B, A]); print('order B,A:', len(w2))
    P2 = B[32 * 12 + len(r)]; print('B at the beginning of the crossing', P2[:3], ' A', pX)
