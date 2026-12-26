// gclose in KT W S out dev WG lanes maxc threads root [part parts]
// Closure of given cores: every way to add KT-k squares. The next square is met within S steps of the previous one, or, if the board so far made a corner after its
// last square, up to W steps after its latest corner. No square has to bring a corner by itself. Last stage limits: env GF GA GR GTE; library: env LIBF; env MINOUT.
#include <cstdio>
#include "gant3.h"
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
typedef uint64_t u64; typedef uint32_t u32;
struct Wk{ u64 b[64],v[64]; u32 p; int t,h; }; static const int DL[4]={64,1,-64,-1};
static inline void wInit(Wk&w){ memset(&w,0,sizeof w); w.p=2080; }
static inline bool wNew(const Wk&w){ return !((w.v[w.p>>6]>>(w.p&63))&1); }
static inline void wStep(Wk&w){ u32 r=w.p>>6; u64 m=1ull<<(w.p&63); int c=(w.b[r]&m)!=0; w.b[r]^=m; w.v[r]|=m; w.h=(w.h+(c?3:1))&3; w.p=(u32)(w.p+DL[w.h])&4095u; w.t++; }
static int E(const char*n,int d){ return getenv(n)?atoi(getenv(n)):d; }
int main(int ac,char**av){ if(ac<12){ printf("arguments\n"); return 1; } const char*in=av[1]; int KT=atoi(av[2]),W=atoi(av[3]),S=atoi(av[4]); std::string outf=av[5]; int dev=atoi(av[6]),wg=atoi(av[7]); size_t lanes=strtoull(av[8],0,10); int maxc=atoi(av[9]),nth=atoi(av[10]); std::string root=av[11]; int part=ac>12?atoi(av[12]):0,parts=ac>13?atoi(av[13]):1;
    const int GF=E("GF",1000),GA=E("GA",500),GR=E("GR",1200),TE=E("GTE",9000),HMAX=E("HMAX",7000),MINOUT=E("MINOUT",7); GAnt G; if(getenv("LIBF")) G.LIBF=getenv("LIBF"); if(!G.init(root,dev,wg,lanes,maxc)) return 1; G.KV=4; G.GA=GA; G.GR=GR; G.TE=TE;
    std::vector<GPar> C; { FILE*f=fopen(in,"r"); char b[1024]; size_t ln=0; while(f&&fgets(b,1024,f)){ if((int)(ln++%parts)!=part) continue; GPar g; memset(&g,0,sizeof g); int a[6],o=0; if(sscanf(b,"%d %d %d %d %d %d%n",a,a+1,a+2,a+3,a+4,a+5,&o)!=6) continue; char*p=b+o; for(p=strtok(p," \n");p;p=strtok(0," \n")){ int x,y; if(sscanf(p,"%d,%d",&x,&y)==2&&g.k<13){ g.xy[g.k][0]=(int8_t)x; g.xy[g.k][1]=(int8_t)y; g.k++; } } if(g.k<1||g.k>=KT) continue; g.lo=a[2]-3; g.hi=std::min(a[3]+W,HMAX); if(g.lo<=g.hi) C.push_back(g); } if(f) fclose(f); }
    std::string donef=outf+".done"; size_t start=0; { FILE*f=fopen(donef.c_str(),"r"); if(f){ if(fscanf(f,"%zu",&start)!=1) start=0; fclose(f);} } FILE*fo=fopen(outf.c_str(),"a"); auto t0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); };
    printf("cores %zu, starting at %zu, KT %d W %d S %d limits %d %d %d %d\n",C.size(),start,KT,W,S,GF,GA,GR,TE); fflush(stdout); std::vector<GOut> out; double es=60; u64 nb=0,np=0,longs=0,h[64]={0},hl[64]={0},alive=0;
    auto runAll=[&](std::vector<GPar>&V,int gf,int mc,auto&&fn){ G.GF=gf; G.MC=mc; size_t i=0; while(i<V.size()){ size_t n=std::min<size_t>(V.size()-i,(size_t)std::max(32.0,maxc*0.85/es)); n=std::min<size_t>(n,(size_t)G.maxp-64); int nch=0; out.clear(); if(!G.run(&V[i],(int)n,out,nch)){ es=std::max(es*1.4,(double)nch/n*1.1); if(n<=32){ printf("batch too large, skipped %zu parents\n",n); i+=n; } continue; } es=0.7*es+0.3*std::max(3.0,(double)nch/n*1.05); nb+=nch; np+=n; for(auto&o:out) fn(V[i+o.par],o); i+=n; } };
    auto dec=[](u32 p,int8_t*o){ o[0]=(int8_t)((int)(p&63)-32); o[1]=(int8_t)((int)(p>>6)-32); };
    auto expand=[&](std::vector<GPar>&V,std::vector<GPar>&R){ std::atomic<size_t> ni{0}; std::mutex mq; std::vector<std::thread> tt; for(int t=0;t<nth;t++) tt.emplace_back([&]{ std::vector<GPar> L; Wk n; for(;;){ size_t a=ni.fetch_add(16); if(a>=V.size()) break; for(size_t i=a;i<std::min(V.size(),a+16);i++){ const GPar&p=V[i]; wInit(n); for(int j=0;j<p.k;j++){ int c=(2080+64*p.xy[j][1]+p.xy[j][0])&4095; n.b[c>>6]|=1ull<<(c&63); } while(n.t<p.lo) wStep(n); while(n.t<=p.hi){ if(wNew(n)&&!((n.b[n.p>>6]>>(n.p&63))&1)){ GPar q=p; dec(n.p,q.xy[q.k]); q.k++; q.lo=n.t+1; q.hi=std::min(n.t+S,HMAX); L.push_back(q); } wStep(n); } } } std::lock_guard<std::mutex> l(mq); R.insert(R.end(),L.begin(),L.end()); }); for(auto&x:tt) x.join(); };
    auto line=[&](FILE*f,const GPar&p,const GOut&o){ fprintf(f,"%d %d %d %d %d %d",o.ccb,o.strict(),o.tA,o.tB,abs(o.tend),p.k+1); for(int i=0;i<p.k;i++) fprintf(f," %d,%d",p.xy[i][0],p.xy[i][1]); fprintf(f," %d,%d L%d\n",o.x(),o.y(),o.lk()); };
    auto fin=[&](const GPar&p,const GOut&o){ h[std::min(o.ccb,63)]++; hl[std::min(o.lk(),63)]++; bool lg=o.alive()&&(o.lk()>=6||o.ccb>=6); if(o.alive()) alive++; if(o.ccb>=MINOUT||o.strict()>=4||o.lk()>=10||lg){ line(fo,p,o); if(lg&&(o.lk()>=10||o.ccb>=10)){ longs++; if(longs<=40){ printf("LONG "); line(stdout,p,o); fflush(stdout); } } } };
    auto rep=[&](size_t d,const char*w){ printf("%s%.0fs cores %zu/%zu boards %.4g (%.3g/s) parents %.3g | corners",w,el(),d,C.size(),(double)nb,nb/el(),(double)np); for(int i=5;i<64;i++) if(h[i]) printf(" %d:%llu",i,(unsigned long long)h[i]); printf(" | loose"); for(int i=8;i<64;i++) if(hl[i]) printf(" %d:%llu",i,(unsigned long long)hl[i]); printf(" | alive %llu long %llu | gpu base %.0fs leaf %.0fs\n",(unsigned long long)alive,(unsigned long long)longs,G.tBase,G.tLeaf); fflush(stdout); };
    double lp=0,RS=E("REP",60); int hh=0; if(!C.empty()) hh=KT-C[0].k; size_t CH=hh<=1?200000:hh==2?4000:hh==3?40:1; if(getenv("CHUNK")) CH=E("CHUNK",40);
    for(size_t c=start;c<C.size();c+=CH){ std::vector<GPar> V(C.begin()+c,C.begin()+std::min(C.size(),c+CH)); while(!V.empty()){ std::vector<GPar> F,U; for(auto&g:V) (g.k==KT-1?F:U).push_back(g); if(!F.empty()) runAll(F,GF,5,fin); if(U.empty()) break; std::vector<GPar> R; expand(U,R); runAll(U,GF,1,[&](const GPar&p,const GOut&o){ if(o.n()>0){ GPar q=p; q.xy[q.k][0]=(int8_t)o.x();q.xy[q.k][1]=(int8_t)o.y();q.k++; q.lo=o.t0+S+1; q.hi=std::min(o.tB+W,HMAX); if(q.lo<=q.hi) R.push_back(q); } }); V.swap(R); }
        fflush(fo); FILE*f=fopen(donef.c_str(),"w"); fprintf(f,"%zu\n",c+CH); fclose(f); if(el()-lp>RS){ lp=el(); rep(c+CH,""); } }
    rep(C.size(),"DONE "); fclose(fo); }
