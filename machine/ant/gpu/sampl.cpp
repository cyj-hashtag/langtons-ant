// sampl prefixes KT PARENTS GAP LASTGAP SL seed out [threads root] : judges beginnings by random completions.
// For each beginning (squares in the order met): PARENTS random ways to add squares up to KT-1 (each at a random step up to GAP after the one before), then EVERY last square up to LASTGAP steps later.
// Output per beginning: boards, number of boards with a loose / tidy chain of at least n corners, best chains. Squares and walk stay inside -32..31. Env ALIVE=1 lists long ones.
#include <cstdio>
#include "gant6.h"
#include <thread>
#include <atomic>
#include <mutex>
#include <array>
#include <random>
#include <fstream>
#include <sstream>
#include <iostream>
typedef uint64_t u64; using namespace std;
struct Wa{ uint8_t b[66][66],v[66][66]; int x,y,h,t; bool in()const{return x>=-32&&x<32&&y>=-32&&y<32;} bool fresh()const{return !(v[y+33][x+33]|b[y+33][x+33]);} void put(){ b[y+33][x+33]=1; }
    bool step(){ uint8_t&c=b[y+33][x+33]; bool hit=c&&!v[y+33][x+33]; v[y+33][x+33]=1; h=(h+(c?3:1))&3; c^=1; x+=(h&1)?2-h:0; y+=(h&1)?0:1-h; t++; return hit; } };
