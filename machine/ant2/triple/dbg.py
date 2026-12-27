from jx import *
c4 = X.Q['c4']; env = dict(SITM='4', SUCCM='200', SETM='4', SETG='1000', ITAB='22', RDB='9')
for nm, cl in (('climb1', CL[1]), ('climb1+T', CL[1] + T98), ('climb2', CL[2]), ('climb5', CL[5])):
    b, lo, B = xproblem(30, c4, cl, 1, RD=5); PB = path(*B); ok = consistent([PB], S); sol, end, P, lo2, B2 = runx(30, c4, 5, 7, 5, 4, 10, 4, 22, 1, climb=cl, env=env, tag='d', left=-8); print(nm, len(cl), 'B alone', ok, 'start', B[0], '| end:', end[:300].replace('\n', ' '), '| reached', min(P, default=None)); l = b.split('\n'); print('    A', l[1][:20], ' arrivals on diagonal', l[3].split()[-1], ' B starts on diagonal', B[0][0] - B[0][1])
