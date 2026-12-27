"""two.py trail.pkl RD OC K L seconds LV parts [white] : second lap behind a trail that repeats every second lap: two passes (shift (2,2) apart) solved together, S=(4,4), eight alignments"""
import sys, pickle, time; from channel import *; from wprob import north
def problems2(T, name, before=10):
    w = walls('r', 0)[0]; B = {}; lo, hi = map(int, T.span()) if T else (0, 0)
    for ty in range(4 if T else 1):
        for a in range(4 if T else 1):
            tx = 24 - hi + a + ty
            if (tx + ty) % 2: continue
            Ts = T.shift(tx, ty) if T else None; h2 = max(x - y for x, y in Ts.c) if T else 30; (x, y, h), t, first = north(w, -h2 - before - 44, 11); nm = f'{name}.{ty}{a}'
            B[nm] = (f"C {nm} 2 4 4 {T.q if T else 0} {len(Ts.c) if T else 0} " + (' '.join(f'{u} {v}' for u, v in sorted(Ts.c)) if T else '') + f"\n{x} {y} {h} {t}\n{x + 2} {y + 2} {h} {t}\n", Ts, min(x - y for x, y in Ts.c) if T else 10)
    return B
def solve2(B, RD, OC, K, L, t, LV, parts, KA='6', mode='3', maxsol='40'):
    d = tempfile.mkdtemp(prefix='tw', dir='/dev/shm'); J = []
    for nm, (b, Ts, lo) in B.items(): open(f'{d}/{nm}.txt', 'w').write(b); J += [(nm, p) for p in range(parts)]
    def one(j):
        nm, p = j; lo = B[nm][2]; q = subprocess.Popen(['./wave2', f'{d}/{nm}.txt', str(K), '4', mode, str(L), str(OC), str(p), str(parts)], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(lo - 4), DA=str(lo - 2), KA=KA, LV=str(LV), MAXSOL=maxsol))
        try: return nm, q.communicate(timeout=t)[0], 0
        except subprocess.TimeoutExpired: q.kill(); return nm, q.communicate()[0], 1
    with ThreadPoolExecutor(44) as ex: R = list(ex.map(one, J))
    subprocess.run(['rm', '-rf', d]); late = {}; sol = []
    for nm, o, l in R:
        late[nm] = late.get(nm, 0) + l; ln = None; W = {}
        for z in o.split('\n'):
            if z.startswith('  SOL'): ln = int(re.search(r'loans (\d+)', z).group(1)); W = {}
            elif z.startswith('    W'):
                q = z.split(); W[int(q[0][1:])] = ((int(q[1]), int(q[2]), int(q[3])), q[4])
                if len(W) == 2: sol.append((nm, ln, dict(W)))
    return sol, late
if __name__ == '__main__':
    RD, OC, K, L, t, LV, parts = map(int, sys.argv[2:9]); T = pickle.load(open(sys.argv[1], 'rb'))[0]['trail']; B = problems2(T, 'q'); t0 = time.time(); sol, late = solve2(B, RD, OC, K, L, t, LV, parts); print(f'two passes, channel {RD},{OC}, K {K}: {len(sol)} solutions in alignments {sorted({s[0] for s in sol})}; late parts {late}; {time.time()-t0:.0f} s', flush=True); pickle.dump(sol, open(f'two_{RD}_{OC}.pkl', 'wb'))
