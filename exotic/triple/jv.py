"""jv.py out.txt : leaves the inner lap J (in the trail of O) at every first reading of its head and of the first copies of the slanted wall"""
import pickle, sys
from variants import tickets
from sols import consistent
P = pickle.load(open('oj.pkl', 'rb'))[1]; T = pickle.load(open('o1.pkl', 'rb'))[0]['trail']; bad, tot = consistent([P], (2, 2), T); print('J in the trail of O: wrong readings', bad, 'of', tot)
t = tickets(P, 'J', y0=-104, medium=T, after=lambda p: p[1] > -60, upto=lambda p: p[0] > -60); open(sys.argv[1], 'w').write(''.join(t)); print(len(t), 'exits')
