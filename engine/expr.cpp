// expr: add M squares to each parent in every way after the end of its best regular chain. Regular-chain scoring.
// expr in out M W(first wait) W2(next waits) WT(total window) G TE OUTC threads [seconds] [survivors]
#include "reg.h"
struct Par{ int cb,t0,t1,cv,wall,nr,t,k; int8_t xy[12][2]; };
static int M=1,W=1000,W2=1000,WT=100000,G=900,TE=9000,OUTC=2;
struct Stats{ u64 leaves=0,steps=0,lng=0; u64 hist[60]={0}; };
static std::mutex mu; static FILE*fo,*fs;
struct Gen{ std::vector<RNode> st; int depth,base,K,tmin; int8_t xy[12][2]; int ts[12]; RNode tmp; Res rr[L];
    bool advance(int i){ RNode&n=st[i]; for(;;){ int lim=i==base?tmin+W:ts[i-1]+W2; if(n.t>lim||n.t>tmin+WT) return false; if(!(n.g[n.p]&128)&&n.t>=tmin) return true; rnStep(n); } }
    bool next(Lanes&q,int lane){
        while(depth>=base){ if(advance(depth)){ RNode&n=st[depth]; xy[depth][0]=(int8_t)n.x; xy[depth][1]=(int8_t)n.y;
                if(depth==K-1){ int t0=n.t; rnCopy(tmp,n); tmp.g[n.p]=48; do rnStep(tmp); while(tmp.t&31); ldLane(q,lane,tmp,t0); rr[lane].k=K; memcpy(rr[lane].xy,xy,sizeof xy); rnStep(n); return true; }
                ts[depth]=n.t; rnCopy(st[depth+1],n); st[depth+1].g[n.p]=48; rnStep(n); rnStep(st[depth+1]); depth++;
            } else depth--; } return false; }
};
int main(int ac,char**av){
    FILE*fi=fopen(av[1],"r"); fo=fopen(av[2],"w"); M=atoi(av[3]);W=atoi(av[4]);W2=atoi(av[5]);WT=atoi(av[6]);G=atoi(av[7]);TE=atoi(av[8]);OUTC=atoi(av[9]); int nt=atoi(av[10]); double tlim=ac>11?atof(av[11]):1e18; fs=ac>12?fopen(av[12],"a"):nullptr;
    std::vector<Par> P; { char b[1024]; while(fgets(b,1024,fi)){ Par p; int n=0,o=0; if(sscanf(b,"%d %d %d %d %d %d %d %d%n",&p.cb,&p.t0,&p.t1,&p.cv,&p.wall,&p.nr,&p.t,&p.k,&n)<8) continue; o=n; for(int a=0;a<p.k;a++){ int x,y; sscanf(b+o," %d,%d%n",&x,&y,&n); o+=n; p.xy[a][0]=(int8_t)x;p.xy[a][1]=(int8_t)y; } P.push_back(p);} }
    std::atomic<size_t> nx{0}; std::vector<Stats> SS(nt); std::vector<std::thread> th; auto t0=std::chrono::steady_clock::now(); std::atomic<bool> stop{false};
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ Stats&S=SS[w]; std::vector<Res> out,sv; Lanes*q=(Lanes*)_mm_malloc(sizeof(Lanes),64); Gen*gp=(Gen*)_mm_malloc(sizeof(Gen),64); new(gp)Gen; Gen&g=*gp; g.st.resize(13);
        for(;;){ size_t id=nx++; if(id>=P.size()||stop) break; if(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>tlim){stop=true;break;} const Par&p=P[id];
            RNode&n=g.st[p.k]; rnInit(n); for(int a=0;a<p.k;a++){ n.g[(((p.xy[a][1]+32)&63)<<6)|((p.xy[a][0]+32)&63)]=48; g.xy[a][0]=p.xy[a][0]; g.xy[a][1]=p.xy[a][1]; }
            g.base=g.depth=p.k; g.K=p.k+M; g.tmin=p.t1-3; while(n.t<g.tmin) rnStep(n);
            int act=0; for(int i=0;i<L;i++) if(g.next(*q,i)) act++; else idleLane(*q,i);
            while(act){ run32(*q); for(int i=0;i<L;i++) if(q->on[i]){ int ref=q->v[i].e>q->tl[i]?q->v[i].e:q->tl[i]; bool lg=q->t[i]>TE; if(q->t[i]-ref>G||lg){ S.leaves++; S.steps+=q->t[i]-q->tl[i]; RV&v=q->v[i]; S.hist[v.cbest>59?59:v.cbest]++; if(lg)S.lng++;
                if(v.cbest>=OUTC||(lg&&fs)){ Res r=g.rr[i]; r.cbest=v.cbest;r.bT0=v.bT0;r.bT1=v.bT1;r.cvb=v.cvb;r.wall=v.wall;r.nr=v.nr;r.t=q->t[i]; if(v.cbest>=OUTC) out.push_back(r); if(lg&&fs) sv.push_back(r); } q->on[i]=false; if(!g.next(*q,i)){ act--; idleLane(*q,i);} } } }
            if(out.size()>200||sv.size()){ std::lock_guard<std::mutex> l(mu); for(auto&r:out) prRes(fo,r); out.clear(); if(fs){for(auto&r:sv) prRes(fs,r); fflush(fs);} sv.clear(); } }
        { std::lock_guard<std::mutex> l(mu); for(auto&r:out) prRes(fo,r); } });
    for(auto&x:th) x.join(); Stats T; for(auto&s:SS){ T.leaves+=s.leaves;T.steps+=s.steps;T.lng+=s.lng; for(int i=0;i<60;i++)T.hist[i]+=s.hist[i]; }
    double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
    printf("M=%d parents=%zu/%zu leaves=%llu steps=%.4g (%.0f/leaf) time=%.1fs rate=%.3g long=%llu | reg:",M,std::min((size_t)nx,P.size()),P.size(),T.leaves,(double)T.steps,(double)T.steps/(T.leaves?T.leaves:1),e,T.steps/e,T.lng);
    for(int i=0;i<60;i++) if(T.hist[i]) printf(" %d:%llu",i,T.hist[i]); printf("\n"); fclose(fo);
}
