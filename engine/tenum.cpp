// tenum: every board with K squares (all met by step TM) that lays at least one wall is grown by templates to at most KT squares.
// tenum K TM KT TE threads seconds prefix maxWord mod rem [GF] [minT]
#include "flane.h"
#include "tmpl.h"
static int K=4,TM=1500,KT=8,TE=9000,gA=345,gR=950,GF1=640,gMinT=0; static std::mutex mu; static FILE*fs,*fb; static std::atomic<bool> gStop{false};
struct St{ u64 nodes=0,ends=0,match[8]={0},surv=0,cc[40]={0},work=0,en=0,fl=0,byk[12]={0}; };
struct Lf{ int par,t; int8_t x,y; };
struct Ex{ St S; std::vector<TS*> pool; int k; int8_t xy[12][2]; Matcher M; std::vector<std::vector<Match>> ms;
    Ex(){ for(int i=0;i<40;i++) pool.push_back((TS*)_mm_malloc(sizeof(TS),64)); ms.resize(40); }
    void out(FILE*f,const TS&n){ fprintf(f,"%d %d %d %d %d %d",n.v.ccb,n.v.cn,n.v.cA,n.v.cB,n.t,k); for(int a=0;a<k;a++) fprintf(f," %d,%d",xy[a][0],xy[a][1]); fputc('\n',f); fflush(f); }
    void explore(int d,int tl){ TS&n=*pool[d]; S.nodes++; int bud=KT-k;
        for(;;){ if(n.run>=0&&bud>0&&n.t>tl&&d<38){ int r=TROOT[n.run]; if(r>=0){ S.ends++; M.go(n,bud); if(!M.out.empty()){ ms[d]=M.out; for(auto&m:ms[d]){ S.match[m.cost]++; TS&c=*pool[d+1]; memcpy(&c,&n,sizeof(TS)); int k0=k; for(int i=0;i<m.cost;i++){ tsPut(c,m.dx[i],m.dy[i]); xy[k0+i][0]=m.dx[i]; xy[k0+i][1]=m.dy[i]; } k=k0+m.cost; int t1=n.t+m.len; while(c.t<t1) tsStep(c); explore(d+1,t1-1); k=k0; if(gStop) return; } } } }
            tsStep(n); int ref=n.v.e>tl?n.v.e:tl; int lim=n.v.e>tl||d>0?(n.v.lreg?gR:gA):GF1; if(n.t-ref>lim) break; if(n.t>TE){ S.surv++; std::lock_guard<std::mutex> l(mu); out(fs,n); break; } }
        int b=n.v.ccb>39?39:n.v.ccb; S.cc[b]++; if(b>=4){ S.byk[k]++; std::lock_guard<std::mutex> l(mu); out(fb,n); } }
};
int main(int ac,char**av){ K=atoi(av[1]);TM=atoi(av[2]);KT=atoi(av[3]);TE=atoi(av[4]); int nt=atoi(av[5]); double tlim=atof(av[6]); std::string pre=av[7]; int ml=atoi(av[8]); int md=atoi(av[9]),rm=atoi(av[10]); if(ac>11)GF1=atoi(av[11]); if(ac>12)gMinT=atoi(av[12]);
    loadTemplates("engine/templates.txt",ml,1); fs=fopen((pre+".surv").c_str(),"a"); fb=fopen((pre+".good").c_str(),"a");
    struct Task{int t1,t2;}; std::vector<Task> tasks; { FNode*v=(FNode*)_mm_malloc(sizeof(FNode)*2,64); fnInit(v[0]); while(v[0].t<=TM){ if(fnNew(v[0])){ int t1=v[0].t; fnCopy(v[1],v[0]); fnBlack(v[1]); fnStep(v[1]); while(v[1].t<=TM){ if(fnNew(v[1])) tasks.push_back({t1,v[1].t}); fnStep(v[1]); } } fnStep(v[0]); }
        u64 s=88172645463325252ull; for(size_t i=tasks.size();i>1;i--){ s^=s<<13;s^=s>>7;s^=s<<17; std::swap(tasks[i-1],tasks[s%i]); } }
    size_t NT=tasks.size(); std::atomic<size_t> nx{(size_t)rm}; std::atomic<size_t> dn{0}; auto t0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); }; std::vector<Ex*> E(nt); std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ E[w]=new Ex; Ex&X=*E[w]; FNode*st=(FNode*)_mm_malloc(sizeof(FNode)*12,64); FL*q=(FL*)_mm_malloc(sizeof(FL),64); memset(q,0,sizeof(FL)); TS*bs=(TS*)_mm_malloc(sizeof(TS),64);
        std::vector<std::array<int8_t,24>> pars; std::vector<Lf> lf;
        for(;;){ size_t id=nx.fetch_add(md); if(id>=NT||gStop) break; if(el()>tlim){gStop=true;break;}
            int8_t cx[12][2]; int ts[12]; fnInit(st[0]); FNode&a=st[0]; while(a.t<tasks[id].t1) fnStep(a); cx[0][0]=(int8_t)a.x;cx[0][1]=(int8_t)a.y;ts[0]=a.t; fnCopy(st[1],a); fnBlack(st[1]); fnStep(st[1]); FNode&b=st[1]; while(b.t<tasks[id].t2) fnStep(b); cx[1][0]=(int8_t)b.x;cx[1][1]=(int8_t)b.y;ts[1]=b.t; fnCopy(st[2],b); fnBlack(st[2]); fnStep(st[2]);
            pars.clear(); lf.clear(); int depth=2; bool newPar=true; Lf info[NL];
            auto next=[&](int ln)->bool{ while(depth>=2){ FNode&n=st[depth]; bool ok=false; while(n.t<=TM){ if(fnNew(n)){ok=true;break;} fnStep(n);} if(!ok){depth--; newPar=true; continue;}
                    if(depth==K-1){ if(newPar){ std::array<int8_t,24> p{}; memcpy(p.data(),cx,2*(K-1)); pars.push_back(p); newPar=false; } flLoad(*q,ln,n,GF1); info[ln]={(int)pars.size()-1,n.t,(int8_t)n.x,(int8_t)n.y}; fnStep(n); return true; }
                    cx[depth][0]=(int8_t)n.x;cx[depth][1]=(int8_t)n.y;ts[depth]=n.t; fnCopy(st[depth+1],n); fnBlack(st[depth+1]); fnStep(n); fnStep(st[depth+1]); depth++; newPar=true; } return false; };
            int act=0; for(int i=0;i<NL;i++) if(next(i)) act++; else flIdle(*q,i);
            while(act){ u32 d=flRun(*q,TE); for(int i=0;i<NL;i++) if((d>>i)&1){ X.S.en++; if(q->v[i].e>q->tl[i]){ lf.push_back(info[i]); } if(!next(i)){ flIdle(*q,i); act--; } } }
            std::stable_sort(lf.begin(),lf.end(),[](const Lf&a,const Lf&b){ return a.par<b.par||(a.par==b.par&&a.t<b.t); }); X.S.fl+=lf.size(); int cp=-1;
            for(auto&z:lf){ if(z.par!=cp){ cp=z.par; tsInit(*bs); for(int j=0;j<K-1;j++){ X.xy[j][0]=pars[cp][2*j]; X.xy[j][1]=pars[cp][2*j+1]; tsPut(*bs,X.xy[j][0],X.xy[j][1]); } } while(bs->t<z.t) tsStep(*bs); memcpy(X.pool[0],bs,sizeof(TS)); TS&n=*X.pool[0]; n.c[tsP(n)]|=1; X.xy[K-1][0]=z.x; X.xy[K-1][1]=z.y; X.k=K; n.v.ccb=0; n.v.cc=0; tsStep(n); X.explore(0,n.t); if(gStop) break; }
            dn++; if(w==0){ static double lp=0; double e=el(); if(e-lp>60){ lp=e; printf("  %.0fs tasks %zu/%zu\n",e,(size_t)dn,NT/md); fflush(stdout);} } } });
    for(auto&x:th)x.join(); St T; for(auto*e:E){ auto&s=e->S; T.nodes+=s.nodes;T.ends+=s.ends;T.surv+=s.surv;T.en+=s.en;T.fl+=s.fl; for(int i=0;i<8;i++)T.match[i]+=s.match[i]; for(int i=0;i<40;i++)T.cc[i]+=s.cc[i]; for(int i=0;i<12;i++)T.byk[i]+=s.byk[i]; }
    printf("K=%d TM=%d KT=%d tasks %zu/%zu boards %.4g with wall %.4g walks %llu ends %llu matches c1 %llu c2 %llu c3 %llu c4 %llu SURV %llu %.1fs\n  consecutive corners:",K,TM,KT,(size_t)dn,NT/md,(double)T.en,(double)T.fl,T.nodes,T.ends,T.match[1],T.match[2],T.match[3],T.match[4],T.surv,el()); for(int i=0;i<40;i++) if(T.cc[i]) printf(" %d:%llu",i,T.cc[i]); printf("\n  boards with >=4 consecutive corners by number of squares:"); for(int i=0;i<12;i++) if(T.byk[i]) printf(" k%d:%llu",i,T.byk[i]); printf("\n"); }
