// exhaustive enumeration of all boards with exactly K squares, each met first at t<=TM (and wait<=WM); leaf evaluation by wall chains
#include "core.h"
constexpr int L=3;                 // interleaved lanes
struct Res{ int k; int best,bestT0,bestT1,nruns,t; int8_t xy[12][2]; };
static int K=4,TM=1000,WM=100000,G=900,TE=9000,OUTC=3; 
struct Stats{ u64 leaves=0,steps=0; u64 hist[40]={0}; };
static std::mutex mu; static FILE*fo; 
struct Lanes{
    alignas(64) u8 g[L][4096];
    u64 D[L],h[L]; u32 p[L]; int t[L],tl[L]; Ev ev[L]; Res r[L]; bool on[L];
};
static FI void loadLane(Lanes&q,int i,const Node&n){
    const __m512i m=_mm512_set1_epi8(0x3f);
    for(int a=0;a<4096;a+=64) _mm512_store_si512((void*)(q.g[i]+a),_mm512_and_si512(m,_mm512_load_si512((const void*)(n.g+a))));
    q.g[i][n.p]=48; q.D[i]=n.D; q.h[i]=n.hist; q.p[i]=n.p; q.t[i]=n.t; q.tl[i]=n.t; q.ev[i]=n.ev; q.on[i]=true;
}
static FI void run32(Lanes&q){
    u64 D0=q.D[0],D1=q.D[1],D2=q.D[2],h0=q.h[0],h1=q.h[1],h2=q.h[2]; u32 p0=q.p[0],p1=q.p[1],p2=q.p[2];
    u8*g=q.g[0];
#define ST(j) { u32 c=g[j*4096+p##j]; g[j*4096+p##j]=(u8)(c^32); D##j=ror64(D##j,c); h##j=h##j*2+(c>>5); p##j=(p##j+(u32)D##j)&GM; }
#define CK(j) { u32 w=(u32)h##j; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) onMatch(q.ev[j],i,D##j,q.t[j]+s); }
    for(int s=4;s<=32;s+=4){
        ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) ST(0)ST(1)ST(2)
        CK(0)CK(1)CK(2)
    }
    q.D[0]=D0;q.D[1]=D1;q.D[2]=D2;q.h[0]=h0;q.h[1]=h1;q.h[2]=h2;q.p[0]=p0;q.p[1]=p1;q.p[2]=p2;
    q.t[0]+=32;q.t[1]+=32;q.t[2]+=32;
}
struct Gen{                        // DFS generator below a fixed first-two-squares prefix
    std::vector<Node> st; int depth,base; int xs[12],ys[12],ts[12]; 
    // st[i] = walk with i squares placed; advance level K-1 for leaves
    bool advance(int i){           // move st[i] to its next unvisited cell; false if exhausted
        Node&n=st[i]; int tl=i?ts[i-1]:0;
        for(;;){ if(n.t>TM || n.t-tl>WM) return false; if(!(n.g[n.p]&128)) return true; stepNode(n); }
    }
    bool next(Lanes&q,int lane){
        while(depth>=base){
            if(advance(depth)){
                Node&n=st[depth];
                if(depth==K-1){
                    loadLane(q,lane,n); Res&r=q.r[lane]; r.k=K;
                    for(int a=0;a<K-1;a++){r.xy[a][0]=(int8_t)xs[a]; r.xy[a][1]=(int8_t)ys[a];}
                    r.xy[K-1][0]=(int8_t)n.x; r.xy[K-1][1]=(int8_t)n.y;
                    stepNode(n); return true;
                }
                xs[depth]=n.x; ys[depth]=n.y; ts[depth]=n.t;
                copyNode(st[depth+1],n); st[depth+1].g[n.p]=48; 
                stepNode(n); stepNode(st[depth+1]); depth++;
            } else depth--;
        }
        return false;
    }
};
static void finish(Lanes&q,int i,Stats&S,std::vector<Res>&out){
    S.leaves++; S.steps+=q.t[i]-q.tl[i]; Ev&e=q.ev[i]; int b=e.best>39?39:e.best; S.hist[b]++;
    if(e.best>=OUTC){ Res r=q.r[i]; r.best=e.best; r.bestT0=e.bestT0; r.bestT1=e.bestT1; r.nruns=e.nruns; r.t=q.t[i]; out.push_back(r); }
}
static void flush(std::vector<Res>&o){ std::lock_guard<std::mutex> l(mu); for(auto&r:o){ fprintf(fo,"%d %d %d %d %d %d",r.best,r.bestT0,r.bestT1,r.nruns,r.t,r.k); for(int a=0;a<r.k;a++) fprintf(fo," %d,%d",r.xy[a][0],r.xy[a][1]); fputc('\n',fo);} o.clear(); fflush(fo); }
int main(int ac,char**av){
    // exh K TM WM G TE OUTC file [threads] [sampleMod sampleRem]
    K=atoi(av[1]);TM=atoi(av[2]);WM=atoi(av[3]);G=atoi(av[4]);TE=atoi(av[5]);OUTC=atoi(av[6]); fo=fopen(av[7],"w");
    int nt=ac>8?atoi(av[8]):16; int sm=ac>9?atoi(av[9]):1, sr=ac>10?atoi(av[10]):0;
    int B=K>=3?2:0;                 // squares fixed per task
    struct Task{int t1,t2;}; std::vector<Task> tasks;
    if(B==0) tasks.push_back({-1,-1});
    else { // enumerate (t1,t2)
        std::vector<Node> v(2); initNode(v[0]); int tl=0;
        while(v[0].t<=TM && v[0].t-tl<=WM){ if(!(v[0].g[v[0].p]&128)){ int t1=v[0].t; copyNode(v[1],v[0]); v[1].g[v[1].p]=48; stepNode(v[1]);
              while(v[1].t<=TM && v[1].t-t1<=WM){ if(!(v[1].g[v[1].p]&128)) tasks.push_back({t1,v[1].t}); stepNode(v[1]); } }
            stepNode(v[0]); }
    }
    // shuffle deterministic, for sampling
    { u64 s=88172645463325252ull; for(size_t i=tasks.size();i>1;i--){ s^=s<<13;s^=s>>7;s^=s<<17; std::swap(tasks[i-1],tasks[s%i]); } }
    std::atomic<size_t> nx{0}; std::vector<Stats> SS(nt); std::vector<std::thread> th; auto t0=std::chrono::steady_clock::now();
    std::atomic<u64> tl{0},ts{0};
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{
        Stats&S=SS[w]; std::vector<Res> out; Lanes*q=(Lanes*)_mm_malloc(sizeof(Lanes),64); new(q)Lanes; Gen g; g.st.resize(K+1);
        for(;;){ size_t id=nx++; if(id>=tasks.size()) break; if((int)(id%sm)!=sr) continue;
            initNode(g.st[0]); g.base=0; g.depth=0;
            if(B==2){ Node&a=g.st[0]; while(a.t<tasks[id].t1) stepNode(a); g.xs[0]=a.x;g.ys[0]=a.y;g.ts[0]=a.t; copyNode(g.st[1],a); g.st[1].g[a.p]=48; stepNode(g.st[1]);
                Node&b=g.st[1]; while(b.t<tasks[id].t2) stepNode(b); g.xs[1]=b.x;g.ys[1]=b.y;g.ts[1]=b.t; copyNode(g.st[2],b); g.st[2].g[b.p]=48; stepNode(g.st[2]); g.base=2; g.depth=2; }
            int act=0; for(int i=0;i<L;i++){ q->on[i]=false; if(g.next(*q,i)) act++; else { memset(q->g[i],16,4096); q->p[i]=P0; q->D[i]=DN; q->h[i]=0x5555555555555555ull; q->t[i]=0; } }
            u64 l0=S.leaves,s0=S.steps;
            while(act){ run32(*q);
                for(int i=0;i<L;i++) if(q->on[i]){ int ref=q->ev[i].lastT>q->tl[i]?q->ev[i].lastT:q->tl[i];
                    if(q->t[i]-ref>G || q->t[i]>TE){ finish(*q,i,S,out); q->on[i]=false; if(!g.next(*q,i)) act--; } } }
            if(out.size()>200) flush(out);
            tl+=S.leaves-l0; ts+=S.steps-s0;
            if(w==0){ static auto lastp=t0; auto now=std::chrono::steady_clock::now(); if(std::chrono::duration<double>(now-lastp).count()>20){ lastp=now; double e=std::chrono::duration<double>(now-t0).count(); fprintf(stderr,"  %zu/%zu tasks, %.3g leaves, %.3g steps/s, %.0fs\n",(size_t)nx,tasks.size(),(double)tl,(double)ts/e,e); } }
        }
        flush(out); _mm_free(q);
    });
    for(auto&x:th) x.join(); Stats T; for(auto&s:SS){ T.leaves+=s.leaves;T.steps+=s.steps; for(int i=0;i<40;i++)T.hist[i]+=s.hist[i]; }
    double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
    printf("K=%d TM=%d tasks=%zu leaves=%llu steps=%.4g (%.0f/leaf) time=%.1fs rate=%.3g steps/s\n",K,TM,tasks.size(),T.leaves,(double)T.steps,(double)T.steps/T.leaves,e,T.steps/e);
    for(int i=0;i<40;i++) if(T.hist[i]) printf("  chain %d: %llu  (%.3g)\n",i,T.hist[i],(double)T.hist[i]/T.leaves);
    fclose(fo);
}
