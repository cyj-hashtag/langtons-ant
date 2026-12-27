from cross_a import *
b, _ = problem(16, 3); open('/dev/shm/g3.txt', 'w').write(b); dc = pX[0] - pX[1]
def one(a):
    RD, OC, K = a; e = dict(os.environ, RD=str(RD), STEPS='1', DS=str(dc - 26), LV='100000')
    p = subprocess.Popen(['./wavef', '/dev/shm/g3.txt', str(K), '4', '0', '900', str(OC), '0', '2'], stdout=subprocess.PIPE, text=True, env=e)
    try: o = p.communicate(timeout=20)[0]; m = re.search(r'steps (\S+)', o); return a, (m.group(1) if m else '?') + (' SOL' if 'SOL' in o else '')
    except subprocess.TimeoutExpired: p.kill(); o = p.communicate()[0]; return a, 'time' + (' SOL' if 'SOL' in o else '')
J = [(rd, oc, k) for rd in (8, 10, 14) for oc in (24, 28, 32, 40) for k in (4, 8, 60)]
with ThreadPoolExecutor(40) as ex: R = dict(ex.map(one, J))
for rd in (8, 10, 14): print('RD', rd, ' '.join(f'{oc}/{k}:{R[rd, oc, k]}' for oc in (24, 28, 32, 40) for k in (4, 8, 60)))
