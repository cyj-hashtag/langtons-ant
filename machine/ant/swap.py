# swap.py key : move the first waiting queue line that contains key directly after the running line
import sys
p='/hy-tmp/ant/'; q=open(p+'queue.txt').read().rstrip('\n').split('\n'); n=int(open(p+'runs/queue.pos').read()); i=next(i for i in range(n+1,len(q)) if sys.argv[1] in q[i]); l=q.pop(i); q.insert(n+1,l); open(p+'queue.txt','w').write('\n'.join(q)+'\n'); print('running:',q[n][:80]); [print('  next:',x[:90]) for x in q[n+1:n+5]]
