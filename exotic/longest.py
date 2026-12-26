D=[(0,1),(1,0),(0,-1),(-1,0)]; L=24; S=".....#/#...../.....#/.....#/....../....../....../....../##..../.#..../.#..../....../.#....".split('/')
best=[]
for a in range(2,5):
    for c in range(1,6):
        w=len(S[0]); d=len(S)-1-c; b={(x,0) for x in range(L+1)}|{(0,-1),(1,-1)}
        for i in range(1,40): b.add((0 if ((i-1)//2)%2 else 1,i))
        for r,row in enumerate(S):
            for k,ch in enumerate(row):
                p=(L-a+k,d-r); (b.add if ch=='#' else b.discard)(p)
        x,y,h=1,-1,2; cyc=0; since=0; m=L//2; st=[]; t=0
        while cyc<60:
            q=(x,y) in b; (b.discard if q else b.add)((x,y)); h=(h+(3 if q else 1))%4; x+=D[h][0]; y+=D[h][1]; since+=1; t+=1
            if since>9000 or x<-60 or x>L+90 or y>90: break
            if x>m+4 and since%8==0 and all((m+k,-4*(cyc+1)-3) in b for k in(-1,0,1,2)): cyc+=1; st.append(since); since=0
        best.append((cyc,a,c,st,t))
print(max(best))
