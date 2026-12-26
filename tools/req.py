# requirements of each connecting word: first reads (cell -> colour) along the word and the 36 wall steps after it
import collections
V="RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR"; D=[(0,1),(1,0),(0,-1),(-1,0)]
def req(turns,x=0,y=0,h=0,own=None):
    col={} if own is None else dict(own); first=[]
    for i,c in enumerate(turns):
        p=(x,y); need=1 if c=='L' else 0
        if p not in col: first.append((i,p,need))
        elif col[p]!=need: return None
        col[p]=1-need; h=(h+(3 if need else 1))%4; x+=D[h][0]; y+=D[h][1]
    return first,col,(x,y,h)
if __name__=='__main__':
    rows=[]
    for l in open('engine/templates.txt'):
        fe,t,fs,c,inst,w=l.split(); fe,t,fs,c,inst=map(int,(fe,t,fs,c,inst)); w='' if w=='-' else w
        if t not in (0,3) or len(w)>460: continue
        pre=''.join(V[(fe-36+i)%32] for i in range(36))           # the 36 wall steps before the corner are the ant's own work
        r=req(pre); own=r[1]; x,y,h=r[2]
        a=req(w,x,y,h,own)
        if a is None: continue
        b=req(w+''.join(V[(fs+i)%32] for i in range(36)),x,y,h,own)
        nb=sum(z[2] for z in a[0]); nw=len(a[0])-nb; nb2=sum(z[2] for z in b[0]); rows.append((nb2,nb,nw,len(w),'sxbc'[t],inst,c))
    rows.sort(); print('black cells needed (word+wall), in word, white first reads, length, type, starts, uses')
    for r in rows[:40]: print(r)
    v=req(''.join(V[(i)%32] for i in range(36+32)))[0]; one=[z for z in v if z[0]>=36]; print('one extra wall block (32 steps): first reads',len(one),'black needed',sum(z[2] for z in one))
