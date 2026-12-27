"""c4v.py : exits for the path of c4 (corner part only)"""
import pickle; from variants import tickets
F = {q['id']: q for q in pickle.load(open('fam.pkl', 'rb'))}; q = F[4]; P = q['path']; a, b = q['part']; idx = {id(p): j for j, p in enumerate(P)}
t = tickets(P, 'c4', y0=P[a][1] - 40, after=lambda p: idx[id(p)] >= a - 36, upto=lambda p: idx[id(p)] < b + 4); open('c4v.txt', 'w').write(''.join(t)); print(len(t), 'exits', a, b)
