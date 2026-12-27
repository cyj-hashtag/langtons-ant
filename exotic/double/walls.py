# Where do the straight walls of successive laps lie?  Position of each V run (32 fixed turns = 4 squares along a wall), lap by lap; and how the black squares are spread.
import sys; sys.path.insert(0, 'D:/LangtonsAnt/tools'); import certify as c, collections
sq = [tuple(map(int, l.replace(',', ' ').split()[:2])) for l in open('D:/LangtonsAnt/sources/two-lap-spiral/board.txt') if l.strip()]
N = 180000; tr = c.Ant(sq).run(N); pos = c.path(tr, (0, 0, 0))[0]
runs = [(s, n) for s, n in c.wall_runs(tr) if n >= 8]; side = {(4, 0): 'bottom/top ->', (-4, 0): 'bottom/top <-', (0, 4): 'side up', (0, -4): 'side down'}
last = collections.defaultdict(list)
for s, n in runs:
    if s + 32 * n >= N: continue
    a, b = pos[s], pos[s + 32]; d = (b[0] - a[0], b[1] - a[1]); cells = pos[s:s + 32]
    out = {(4, 0): max, (-4, 0): max, (0, 4): max, (0, -4): max}
    q = [p[1] for p in cells] if d[1] == 0 else [p[0] for p in cells]; name = side.get(d, str(d)); far = max(q, key=abs); last[name].append((s, n, far))
for k, v in last.items():
    print(k, ' (step, copies of V, outermost row or column):'); print('    ', v); print('     change from lap to lap:', [v[i + 1][2] - v[i][2] for i in range(len(v) - 1)])
