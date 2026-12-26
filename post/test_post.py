# runs the code block of comment.md exactly as posted, compares the pictures in it with fresh ones, and counts characters
import re,subprocess,sys,io,time
t=io.open('D:/LangtonsAnt/post/comment.md',encoding='utf-8').read()
code=re.search(r'```python\n(.*?)```',t,re.S).group(1); io.open('D:/LangtonsAnt/post/_posted.py','w',encoding='utf-8').write(code)
s=time.time(); r=subprocess.run([sys.executable,'D:/LangtonsAnt/post/_posted.py'],capture_output=True,text=True); print('code block prints:',r.stdout.strip(),r.stderr.strip()[-300:],'(%.1f s)'%(time.time()-s))
# does the check notice a wrong claim?  same code with a wrong period, a missing column, an even L
for name,a,b in (('period + 4','16 * L + 32','16 * L + 36'),('no column','for k in range(column)','for k in range(0)'),('even L','range(5, 102, 2)','range(6, 102, 2)')):
    assert a in code; q=subprocess.run([sys.executable,'-c',code.replace(a,b)],capture_output=True,text=True); print('control, %s:'%name,'rejected' if q.returncode else 'ACCEPTED')
pics=re.search(r'`A` is the ant:\n\n```\n(.*?)```',t,re.S).group(1).split('\n')[:-1]
DX=(0,1,0,-1);DY=(1,0,-1,0); L=5; food={(1-L,4*k) for k in range(12)}; b={(x,-1) for x in range(2-L,2)}|{(-L,-1),(0,0),(1,0)}|food; x=y=h=0; cols=[]
for c in range(3):
    cols.append([''.join('A' if (i,j)==(x,y) else ('o' if (i,j) in food and j>=4*c else '#') if (i,j) in b else '.' for i in range(-L-1,4)) for j in range(12,-3,-1)])
    for _ in range(112):
        if (x,y) in b: b.remove((x,y)); h=(h-1)%4
        else: b.add((x,y)); h=(h+1)%4
        x+=DX[h]; y+=DY[h]
print('pictures as posted are right:',['   '.join(r) for r in zip(*cols)]==pics, len(pics),'rows')
vis=re.sub(r'<details>.*?</details>','',t,flags=re.S); print('characters:',len(t),'visible without the folded code:',len(vis)); print('links:',re.findall(r'\]\((.*?)\)',t)); print('non-ascii:',ascii(sorted(set(ch for ch in t if ord(ch)>127))))
print('names that would be pinged:',re.findall(r'(?<![\w/])@\w+',re.sub(r'```.*?```','',t,flags=re.S)))
