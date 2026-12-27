"""j23.py : the inner lap J behind the narrower corner c4 (trail of 23 squares instead of 39): follow J until the trail differs, then free.  Also: every place where the missing piece can be."""
import pickle
from variants import tickets
from patch import Trail
P = pickle.load(open('oj.pkl', 'rb'))[1]; T39 = pickle.load(open('o1.pkl', 'rb'))[0]['trail']; F = {q['id']: q for q in pickle.load(open('fam.pkl', 'rb'))}
A = {(d, y) for d, y in F[1]['trail']}; print('O trail in its own frame', min(A), max(A)); 
T1 = Trail({(d + y, y) for d, y in F[1]['trail']}, 2); print('same as before:', T1.c == T39.c)
T23 = Trail({(d + y, y) for d, y in F[4]['trail']}, 2); seen = set(); out = []; i0 = next(i for i, p in enumerate(P) if p[1] >= -104 and p[2] % 2 == 0); w = ''.join(p[3] for p in P)
for name, M in (('c4', T23),):
    seen = set()
    for i in range(i0, len(P)):
        u = P[i][:2]
        if u in seen: continue
        seen.add(u)
        if M.at(*u) != T39.at(*u): print(name, ': first difference at turn', i, 'square', u, 'diagonal', u[0] - u[1]); break
    x, y, h, _ = P[i0]; head = f"{len(M.c)} " + ' '.join(f'{a} {b}' for a, b in sorted(M.c)); out.append(f"C J{name} 1 2 2 2 {head}\n{x} {y} {h} {w[i0:i]}\n")
    # and all exits before that point
    cut = i; t = tickets(P[:cut], 'J' + name + 'e', y0=-104, medium=M, after=lambda p: p[1] > -60); out += t; print(len(t), 'exits before it')
open('j23.txt', 'w').write(''.join(out))
