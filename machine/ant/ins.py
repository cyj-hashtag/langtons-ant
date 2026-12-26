# ins.py : insert the lines of ins.txt right after the queue line that is running now
import re
p='/hy-tmp/ant/'; q=open(p+'queue.txt').read().rstrip('\n').split('\n'); n=int(open(p+'runs/queue.pos').read()); L=[l for l in open(p+'ins.txt').read().replace('\r','').split('\n') if l.strip()]
q=q[:n+1]+L+q[n+1:]; open(p+'queue.txt','w').write('\n'.join(q)+'\n'); print('running line',n+1,'| next:'); [print('  ',l[:120]) for l in q[n+1:n+6]]
