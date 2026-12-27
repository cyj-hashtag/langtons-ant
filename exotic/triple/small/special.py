"""special.py : shortens the two parts at the crossing of the double spiral.  Part A (after 33 copies of V): crossing, head, slanted wall x 9.  Part B: head, slanted wall x 10, crossing"""
import sys, pickle, lzma, itertools, time; from ring2 import *; from inner import ends; sys.path.insert(0, T3)
from ring1 import runs, disp
seg, h0 = pickle.load(open('step1.pkl', 'rb')); WA = seg[1][2]; WB = seg[5][2]; I = pickle.load(open('inner.pkl', 'rb')); uJ = I['J'][0]
T = uJ[300:398]; assert uJ[300:300 + 98 * 10] == T * 10
def where(w):
    """longest stretch with period 98"""
    best = (0, 0); i = 98
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[j - 98]: j += 1
        if j - i > best[1] - best[0] and j - i > 98: best = (i - 98, j)
        i = j + 1
    return best
a, b = where(WA); c, d = where(WB); e, f = where(uJ); print('A: head and crossing', a, 'slanted', (b - a) / 98, 'rest', len(WA) - b, '| B: head', c, 'slanted', (d - c) / 98, 'crossing', len(WB) - d, '| J: head', e, 'slanted', (f - e) / 98, 'rest', len(uJ) - f)
n = next(k for k in range(200, 0, -1) if uJ[:k] == WB[:k]); print('J and B begin alike for', len([1 for x, y in zip(itertools.takewhile(lambda z: z[0] == z[1], zip(uJ, WB)), range(10**6))]), 'turns'); s = WA.find(uJ[20:220]); print('the head of J begins in A at turn', s - 20)
print('moves: A', disp(WA, 0), 'B', disp(WB, 0), 'J', disp(uJ, 0))
pickle.dump(dict(a=a, b=b, c=c, d=d, e=e, f=f, s=s - 20, WA=WA, WB=WB, uJ=uJ), open('parts.pkl', 'wb'))
