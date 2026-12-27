import sys, pickle, time; from channel import *
src, RD, OC, L = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); T = pickle.load(open(src + '.pkl', 'rb'))[0]['trail']; B, meta = problems(T, src); DS = min(m[1] for m in meta.values()) - 4
def one(a):
    i, K = a; f = f'/dev/shm/gr{src}{i}_{K}_{RD}_{OC}.txt'; open(f, 'w').write(B[i]); p = subprocess.Popen(['./wave', f, str(K), '4', '0', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(DS), LV='1000', STEPS='1')); t = time.time()
    try: o = p.communicate(timeout=float(sys.argv[5]))[0]
    except subprocess.TimeoutExpired: p.kill(); p.communicate(); return i, K, 'time', 0
    os.remove(f); return i, K, re.search(r'steps (\S+)', o).group(1), o.count('  SOL')
J = [(i, K) for i in range(len(B)) for K in (5, 10, 15, 20, 25, 30, 35, 40, 50, 60)]
with ThreadPoolExecutor(40) as ex: R = list(ex.map(one, J))
for i in range(len(B)): print(src, 'alignment', list(meta)[i], ' '.join(f'K{K}:{s}' + (f'({n} sol)' if n else '') for j, K, s, n in R if j == i))
