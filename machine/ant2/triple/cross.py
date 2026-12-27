"""cross.py fam.pkl K out.pkl [cap] [longest] [most] : for every corner of the family: can a straight wall going west cross its trail, on every lap?"""
import sys, pickle, time
from lab import walls
from patch import Trail
from wprob import block
from bfs import *
def tr(c): return Trail({(d + y, y) for d, y in c}, 2)
if __name__ == '__main__':
    F = pickle.load(open(sys.argv[1], 'rb')); K = int(sys.argv[2]); cap = int(sys.argv[4]) if len(sys.argv) > 4 else 24; L = int(sys.argv[5]) if len(sys.argv) > 5 else 900; F = F[:int(sys.argv[6])] if len(sys.argv) > 6 else F; W = walls('t', 0)[0]; B = []; meta = {}; t0 = time.time()
    for q in F:
        T = tr(q['trail']); m = T.mid()
        for ty in (0, 1):
            for a in range(4):
                if (a - m + ty) % 2 == 0: name = f"x{q['id']}_{a}_{ty}"; Ts = T.shift(a - m, ty); B.append(block(name, 1, (2, 2), Ts, [(W, 0)])); meta[name] = (q, Ts)
    d = tempfile.mkdtemp(prefix='cr', dir='/dev/shm'); fs = []
    for i in range(44):
        b = B[i::44]
        if b: f = f'{d}/{i}.txt'; open(f, 'w').write(''.join(b)); fs.append(f)
    def one(f):
        try: return subprocess.run(['./wave', f, str(K), '4', '0', str(L), str(cap)], capture_output=True, text=True, timeout=300).stdout
        except subprocess.TimeoutExpired as e: return (e.stdout or b'').decode()
    with ThreadPoolExecutor(44) as ex: outs = list(ex.map(one, fs))
    subprocess.run(['rm', '-rf', d]); res = []
    for o in outs:
        name = None
        for l in o.split('\n'):
            if l.startswith('x'): name = l.split(':')[0]
            elif l.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', l).group(1)); io = re.search(r'\((-?\d+),(-?\d+)\) in', l).groups()
            elif l.startswith('    W'): f = l.split(); q, Ts = meta[name]; res.append(dict(corner=q['id'], width=q['width'], medium=Ts, loans=ln, row=int(io[1]), start=(int(f[1]), int(f[2]), int(f[3])), w=f[4]))
    good = []
    for r in res:
        P = settle(path(r['start'], r['w'])); bad, tot = consistent([P], S, r['medium']); r['path'] = P; r['bad'] = bad
        if bad == 0: good.append(r)
    pickle.dump(good, open(sys.argv[3], 'wb')); print(f'{len(F)} corners, {len(B)} problems, {len(res)} solutions, {len(good)} pass the check, {time.time()-t0:.0f} s')
    for r in sorted(good, key=lambda r: (r['width'], r['loans']))[:25]: N = trail([r['path']], S, r['medium']); xe = r['path'][-1][0]; left = [z for z in N if -60 < z[0] - z[1] < 60]; print(f"  corner {r['corner']} width {r['width']} loans {r['loans']} row change {r['row']}, left behind {len(left)} squares")
