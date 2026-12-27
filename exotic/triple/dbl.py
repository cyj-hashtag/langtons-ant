"""dbl.py : pictures and trails taken from the double spiral of 404RubberDuck (upper right corner)"""
import sys, pickle; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as c
import numpy as np
from patch import Trail
sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]
def board_at(step):
    a = c.Ant(sq); a.run(step); return a.b, a.pose()
if __name__ == '__main__':
    # outer pass over the upper right corner begins at step 292135 + 107*32 = 295559 (wall north from (272,-453) to (272,-25)); look just before it
    b, pose = board_at(294500); print('ant', pose, 'black', len(b))
    X0, X1, Y0, Y1 = 222, 285, -45, 35
    for y in range(Y1, Y0 - 1, -1): print('%4d ' % y + ''.join('#' if (x, y) in b else '.' for x in range(X0, X1 + 1)))
