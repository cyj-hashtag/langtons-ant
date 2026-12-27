import sys, pickle; from cross import *
F = pickle.load(open(sys.argv[1], 'rb')); W = walls('t', 0)[0]; B = []
for q in F:
    T = tr(q['trail']); m = T.mid()
    for a in range(4):
        if (a - m) % 2 == 0: B.append(block(f"x{q['id']}_{a}", 1, (2, 2), T.shift(a - m, 0), [(W, 0)]))
open('/dev/shm/cs.txt', 'w').write(''.join(B)); print(subprocess.run(['./wave', '/dev/shm/cs.txt', '0', '2', '0', '1500', '99'], capture_output=True, text=True).stdout[-1500:])
