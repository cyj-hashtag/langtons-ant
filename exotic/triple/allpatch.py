"""all trails with period (2,2) inside a strip of `w` diagonals (2 squares per diagonal), in front of one wall going west"""
import sys, itertools
from lab import walls
from patch import Trail
from wprob import block
w = int(sys.argv[1]); out = open(sys.argv[2], 'w'); W = walls('t', 0)[0]; cells = [(x, y) for d in range(w) for y in (0, 1) for x in (d + y,)]; n = 0
for a in range(4):                                    # position along the wall modulo 4 (parity is part of the square's own coordinates)
    for m in range(1, 1 << len(cells)):
        c = [cells[i] for i in range(len(cells)) if m >> i & 1]
        if min(x - y for x, y in c) != 0: continue   # first diagonal occupied
        T = Trail({(x + a, y) for x, y in c}, 2); out.write(block(f'a{a}m{m}', 1, (2, 2), T, [(W, 0)])); n += 1
print(n, 'trails')
