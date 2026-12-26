// exhaustive enumeration, regular-chain scoring. exr K TM WM G TE OUTC file threads [mod rem] [seconds]
#include "reg.h"
static int K=4,TM=1000,WM=100000,G=900,TE=9000,OUTC=2;
struct Stats{ u64 leaves=0,steps=0,lng=0; u64 hist[60]={0}; };
static std::mutex mu; static FILE*fo;
struct Gen{ std::vector<RNode> st; int depth,base; int8_t xy[12][2]; int ts[12]; RNode tmp; Res rr[L];
    bool advance(int i){ RNode&n=st[i]; int tl=i?ts[i-1]:0; for(;;){ if(n.t>TM||n.t-tl>WM) return false; if(!(n.g[n.p]&128)) return true; rnStep(n); } }
    bool next(Lanes&q,int lane){
        while(depth>=base){ if(advance(depth)){ RNode&n=st[depth]; xy[depth][0]=(int8_t)n.x; xy[depth][1]=(int8_t)n.y;
                if(depth==K-1){ int t0=n.t; rnCopy(tmp,n); tmp.g[n.p]=48; do rnStep(tmp); while(tmp.t&31); ldLane(q,lane,tmp,t0); rr[lane].k=K; memcpy(rr[lane].xy,xy,sizeof xy); rnStep(n); return true; }
                ts[depth]=n.t; rnCopy(st[depth+1],n); st[depth+1].g[n.p]=48; rnStep(n); rnStep(st[depth+1]); depth++;
            } else depth--; } return false; }
};
int main(int ac,char**av){
    K=atoi(av[1]);TM=atoi(av[2]);WM=atoi(av[3]);G=atoi(av[4]);TE=atoi(av[5]);OUTC=atoi(av[6]); fo=fopen(av[7],"w"); int nt=atoi(av[8]); int sm=ac>9?atoi(av[9]):1,sr=ac>10?atoi(av[10]):0; double tlim=ac>11?atof(av[11]):1e18;
    int B=K>=3?2:0; struct Task{int t1,t2;}; std::vector<Task> tasks;
    if(!B) tasks.push_back({-1,-1}); else { std::vector<RNode> v(2); rnInit(v[0]); while(v[0].t<=TM&&v[0].t<=WM){ if(!(v[0].g[v[0].p]&128)){ int t1=v[0].t; rnCopy(v[1],v[0]); v[1].g[v[1].p]=48; rnStep(v[1]); while(v[1].t<=TM&&v[1].t-t1<=WM){ if(!(v[1].g[v[1].p]&128)) tasks.push_back({t1,v[1].t}); rnStep(v[1]); } } rnStep(v[0]); } }
    { u64 s=88172645463325252ull; for(size_t i=tasks.size();i>1;i--){ s^=s<<13;s^=s>>7;s^=s<<17; std::swap(tasks[i-1],tasks[s%i]); } }
    std::atomic<size_t> nx{0}; std::vector<Stats> SS(nt); std::vector<std::thread> th; auto t0=std::chrono::steady_clock::now(); std::atomic<bool> stop{false};
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ Stats&S=SS[w]; std::vector<Res> out; Lanes*q=(Lanes*)_mm_malloc(sizeof(Lanes),64); Gen*gp=(Gen*)_mm_malloc(sizeof(Gen),64); new(gp)Gen; Gen&g=*gp; g.st.resize(K+1);
        for(;;){ size_t id=nx++; if(id>=tasks.size()||stop) break; if((int)(id%sm)!=sr) continue; if(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>tlim){stop=true;break;}
            rnInit(g.st[0]); g.base=g.depth=0;
            if(B){ RNode&a=g.st[0]; while(a.t<tasks[id].t1) rnStep(a); g.xy[0][0]=(int8_t)a.x;g.xy[0][1]=(int8_t)a.y;g.ts[0]=a.t; rnCopy(g.st[1],a); g.st[1].g[a.p]=48; rnStep(g.st[1]); RNode&b=g.st[1]; while(b.t<tasks[id].t2) rnStep(b); g.xy[1][0]=(int8_t)b.x;g.xy[1][1]=(int8_t)b.y;g.ts[1]=b.t; rnCopy(g.st[2],b); g.st[2].g[b.p]=48; rnStep(g.st[2]); g.base=g.depth=2; }
            int act=0; for(int i=0;i<L;i++) if(g.next(*q,i)) act++; else idleLane(*q,i);
            while(act){ run32(*q); for(int i=0;i<L;i++) if(q->on[i]){ int ref=q->v[i].e>q->tl[i]?q->v[i].e:q->tl[i]; bool lg=q->t[i]>TE; if(q->t[i]-ref>G||lg){ S.leaves++; S.steps+=q->t[i]-q->tl[i]; RV&v=q->v[i]; S.hist[v.cbest>59?59:v.cbest]++; if(lg)S.lng++;
                if(v.cbest>=OUTC){ Res r=g.rr[i]; r.cbest=v.cbest;r.bT0=v.bT0;r.bT1=v.bT1;r.cvb=v.cvb;r.wall=v.wall;r.nr=v.nr;r.t=q->t[i]; out.push_back(r); } q->on[i]=false; if(!g.next(*q,i)){ act--; idleLane(*q,i);} } } }
            if(out.size()>200){ std::lock_guard<std::mutex> l(mu); for(auto&r:out) prRes(fo,r); out.clear(); } }
        { std::lock_guard<std::mutex> l(mu); for(auto&r:out) prRes(fo,r); } });
    for(auto&x:th) x.join(); Stats T; for(auto&s:SS){ T.leaves+=s.leaves;T.steps+=s.steps;T.lng+=s.lng; for(int i=0;i<60;i++)T.hist[i]+=s.hist[i]; }
    double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
    printf("K=%d TM=%d tasks=%zu leaves=%llu steps=%.4g (%.0f/leaf) time=%.1fs rate=%.3g long=%llu\n",K,TM,tasks.size(),T.leaves,(double)T.steps,(double)T.steps/T.leaves,e,T.steps/e,T.lng);
    for(int i=0;i<60;i++) if(T.hist[i]) printf("  reg %d: %llu (%.3g)\n",i,T.hist[i],(double)T.hist[i]/T.leaves); fclose(fo);
}
