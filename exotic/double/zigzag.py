# What is the zigzag in the inner corner of the double spiral?  Find the repeating word inside J, its step, and the squares it leaves behind.
words = dict(l.split() for l in open('D:/LangtonsAnt/sources/two-lap-spiral/words.txt')) if False else {}
import sys; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as c
sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]
N = 330000; tr = c.Ant(sq).run(N); pos = c.path(tr, (0, 0, 0))[0]; s0 = 279061 + 65 * 32; J = tr[s0:s0 + 1641]; W = ''.join('L' if t else 'R' for t in J)
best = []
for p in range(4, 200, 2):
    run = m = 0; end = 0
    for i in range(p, len(W)):
        run = run + 1 if W[i] == W[i - p] else 0
        if run > m: m, end = run, i
    best.append((m, p, end - m - p + 1, end + 1))
best.sort(reverse=True); print('longest repeats (length, period, from, to):', best[:4])
m, p, a, b = best[0]; P = pos[s0 + a:s0 + b]; print('period', p, 'word', W[a:a + p], 'step per period', (P[p][0] - P[0][0], P[p][1] - P[0][1]), 'copies', (b - a) / p); print('before:', a, 'turns, moves', (pos[s0 + a][0] - pos[s0][0], pos[s0 + a][1] - pos[s0][1]), ' after:', 1641 - b, 'turns, moves', (pos[s0 + 1641][0] - pos[s0 + b][0], pos[s0 + 1641][1] - pos[s0 + b][1]))
print('head', W[:a]); print('tail', W[b:])
