"""random dense trails with period (2,2) of several widths, one wall going west"""
import sys, random
from lab import walls
from patch import Trail
from wprob import block
R = random.Random(5); W = walls('t', 0)[0]
for w in (4, 8, 12, 16, 24, 32):
    f = open(f'rp{w}.txt', 'w')
    for i in range(300): f.write(block(f'w{w}_{i}', 1, (2, 2), Trail({(d + y + i % 4, y) for d in range(w) for y in (0, 1) if R.random() < .5}, 2), [(W, 0)]))
    f.close()
