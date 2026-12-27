# follow.py CORES.txt OUT.txt [HMAX] : for every beginning of five squares (one per line) run EVERY completion with three further squares (each up to G1 = 2100 steps after the last one, by step HMAX; walks end at step TE = 12000) on the card, and
# run everything that is still regular at step 12,000 or has a long chain of tidy corners 300,000 steps with the separate plain simulator. Same settings as step 4 of hunt8.py. Beginnings come from near misses with
# many REGULAR corners in a row (one record event of each kind per corner, math/NOTES.md, section 9) that the tidy score of hunt8.py had not followed up.
import subprocess, os, sys, re, time
os.chdir('/hy-tmp/ant'); cores = [l.strip() for l in open(sys.argv[1]) if l.strip()]; OUT = sys.argv[2]; HM = sys.argv[3] if len(sys.argv) > 3 else '5500'; G1 = os.environ.get('G1', '2100'); TE = os.environ.get('TE', '12000'); D = ((0, 1), (1, 0), (0, -1), (-1, 0)); R = 'runs/fo'
def last(s):
    sq = [tuple(map(int, u.split(','))) for u in s.split()]; m = set(sq); bl = set(sq); x = y = h = 0; n = 0
    while m:
        u = (x, y); m.discard(u)
        if u in bl: bl.remove(u); h = (h - 1) % 4
        else: bl.add(u); h = (h + 1) % 4
        x += D[h][0]; y += D[h][1]; n += 1
    return n - 1
def sh(c, env={}, t=1500): return subprocess.run(c, shell=True, env=dict(os.environ, **{k: str(v) for k, v in env.items()}), capture_output=True, text=True, timeout=t).stdout
w = open(OUT, 'a'); total = 0
for c in cores:
    t = time.time(); u = last(c); open(R + '.cores', 'w').write(f'1 1 {u+4} {u} 0 5 {c}\n'); sh(f'rm -f {R}.out*')
    o = sh(f'./gpu/gclose6 {R}.cores 8 {G1} {G1} {R}.out 0 64 9216 10000000 40 /hy-tmp/ant 2>&1', dict(GF=800, GA=450, GR=1200, GTE=TE, HMAX=HM, SL=4, L5=15360, CHUNK=1, MINOUT=7, SCORE=R + '.score'), 3000)
    m = re.findall(r'DONE.*?boards ([0-9.e+]+)', o); n = float(m[-1]) if m else -1; total += max(n, 0); rows = [l.split() for l in open(R + '.out')] if os.path.exists(R + '.out') else []; rows = [f for f in rows if len(f) >= 16]
    top = sorted(((int(f[-2][1:]), int(f[-1][1:]), f) for f in rows), key=lambda z: (-z[0], -z[1])); T = [z for z in top if z[0] >= 6 or z[1] >= 9 or int(z[2][4]) >= int(TE)]; alive = []
    if T:
        open(R + '.cand', 'w').write('\n'.join(' '.join(z[2][:-2]) for z in T) + '\n'); alive = [l for l in sh(f'./engine/verify {R}.cand 300000 6').split('\n') if l.startswith('ALIVE')]
    for z in top:
        if z[0] >= 5 or z[1] >= 9: w.write(' '.join(z[2]) + '\n')
    w.flush(); print(f'{time.strftime("%H:%M:%S")} {c}: last square read at step {u}, {n:.4g} starts, best tidy {top[0][:2] if top else "-"}, run on {len(T)}, ALIVE {len(alive)}, {time.time()-t:.0f} s', flush=True)
    for l in alive: print('ALIVE', l, flush=True); open('runs/hunt8_found.txt', 'a').write(l + '\n')
print(f'finished: {total:.4g} starts', flush=True)
