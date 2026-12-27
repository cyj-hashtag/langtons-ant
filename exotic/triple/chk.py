from cross_a import *; from collections import Counter
b, (sB, wB) = problem(16, 3); l = b.split('\n'); f = l[1].split(); A = path((int(f[0]), int(f[1]), int(f[2])), f[3]); B = path(sB, wB); cnt = [Counter((x, y) for x, y, h, c in p) for p in (A, B)]; seen = set(); bad = []
for i, (x, y, h, c) in enumerate(B):
    if (x, y) in seen: continue
    seen.add((x, y))
    if i < 100: continue
    v = sum(cnt[q].get((x + 2 * j, y + 2 * j), 0) for q in range(2) for j in range(0 if q < 1 else 1, 140))
    if (v % 2) != (c == 'L'): bad.append((x - y, x, y, i))
print('A stands at', A[-1][:3], 'diagonal', A[-1][0] - A[-1][1], '| readings of B that still need lap A:', len(bad), sorted(bad, reverse=True))
