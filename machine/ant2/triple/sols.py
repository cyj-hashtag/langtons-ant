"""sols.py : reads solution files of wave (verb 4), recomputes everything from the turns alone, and checks it"""
import sys, re
from collections import Counter, defaultdict
from lab import D, V
from patch import Trail
def read(path):
    out = []; name = None; cur = None
    for l in open(path):
        if l.startswith('  SOL'): cur = dict(name=name, loans=int(re.search(r'loans (\d+)', l).group(1)), w=[]); out.append(cur)
        elif l.startswith('    W'): f = l.split(); cur['w'].append(((int(f[1]), int(f[2]), int(f[3])), f[4]))
        elif 'solutions' in l: name = l.split(':')[0]
    return out
def path(start, w):
    x, y, h = start; P = []
    for c in w: P.append((x, y, h, c)); h = (h + (1 if c == 'R' else 3)) % 4; x += D[h][0]; y += D[h][1]
    return P
def trail(paths, S, M=None, lo=None):
    """parity of all visits per class modulo S (plus the medium)"""
    N = Counter((x, y) for p in paths for x, y, h, c in p); t = Counter()
    for (x, y), n in N.items(): m = y // S[1]; t[x - m * S[0], y % S[1]] += n
    c = {k for k, v in t.items() if v % 2}
    if M is not None:
        for (x, y) in list(t): 
            if M.at(x, y): c ^= {(x, y)}
        c |= {u for u in M.c if u not in t}                      # squares of the medium that no lap touches stay (missing until 27 December, 22:10)
    return c
def consistent(paths, S, M=None, margin=130):
    """every first reading (except near both ends of every path) agrees with M + visits to u+S, u+2S, ... + earlier passes"""
    n = len(paths); cnt = [Counter((x, y) for x, y, h, c in p) for p in paths]; bad = 0; tot = 0
    for k, p in enumerate(paths):
        seen = set()
        for i, (x, y, h, c) in enumerate(p):
            if (x, y) in seen: continue
            seen.add((x, y))
            if i < margin or i > len(p) - margin: continue
            v = M.at(x, y) if M else 0
            for q in range(n):
                for j in range(0 if q < k else 1, 140): v += cnt[q].get((x + j * S[0], y + j * S[1]), 0)
            tot += 1; bad += (v % 2) != (c == 'L')
    return bad, tot
if __name__ == '__main__':
    seen = {}
    for f in sys.argv[1:]:
        for s in read(f):
            P = [path(*w) for w in s['w']]; bad, tot = consistent(P, (2, 2)); T = trail(P, (2, 2)); xe = P[0][-1][0]; mid = sorted(z for z in T if xe + 40 < z[0] - z[1] + 0 and z[0] - z[1] < 90); d = [x - y for x, y in mid]
            key = tuple(sorted((x - y - (min(d) if d else 0) if 0 else x - y, y) for x, y in mid)); print(f, s['name'], 'loans', s['loans'], 'wrong', bad, 'of', tot, 'end', P[0][-1][:3], 'trail squares', len(mid), 'diagonals', (min(d), max(d)) if d else None)
