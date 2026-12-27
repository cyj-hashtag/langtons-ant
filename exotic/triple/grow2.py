import sys; from two import *
RD, OC, L, t = map(int, sys.argv[1:5]); T = pickle.load(open('corner.pkl', 'rb'))[0]['trail']; B = problems2(T, 'q'); nm = sys.argv[5] if len(sys.argv) > 5 else 'q.00'
def one(K):
    f = f'/dev/shm/g2_{K}_{RD}_{OC}.txt'; open(f, 'w').write(B[nm][0]); q = subprocess.Popen(['./wave2', f, str(K), '4', '3', str(L), str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=dict(os.environ, RD=str(RD), DS=str(B[nm][2] - 4), DA=str(B[nm][2] - 2), KA='6', LV='100000', STEPS='1'))
    try: o = q.communicate(timeout=t)[0]
    except subprocess.TimeoutExpired: q.kill(); q.communicate(); return K, 'time'
    return K, re.search(r'steps (\S+)', o).group(1) + (' sol' if 'SOL' in o else '')
with ThreadPoolExecutor(20) as ex: print(nm, RD, OC, ' '.join(f'K{k}:{s}' for k, s in ex.map(one, (5, 10, 15, 20, 25, 30, 35, 40, 50, 60, 80, 100))))
