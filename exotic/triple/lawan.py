import pickle, collections, itertools, sys
I, out = pickle.load(open(sys.argv[1] if len(sys.argv) > 1 else 'law_10_1.pkl', 'rb'))
def quad(c, s=2):
    """parity of the number of pairs of squares of the periodic trail, one strictly to the upper left of the other, per period"""
    n = 0; P = [(d + y, y) for d, y in c]
    for x, y in P:
        for a, b in P:
            for j in range(-40, 41):
                if a + 2 * j < x and b + 2 * j > y: n += 1
    return n % 2
rows = []
for i, k, late, ok in out:
    c = I[i]['trail']; f = [0, 0, 0, 0]
    for d, y in c: f[(d % 2) * 2 + y] += 1
    rows.append((k, tuple(v % 2 for v in f), quad(c), sum(d * 0 + 1 for d, y in c) % 4, sum(d for d, y in c) % 4, ok is not None))
def table(key, name):
    T = collections.defaultdict(lambda: [0, 0])
    for r in rows: T[key(r)][0] += 1; T[key(r)][1] += r[5]
    v = sorted(T.items(), key=lambda z: z[1][1] / z[1][0]); print(name, '| lowest:', ' '.join(f'{k}:{b}/{a}' for k, (a, b) in v[:6]), '| highest:', ' '.join(f'{k}:{b}/{a}' for k, (a, b) in v[-3:]))
table(lambda r: r[1], 'parities'); table(lambda r: r[2], 'pairs'); table(lambda r: (r[1], r[2]), 'parities+pairs'); table(lambda r: (r[0], r[1]), 'alignment+parities'); table(lambda r: (r[0], r[1], r[2]), 'alignment+parities+pairs'); table(lambda r: (r[1], r[3]), 'parities+number mod 4')
F = {q['id']: q for q in pickle.load(open('fam.pkl', 'rb'))}
for n in (1, 4, 16):
    c = F[n]['trail']; f = [0, 0, 0, 0]
    for d, y in c: f[(d % 2) * 2 + y] += 1
    print('corner', n, 'parities', tuple(v % 2 for v in f), 'counts', f, 'pairs', quad(c))
c = [z for z in F[1]['trail'] if z[0] > 9]; f = [0] * 4
for d, y in c: f[(d % 2) * 2 + y] += 1
print('O cut to 37:', tuple(v % 2 for v in f), 'pairs', quad(c)); print('all family:', collections.Counter((tuple(sum(1 for d, y in q['trail'] if (d % 2) * 2 + y == j) % 2 for j in range(4)), quad(q['trail'])) for q in F.values()))