int main(int ac,char**av){ int KT=atoi(av[2]),NP=atoi(av[3]),GAP=atoi(av[4]),LG=atoi(av[5]),SL=atoi(av[6]); u64 seed=strtoull(av[7],0,10); int nth=ac>9?atoi(av[9]):16; string root=ac>10?av[10]:"/hy-tmp/ant";
    vector<vector<array<int,2>>> P; { ifstream f(av[1]); string l; while(getline(f,l)){ vector<array<int,2>> b; stringstream s(l); string q; while(s>>q){ int x,y; if(sscanf(q.c_str(),"%d,%d",&x,&y)==2) b.push_back({x,y}); } if(b.size()&&(int)b.size()<KT) P.push_back(b); } }
    GAnt G; if(!G.init(root,0,64,9216,10000000)) return 1; auto E=[](const char*n,int d){return getenv(n)?atoi(getenv(n)):d;}; G.KV=6; G.GF=E("GF",600); G.GA=E("GA",450); G.GR=E("GR",1200); G.TE=E("GTE",12000); static const int CL=E("CLEAN",0); G.LT=CL?99:SL; G.MC=CL?SL:99; // CLEAN=1: count clean corners (phases of leaving and entering the wall, no dictionary) instead of loose chains
     const int HM=E("HMAX",9000);
    struct Sc{ u64 nb=0,l[8]={0},f[8]={0}; int ml=0,mf=0,al=0; }; vector<Sc> S(P.size()); FILE*fa=getenv("ALIVE")?fopen(getenv("ALIVE"),"a"):nullptr;
    size_t per=max<size_t>(1,16000/NP); auto T0=chrono::steady_clock::now(); u64 tot=0; vector<GOut> out; double es=600;
    // parents are made in blocks on the processor and evaluated on the card
    const size_t BL=max<size_t>(1,262144/NP); for(size_t a=0;a<P.size();a+=BL){ size_t e=min(P.size(),a+BL); vector<GPar> V; vector<uint32_t> who; mutex mu; atomic<size_t> ni{a}; vector<thread> th; for(int k=0;k<nth;k++) th.emplace_back([&]{ vector<GPar> L; vector<uint32_t> Lw; Wa*w0=new Wa,*w=new Wa,*z=new Wa; for(;;){ size_t i=ni++; if(i>=e) break; mt19937_64 R(seed*0x9E3779B97F4A7C15ull+i*0xD1B54A32D192ED03ull+12345); memset(w0,0,sizeof(Wa)); for(auto&q:P[i]) w0->b[q[1]+33][q[0]+33]=1; int m=0; while(m<(int)P[i].size()&&w0->in()&&w0->t<9000) m+=w0->step(); if(m<(int)P[i].size()) continue;
            for(int j=0;j<NP;j++){ *w=*w0; GPar g; memset(&g,0,sizeof g); for(auto&q:P[i]){ g.xy[g.k][0]=(int8_t)q[0]; g.xy[g.k][1]=(int8_t)q[1]; g.k++; } bool ok=true; while(ok&&g.k<KT-1){ int tg=w->t+(int)(R()%GAP); while(w->in()&&(w->t<tg||!w->fresh())) w->step(); if(!w->in()||w->t>HM){ ok=false; break; } g.xy[g.k][0]=(int8_t)w->x; g.xy[g.k][1]=(int8_t)w->y; g.k++; w->put(); w->step(); } if(!ok) continue; g.lo=(int16_t)w->t; int hi=min(w->t+LG,HM); *z=*w; while(z->t<=hi&&z->in()) z->step(); g.hi=(int16_t)min(hi,z->t-1); if(g.hi<=g.lo) continue; L.push_back(g); Lw.push_back((uint32_t)i); } }
            lock_guard<mutex> l(mu); V.insert(V.end(),L.begin(),L.end()); who.insert(who.end(),Lw.begin(),Lw.end()); delete w0; delete w; delete z; }); for(auto&t:th) t.join();
        size_t i=0; while(i<V.size()){ size_t n=min<size_t>(V.size()-i,(size_t)max(32.0,8.5e6/es)); n=min<size_t>(n,(size_t)G.maxp-64); int nch=0; out.clear(); if(!G.run(&V[i],(int)n,out,nch)){ es=max(es*1.4,(double)nch/n*1.1); continue; } es=0.7*es+0.3*max(3.0,(double)nch/n*1.05); tot+=nch; for(size_t j=i;j<i+n;j++) S[who[j]].nb+=(u64)(nch/(double)n);
            static const bool BD=getenv("BOARD")!=nullptr; if(BD) for(auto&o:out){ Sc&s=S[who[i+o.par]]; int a=CL?o.n():o.lk(),b=CL?o.ccb:o.fast(); if(a>=SL) s.l[min(a-SL,7)]++; if(b>=SL) s.f[min(b-SL,7)]++; } // BOARD=1: every start counts
            vector<uint8_t> bl(n,0),bf(n,0); if(!BD) for(auto&o:out){ bl[o.par]=max<int>(bl[o.par],o.lk()); bf[o.par]=max<int>(bf[o.par],o.fast()); } if(!BD) for(size_t j=0;j<n;j++){ Sc&s=S[who[i+j]]; if(bl[j]>=SL) s.l[min(bl[j]-SL,7)]++; if(bf[j]>=SL) s.f[min(bf[j]-SL,7)]++; } // every parent counts once
            for(auto&o:out){ Sc&s=S[who[i+o.par]]; int l=o.lk(),f=o.fast(); s.ml=max(s.ml,l); s.mf=max(s.mf,f); if(o.alive()&&f>=12) s.al++; if(fa&&(f>=6||(o.alive()&&f>=5))){ const GPar&p=V[i+o.par]; fprintf(fa,"%d %d %d %d %d %d",o.ccb,o.strict(),o.tA,o.tB,abs(o.tend),p.k+1); for(int q=0;q<p.k;q++) fprintf(fa," %d,%d",p.xy[q][0],p.xy[q][1]); fprintf(fa," %d,%d F%d L%d%s\n",o.x(),o.y(),f,l,o.alive()?" ALIVE":""); } } i+=n; }
        if(fa) fflush(fa); }
    FILE*fo=fopen(av[8],"w"); for(size_t i=0;i<P.size();i++){ Sc&s=S[i]; u64 cl=0,cf=0; fprintf(fo,"%llu",(unsigned long long)s.nb); u64 x[8],y[8]; for(int j=7;j>=0;j--){ cl+=s.l[j]; cf+=s.f[j]; x[j]=cl; y[j]=cf; } for(int j=0;j<5;j++) fprintf(fo," %llu",(unsigned long long)x[j]); fprintf(fo," |"); for(int j=0;j<5;j++) fprintf(fo," %llu",(unsigned long long)y[j]); fprintf(fo," | %d %d %d |",s.ml,s.mf,s.al); for(auto&q:P[i]) fprintf(fo," %d,%d",q[0],q[1]); fprintf(fo,"\n"); } fclose(fo);
    printf("DONE %zu beginnings, %.4g boards, %.0f s\n",P.size(),(double)tot,chrono::duration<double>(chrono::steady_clock::now()-T0).count()); }
