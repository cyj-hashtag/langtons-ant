// gfull: complete scan on the GPU. All boards with K0 squares met by step TM (last square at step >= MINL) below 2-square prefixes;
// clean nuclei (a corner word of a proved spiral after the last square) are grown to KT squares by every single square and every pair (span S2).
// gfull K0 KT TM MINL parts part_lo part_hi out device WG lanes maxc threads root [prefix file instead of pairs]
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <atomic>
#include <chrono>
#include <deque>
#include <algorithm>
#include "gant3.h"
typedef uint64_t u64; typedef uint32_t u32;
struct Wk{ u64 b[64],v[64]; u32 p; int t,h; };                       // light walker on the same helical 64x64 torus as the GPU
static const int DL[4]={64,1,-64,-1};
static inline void wInit(Wk&w){ memset(&w,0,sizeof w); w.p=2080; }
static inline bool wNew(const Wk&w){ return !((w.v[w.p>>6]>>(w.p&63))&1); }
static inline void wBlack(Wk&w){ w.b[w.p>>6]|=1ull<<(w.p&63); }
static inline void wStep(Wk&w){ u32 r=w.p>>6; u64 m=1ull<<(w.p&63); int c=(w.b[r]&m)!=0; w.b[r]^=m; w.v[r]|=m; w.h=(w.h+(c?3:1))&3; w.p=(u32)(w.p+DL[w.h])&4095u; w.t++; }
struct Nd{ GPar p; };
int main(int ac,char**av){ if(ac<15){ printf("arguments\n"); return 1; } int K0=atoi(av[1]),KT=atoi(av[2]),TM=atoi(av[3]),MINL=atoi(av[4]),PN=atoi(av[5]),PL=atoi(av[6]),PH=atoi(av[7]); std::string outf=av[8]; int dev=atoi(av[9]),wg=atoi(av[10]); size_t lanes=strtoull(av[11],0,10); int maxc=atoi(av[12]),nth=atoi(av[13]); std::string root=av[14]; const char*pf=ac>15?av[15]:nullptr; const int S2=getenv("S2")?atoi(getenv("S2")):250,W1=getenv("W1")?atoi(getenv("W1")):1100;
    GAnt G; if(!G.init(root,dev,wg,lanes,maxc)) return 1; if(getenv("GTE")) G.TE=atoi(getenv("GTE")); static const bool NOGROW=getenv("NOGROW")!=nullptr; const int GF0=getenv("GF0")?atoi(getenv("GF0")):640; const int HMAX=getenv("HMAX")?atoi(getenv("HMAX")):8000; struct Pre{ int n; int c[8]; }; std::vector<Pre> pre;
    if(pf){ FILE*f=fopen(pf,"r"); char b[512]; while(f&&fgets(b,512,f)){ Pre z; z.n=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')){ int x,y; sscanf(p,"%d,%d",&x,&y); z.c[z.n++]=(2080+64*y+x)&4095; } if(z.n) pre.push_back(z);} if(f) fclose(f); }
    else { std::vector<Wk> w(2); std::vector<std::pair<int,int>> T; wInit(w[0]); while(w[0].t<=TM){ if(wNew(w[0])){ int c1=(int)w[0].p; w[1]=w[0]; wBlack(w[1]); wStep(w[1]); while(w[1].t<=TM){ if(wNew(w[1])) T.push_back({c1,(int)w[1].p}); wStep(w[1]); } } wStep(w[0]); } u64 s=88172645463325252ull; for(size_t i=T.size();i>1;i--){ s^=s<<13;s^=s>>7;s^=s<<17; std::swap(T[i-1],T[s%i]); } for(size_t i=0;i<T.size();i++){ int r=(int)(i%PN); if(r>=PL&&r<PH){ Pre z; z.n=2; z.c[0]=T[i].first; z.c[1]=T[i].second; pre.push_back(z);} } }
    std::string donef=outf+".done"; size_t start=0; { FILE*f=fopen(donef.c_str(),"r"); if(f){ if(fscanf(f,"%zu",&start)!=1) start=0; fclose(f);} } printf("prefixes %zu, starting at %zu\n",pre.size(),start); fflush(stdout);
    const size_t BQ=std::max<size_t>(2048,(size_t)(maxc*0.8/(TM>1100?42:36))); struct Batch{ std::vector<GPar> q; size_t upto; }; std::deque<Batch*> full; std::mutex mu; std::condition_variable cv1,cv2; std::atomic<size_t> nx{start}; std::atomic<int> alive{nth}; std::vector<char> fin(pre.size()+1,0); std::vector<int> open(pre.size()+1,0);
    auto dec=[](u32 p,int8_t*o){ o[0]=(int8_t)((int)(p&63)-32); o[1]=(int8_t)((int)(p>>6)-32); };
    std::vector<std::thread> th; for(int t=0;t<nth;t++) th.emplace_back([&]{ std::vector<Wk> st(10); Batch*b=new Batch; b->q.reserve(BQ+4096); auto push=[&](size_t up){ b->upto=up; std::unique_lock<std::mutex> l(mu); cv2.wait(l,[&]{return full.size()<(size_t)(2*nth);}); full.push_back(b); cv1.notify_one(); l.unlock(); b=new Batch; b->q.reserve(BQ+4096); };
        for(;;){ size_t id=nx++; if(id>=pre.size()) break; const Pre&z=pre[id]; wInit(st[0]); for(int i=0;i<z.n;i++) st[0].b[z.c[i]>>6]|=1ull<<(z.c[i]&63); int left=z.n; while(left&&st[0].t<=TM){ bool nw=wNew(st[0])&&((st[0].b[st[0].p>>6]>>(st[0].p&63))&1); wStep(st[0]); if(nw) left--; } if(left){ push(id+1); continue; }
            GPar g; memset(&g,0,sizeof g); for(int i=0;i<z.n;i++) dec((u32)z.c[i],g.xy[i]); g.k=z.n; auto rec=[&](auto&&self,int d)->void{ Wk&n=st[d]; if(g.k==K0-1){ g.lo=std::max(n.t,MINL); g.hi=TM; if(g.lo<=TM){ b->q.push_back(g); if(b->q.size()>=BQ) push(0); } return; } while(n.t<=TM){ if(wNew(n)){ Wk&c=st[d+1]; c=n; wBlack(c); dec(c.p,g.xy[g.k]); g.k++; wStep(c); self(self,d+1); g.k--; } wStep(n); } }; rec(rec,0); push(id+1); }
        delete b; { std::lock_guard<std::mutex> l(mu); alive--; } cv1.notify_all(); });
    FILE*fo=fopen(outf.c_str(),"a"),*fn=fopen((outf+".nuclei").c_str(),"a"); auto t0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); }; std::vector<GOut> out; u64 c1=0,cg=0,nuc=0,k7=0,h[40]={0},hs[40]={0},longs=0; double est[3]={38,240,45}; size_t done=start;
    auto runAll=[&](std::vector<GPar>&V,int GF,double&es,u64&cnt,auto&&fn2){ G.GF=GF; size_t i=0; while(i<V.size()){ size_t n=std::min<size_t>(V.size()-i,(size_t)std::max(32.0,maxc*0.85/es)); n=std::min<size_t>(n,(size_t)G.maxp-64); int nch=0; out.clear(); if(!G.run(&V[i],(int)n,out,nch)){ es=std::max(es*1.4,(double)nch/n*1.1); continue; } es=0.7*es+0.3*std::max(3.0,(double)nch/n*1.05); cnt+=nch; for(auto&o:out) fn2(V[i+o.par],o); i+=n; } };
    auto line=[&](FILE*f,const GPar&p,const GOut&o){ fprintf(f,"%d %d %d %d %d %d",o.ccb,o.strict(),o.tA,o.tB,abs(o.tend),p.k+1); for(int i=0;i<p.k;i++) fprintf(f," %d,%d",p.xy[i][0],p.xy[i][1]); fprintf(f," %d,%d\n",o.x(),o.y()); };
    auto fin8=[&](const GPar&p,const GOut&o){ h[std::min(o.ccb,39)]++; hs[std::min(o.strict(),39)]++; if(o.ccb>=7||o.strict()>=4||(o.alive()&&o.ccb>=6)){ line(fo,p,o); fflush(fo); if(o.alive()&&o.ccb>=10){ longs++; printf("LONG %d: ",o.ccb); line(stdout,p,o); fflush(stdout); } } };
    std::vector<GPar> N; auto grow=[&]{ if(N.empty()) return; std::vector<GPar> M,Q2; bool two=KT-K0>=2; runAll(N,two?560:400,est[1],cg,[&](const GPar&p,const GOut&o){ if(!two){ fin8(p,o); return; } if(o.n()>0){ GPar q=p; q.xy[q.k][0]=(int8_t)o.x();q.xy[q.k][1]=(int8_t)o.y();q.k++; q.lo=o.tA-3; q.hi=std::min(o.tB+W1,HMAX); M.push_back(q); k7++; } });
        if(two){ std::vector<GPar> K=M; if(KT-K0==2) runAll(M,400,est[1],cg,fin8);
            std::mutex mq; std::atomic<size_t> ni{0}; std::vector<std::thread> tt; for(int t=0;t<nth;t++) tt.emplace_back([&]{ std::vector<GPar> L; Wk n; for(;;){ size_t a=ni.fetch_add(64); if(a>=N.size()) break; for(size_t i=a;i<std::min(N.size(),a+64);i++){ const GPar&p=N[i]; wInit(n); for(int j=0;j<p.k;j++){ int c=(2080+64*p.xy[j][1]+p.xy[j][0])&4095; n.b[c>>6]|=1ull<<(c&63); } while(n.t<p.lo) wStep(n); while(n.t<=p.hi){ if(wNew(n)){ GPar q=p; dec(n.p,q.xy[q.k]); q.k++; q.lo=n.t+1; q.hi=n.t+S2; L.push_back(q); } wStep(n); } } } std::lock_guard<std::mutex> l(mq); Q2.insert(Q2.end(),L.begin(),L.end()); }); for(auto&x:tt) x.join();
            if(KT-K0==2) runAll(Q2,400,est[2],cg,fin8); } N.clear(); };
    static const double RS=getenv("REP")?atof(getenv("REP")):60; double lp=0; auto rep=[&](const char*w){ printf("%s %.0fs prefixes %zu/%zu boards %.4g (%.3g/s) nuclei %llu one-more %llu grown %.3g | corners",w,el(),done,pre.size(),(double)c1,(c1+cg)/el(),(unsigned long long)nuc,(unsigned long long)k7,(double)cg); for(int i=5;i<40;i++) if(h[i]) printf(" %d:%llu",i,(unsigned long long)h[i]); printf(" | strict"); for(int i=3;i<40;i++) if(hs[i]) printf(" %d:%llu",i,(unsigned long long)hs[i]); printf(" | long %llu | gpu base %.0fs leaf %.0fs\n",(unsigned long long)longs,G.tBase,G.tLeaf); fflush(stdout); };
    std::vector<char> pd(pre.size()+2,0); for(;;){ Batch*b=nullptr; { std::unique_lock<std::mutex> l(mu); cv1.wait(l,[&]{return !full.empty()||alive==0;}); if(full.empty()) break; b=full.front(); full.pop_front(); cv2.notify_one(); }
        // merge small batches
        while(b->q.size()<BQ/2){ Batch*c=nullptr; { std::lock_guard<std::mutex> l(mu); if(full.empty()) break; c=full.front(); full.pop_front(); cv2.notify_one(); } if(c->upto) pd[c->upto-1]=1; b->q.insert(b->q.end(),c->q.begin(),c->q.end()); delete c; }
        if(b->upto) pd[b->upto-1]=1; if(!b->q.empty()) runAll(b->q,GF0,est[0],c1,[&](const GPar&p,const GOut&o){ if(K0==KT){ fin8(p,o); return; } if(o.strict()>=1){ nuc++; line(fn,p,o); if(NOGROW) return; GPar q=p; q.xy[q.k][0]=(int8_t)o.x();q.xy[q.k][1]=(int8_t)o.y();q.k++; q.lo=o.tA-3; q.hi=std::min(o.tB+W1,HMAX); N.push_back(q); } }); delete b; if(N.size()>6000) grow();
        while(done<pre.size()&&pd[done]) done++; if(el()-lp>RS){ lp=el(); grow(); fflush(fn); FILE*f=fopen(donef.c_str(),"w"); fprintf(f,"%zu\n",done>(size_t)2*nth?done-2*nth:0); fclose(f); rep(""); } }
    grow(); for(auto&x:th) x.join(); done=pre.size(); { FILE*f=fopen(donef.c_str(),"w"); fprintf(f,"%zu\n",done); fclose(f);} rep("DONE"); fclose(fo); fclose(fn); }
