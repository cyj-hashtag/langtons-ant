import base64, lzma, pickle; from collections import Counter
o = pickle.loads(lzma.decompress(base64.b64decode(open('rests.b64').read())))
def left(c, w): l = c[0][0]; a = tuple(sorted((d - l, y) for d, y in c if d < l + w)); b = tuple(sorted((d - l, 1 - y) for d, y in c if d < l + w)); return min(a, b)
def right(c, w): r = c[-1][0]; a = tuple(sorted((d - r, y) for d, y in c if d > r - w)); b = tuple(sorted((d - r, 1 - y) for d, y in c if d > r - w)); return min(a, b)
pic = lambda e, w: ' / '.join(''.join('#' if (d, y) in e else '.' for d in range(w)) for y in (0, 1))
for f in o:
    for w in (8, 12, 16): c = Counter(left(i['trail'], w) for i in o[f]); print(f, 'left ends of width', w, len(c), 'types', c.most_common(3)[0][1])
    for e, n in Counter(left(i['trail'], 12) for i in o[f]).most_common(12): print('    ', pic(e, 12), n)
I = pickle.load(open('cmp.pkl', 'rb')); print('c4 ', pic(left(I[0]['trail'], 12), 12)); print('O  ', pic(left(I[1]['trail'], 12), 12)); x = pickle.load(open('xtrail.pkl', 'rb')); print('X  ', pic(left(x[0]['trail'], 12), 12)); t = pickle.load(open('t1.pkl', 'rb')); print('T  ', pic(left(t[0]['trail'], 12), 12))
