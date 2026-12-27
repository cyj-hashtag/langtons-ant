"""steep.py : climbs of any height for a lap that has nobody inside: a defect of the top wall with b copies of the steep unit (30 turns, step (-1,5))"""
from parts import *
E = pickle.loads(lzma.open(T3 + 'data/wd54.pkl.xz').read()); by = {}
for e in E: by.setdefault((e['turns'], e['move']), e['word'])
def unit():
    """98 + 30 b turns: u + S*b + v"""
    e0 = by[98, (-9, 1)]; e1 = by[128, (-10, 6)]; e2 = by[158, (-11, 11)]
    for i in range(98, -1, -1):
        if e1[:i] == e0[:i] and e1[i + 30:] == e0[i:]:
            s = e1[i:i + 30]
            if e0[:i] + s * 2 + e0[i:] == e2: return e0[:i], s, e0[i:]
U, SS, Vv = unit(); E120 = by[120, (-12, 0)]
def climb1(b): return U + SS * b + Vv            # moves (-9-b, 1+5b)
def okalone(w):
    P = path(before((0, 0, 0), V * 24), V * 24 + w + V * 24); return consistent([P], S)
if __name__ == '__main__':
    print('unit', len(U), SS, len(Vv)); 
    for b in (0, 1, 2, 5, 9, 14, 20): w = climb1(b); print('b', b, len(w), 'turns, moves', disp(w, 0), 'wrong readings', okalone(w))
    w = E120[:22] + climb1(6); print('with 22 turns in front', disp(w, 0), okalone(w)); w = climb1(4) + V * 2 + climb1(3); print('two climbs', disp(w, 0), okalone(w))
