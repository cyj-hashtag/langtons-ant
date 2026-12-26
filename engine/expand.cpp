// expand: read boards (best T0 T1 nruns t k cells...), add M squares in every way after the end of the best chain, score by wall chain.
// usage: expand in out M W(first wait after T1) W2(wait between new squares) G TE OUTC threads [maxParents] [survivorsFile] [seconds]
#include "core.h"
constexpr int L=3;
struct Par{ int best,t0,t1,nr,t,k; int8_t xy[12][2]; };
struct Res{ int k,best,bestT0,bestT1,nruns,t; int8_t xy[12][2]; };
static int M=1,W=1000,W2=1000,G=900,TE=9000,OUTC=5;
struct Stats{ u64 leaves=0,steps=0,surv=0; u64 hist[60]={0}; };
static std::mutex mu; static FILE*fo,*fs;
struct Lanes{ alignas(64) u8 g[L][4096]; u64 D[L],h[L]; u32 p[L]; int t[L],tl[L]; Ev ev[L]; Res r[L]; bool on[L]; };
static FI void loadLane(Lanes&q,int i,const Node&n){
    const __m512i m=_mm512_set1_epi8(0x3f);
    for(int a=0;a<4096;a+=64) _mm512_store_si512((void*)(q.g[i]+a),_mm512_and_si512(m,_mm512_load_si512((const void*)(n.g+a))));
    q.g[i][n.p]=48; q.D[i]=n.D; q.h[i]=n.hist; q.p[i]=n.p; q.t[i]=n.t; q.tl[i]=n.t; q.ev[i]=n.ev; q.on[i]=true;
}
static FI void run32(Lanes&q){
    u64 D0=q.D[0],D1=q.D[1],D2=q.D[2],h0=q.h[0],h1=q.h[1],h2=q.h[2]; u32 p0=q.p[0],p1=q.p[1],p2=q.p[2]; u8*g=q.g[0];
#define ST(j) { u32 c=g[j*4096+p##j]; g[j*4096+p##j]=(u8)(c^32); D##j=ror64(D##j,c); h##j=h##j*2+(c>>5); p##j=(p##j+(u32)D##j)&GM; }
#define CK(j) { u32 w=(u32)h##j; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) onMatch(q.ev[j],i,D##j,q.t[j]+s); }
    for(int s=4;s<=32;s+=4){ ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) CK(0)CK(1)CK(2) }
    q.D[0]=D0;q.D[1]=D1;q.D[2]=D2;q.h[0]=h0;q.h[1]=h1;q.h[2]=h2;q.p[0]=p0;q.p[1]=p1;q.p[2]=p2; q.t[0]+=32;q.t[1]+=32;q.t[2]+=32;
}
struct Gen{ std::vector<Node> st; int depth,base,K,tmin; int8_t xy[12][2]; int ts[12];
    bool advance(int i){ Node&n=st[i];
        for(;;){ int lim=i==base?tmin+W:ts[i-1]+W2; if(n.t>lim) return false; if(!(n.g[n.p]&128) && n.t>=tmin) return true; stepNode(n); } }
    bool next(Lanes&q,int lane){
        while(depth>=base){
            if(advance(depth)){ Node&n=st[depth];
                xy[depth][0]=(int8_t)n.x; xy[depth][1]=(int8_t)n.y;
                if(depth==K-1){ loadLane(q,lane,n); Res&r=q.r[lane]; r.k=K; memcpy(r.xy,xy,sizeof xy); stepNode(n); return true; }
                ts[depth]=n.t; copyNode(st[depth+1],n); st[depth+1].g[n.p]=48; stepNode(n); stepNode(st[depth+1]); depth++;
            } else depth--;
        } return false; }
};
static void pr(FILE*f,const Res&r){ fprintf(f,"%d %d %d %d %d %d",r.best,r.bestT0,r.bestT1,r.nruns,r.t,r.k); for(int a=0;a<r.k;a++) fprintf(f," %d,%d",r.xy[a][0],r.xy[a][1]); fputc('\n',f); }
int main(int ac,char**av){
    FILE*fi=fopen(av[1],"r"); fo=fopen(av[2],"w"); M=atoi(av[3]);W=atoi(av[4]);W2=atoi(av[5]);G=atoi(av[6]);TE=atoi(av[7]);OUTC=atoi(av[8]); int nt=atoi(av[9]);
    size_t maxp=ac>10?strtoull(av[10],0,10):(size_t)-1; fs=ac>11?fopen(av[11],"a"):nullptr; double tlim=ac>12?atof(av[12]):1e18;
    std::vector<Par> P; { char b[1024]; while(P.size()<maxp && fgets(b,1024,fi)){ Par p; int n=0,o=0; if(sscanf(b,"%d %d %d %d %d %d%n",&p.best,&p.t0,&p.t1,&p.nr,&p.t,&p.k,&n)<6) continue; o=n; for(int a=0;a<p.k;a++){ int x,y; sscanf(b+o," %d,%d%n",&x,&y,&n); o+=n; p.xy[a][0]=(int8_t)x;p.xy[a][1]=(int8_t)y; } P.push_back(p);} }
    std::atomic<size_t> nx{0}; std::vector<Stats> SS(nt); std::vector<std::thread> th; auto t0=std::chrono::steady_clock::now(); std::atomic<bool> stop{false};
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{
        Stats&S=SS[w]; std::vector<Res> out,sv; Lanes*q=(Lanes*)_mm_malloc(sizeof(Lanes),64); new(q)Lanes; Gen g; g.st.resize(13);
        for(;;){ size_t id=nx++; if(id>=P.size()||stop) break; const Par&p=P[id];
            if(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>tlim){ stop=true; break; }
            Node&n=g.st[p.k]; initNode(n); for(int a=0;a<p.k;a++){ n.g[(((p.xy[a][1]+32)&63)<<6)|((p.xy[a][0]+32)&63)]=48; g.xy[a][0]=p.xy[a][0]; g.xy[a][1]=p.xy[a][1]; }
            g.base=p.k; g.K=p.k+M; g.depth=p.k; g.tmin=p.t1-28; while(n.t<g.tmin) stepNode(n);
            int act=0; for(int i=0;i<L;i++){ q->on[i]=false; if(g.next(*q,i)) act++; else { memset(q->g[i],16,4096); q->p[i]=P0; q->D[i]=DN; q->h[i]=0x5555555555555555ull; q->t[i]=0; } }
            while(act){ run32(*q);
                for(int i=0;i<L;i++) if(q->on[i]){ int ref=q->ev[i].lastT>q->tl[i]?q->ev[i].lastT:q->tl[i]; bool lng=q->t[i]>TE;
                    if(q->t[i]-ref>G || lng){ S.leaves++; S.steps+=q->t[i]-q->tl[i]; Ev&e=q->ev[i]; S.hist[e.best>59?59:e.best]++;
                        if(e.best>=OUTC||lng){ Res r=q->r[i]; r.best=e.best; r.bestT0=e.bestT0; r.bestT1=e.bestT1; r.nruns=e.nruns; r.t=q->t[i]; if(e.best>=OUTC) out.push_back(r); if(lng){ S.surv++; sv.push_back(r);} }
                        q->on[i]=false; if(!g.next(*q,i)) act--; } } }
            if(out.size()>500||sv.size()){ std::lock_guard<std::mutex> l(mu); for(auto&r:out) pr(fo,r); out.clear(); if(fs){ for(auto&r:sv) pr(fs,r); fflush(fs);} sv.clear(); }
        }
        { std::lock_guard<std::mutex> l(mu); for(auto&r:out) pr(fo,r); } _mm_free(q);
    });
    for(auto&x:th) x.join(); Stats T; for(auto&s:SS){ T.leaves+=s.leaves;T.steps+=s.steps;T.surv+=s.surv; for(int i=0;i<60;i++)T.hist[i]+=s.hist[i]; }
    double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
    printf("M=%d parents=%zu/%zu leaves=%llu steps=%.4g (%.0f/leaf) time=%.1fs rate=%.3g long=%llu\n",M,std::min((size_t)nx,P.size()),P.size(),T.leaves,(double)T.steps,(double)T.steps/(T.leaves?T.leaves:1),e,T.steps/e,T.surv);
    printf("  chain:"); for(int i=0;i<60;i++) if(T.hist[i]) printf(" %d:%llu",i,T.hist[i]); printf("\n"); fclose(fo); if(fs) fclose(fs);
}
