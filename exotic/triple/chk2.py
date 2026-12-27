from cross_a import *
def ends(b, K, RD, OC, DS=None, KA=None, L=900):
    open('/dev/shm/c2.txt', 'w').write(b); e = dict(os.environ, RD=str(RD), STEPS='1'); 
    if DS is not None: e['DS'] = str(DS)
    try: o = subprocess.run(['./wavef', '/dev/shm/c2.txt', str(K), '2', '0', str(L), str(OC)], capture_output=True, text=True, env=e, timeout=15); return (o.stdout + o.stderr).replace('\n', ' | ')[:330]
    except subprocess.TimeoutExpired: return 'time'
WA, X = Q['WA'], Q['X']; O = Q['O']
for extra, nm in (('', 'nothing'), (V * 3, '3 V'), (V * 3 + X, '3 V + crossing'), (V * 3 + X + WA[len(X):len(X) + 200], '+ 200 turns of the head'), (V * 3 + WA, 'all of A')):
    b, _ = problem(2, 3, corner=O); l = b.split('\n'); l[1] = l[1] + extra; b = '\n'.join(l)
    for K, RD, OC in ((0, 14, 40), (0, 0, 99)): print(nm, '| K', K, 'RD', RD, 'OC', OC, '->', ends(b, K, RD, OC))
