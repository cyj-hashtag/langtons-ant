"""lawtest.py n width t : which random trails can be crossed by a wall going west?  Writes the raw data for analysis"""
import sys, random, time; from west import *
n, w, t, seed = map(int, sys.argv[1:5]); R = random.Random(seed); I = [dict(trail=sorted((d, y) for d in range(w) for y in (0, 1) if R.random() < .5)) for _ in range(n)]; I = [it for it in I if len(it['trail']) > 1]; t0 = time.time(); J = []; d = tempfile.mkdtemp(prefix='lt', dir='/dev/shm'); from fam2 import blocks
for i, it in enumerate(I):
    for nm, b, l, Ts, r in blocks(it['trail'], f't{i}'): J.append((i, nm, b, l))
def one(j):
    i, nm, b, lo = j; f = f'{d}/{nm}.txt'; open(f, 'w').write(b)
    try: o = subprocess.run(['./wave', f, '60', '4', '0', '900', '4', '0', '2'], capture_output=True, text=True, timeout=t, env=dict(os.environ, RD='5', DS=str(lo - 4), DA=str(lo - 2), KA='2', LV='100000', MAXSOL='1')).stdout; late = 0
    except subprocess.TimeoutExpired: o = ''; late = 1
    os.remove(f); m = re.search(r'    W0 (-?\d+) (-?\d+) (\d) (\w+)', o); return i, nm.split('.')[1], late, (m.group(1), m.group(2), m.group(3), m.group(4)) if m else None
with ThreadPoolExecutor(44) as ex: out = list(ex.map(one, J))
subprocess.run(['rm', '-rf', d]); pickle.dump((I, out), open(f'law_{w}_{seed}.pkl', 'wb')); print(len(I), 'trails', sum(1 for o in out if o[3]), 'crossed alignments of', len(out), 'late', sum(o[2] for o in out), f'{time.time()-t0:.0f} s')
