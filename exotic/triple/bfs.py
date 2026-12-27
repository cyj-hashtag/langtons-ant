"""bfs.py seconds K start.pkl out.pkl [cap] [longest] : explores the family of every-lap corners: leaves every known corner at each of its first readings, lets wave search with K loans, keeps every new corner (sorted by width of the trail)"""
import sys, os, pickle, time, subprocess, tempfile, heapq, re
from concurrent.futures import ThreadPoolExecutor
from lab import V
from sols import path, trail, consistent
from variants import tickets
S = (2, 2)
def settle(P):
    """the path with a long straight wall at the end: (path, length of the disturbed part ends at, row of the wall)"""
    w = ''.join(p[3] for p in P); tail = w[-32:]; x, y, h = P[0][:3]; return path((x, y, h), w + tail * 14)
def info(P):
    """trail (classes d=x-y, y mod 2), width, turns between the straight walls, where the way out lies"""
    w = ''.join(p[3] for p in P); n = len(w); a = 0
    while a + 64 < n and w[a] == w[a + 32]: a += 1
    b = n
    while b - 33 > 0 and w[b - 1] == w[b - 33]: b -= 1
    T = trail([P], S); xe = P[-1][0] - P[-1][1]; xs = P[0][0] - P[0][1]; c = sorted((x - y, y) for x, y in T if xe + 24 < x - y < xs - 24)
    return c, a + 32, b - 32, P[min(b, n - 1)][:2], P[min(a + 32, n - 1)][:2]
def sig(c):
    if not c: return ()
    m = c[0][0] - c[0][0] % 2; A = tuple(sorted((d - m, y) for d, y in c)); B = tuple(sorted((d - m, 1 - y) for d, y in c)); return min(A, B)
def solve(blocks, K, cap, L, t=120, jobs=44, medium=None):
    d = tempfile.mkdtemp(prefix='bf', dir='/dev/shm'); fs = []
    for i in range(jobs):
        b = blocks[i::jobs]
        if b: f = f'{d}/{i}.txt'; open(f, 'w').write(''.join(b)); fs.append(f)
    def one(f):
        try: return subprocess.run(['./wave', f, str(K), '4', '0', str(L), str(cap)], capture_output=True, text=True, timeout=t).stdout
        except subprocess.TimeoutExpired: return ''
    with ThreadPoolExecutor(jobs) as ex: outs = list(ex.map(one, fs))
    subprocess.run(['rm', '-rf', d]); res = []
    for o in outs:
        for l in o.split('\n'):
            if l.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', l).group(1))
            elif l.startswith('    W'): f = l.split(); res.append((ln, (int(f[1]), int(f[2]), int(f[3])), f[4]))
    return res
if __name__ == '__main__':
    T0 = time.time(); sec = float(sys.argv[1]); K = int(sys.argv[2]); cap = int(sys.argv[5]) if len(sys.argv) > 5 else 24; L = int(sys.argv[6]) if len(sys.argv) > 6 else 700; known = {}; heap = []; n = 0
    def add(P, par, ln):
        global n
        P = settle(P); c, a, b, out, inn = info(P); s = sig(c)
        if s in known or not c: return False
        bad, tot = consistent([P], S)
        if bad: return False
        n += 1; w = c[-1][0] - c[0][0] + 1; known[s] = dict(id=n, parent=par, loans=ln, path=P, trail=c, width=w, squares=len(c), part=(a, b), out=out, inn=inn, turns=b - a); heapq.heappush(heap, (w, n, s)); return True
    for P in pickle.load(open(sys.argv[3], 'rb'))[:1]: add(P[:-160], 0, 0)
    done = 0
    while heap and time.time() - T0 < sec:
        w, i, s = heapq.heappop(heap); q = known[s]; P = q['path']; a, b = q['part']; y0 = P[a][1] - 40; idx = {id(p): j for j, p in enumerate(P)}; lo, hi = a - 40, b + 70
        t = tickets(P, f'c{i}', y0=y0, after=lambda p: idx[id(p)] >= lo, upto=lambda p: idx[id(p)] < hi); r = solve(t, K, cap, L); new = sum(add(path(st, wd), i, ln) for ln, st, wd in r); done += 1
        print(f'{time.time()-T0:.0f} s: corner {i} (width {w}, {q["squares"]} squares, {q["turns"]} turns): {len(t)} exits, {len(r)} solutions, {new} new; known {len(known)}, widths {sorted(v["width"] for v in known.values())[:12]}', flush=True); pickle.dump(list(known.values()), open(sys.argv[4], 'wb'))
