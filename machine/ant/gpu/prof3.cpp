#include "gant_prof.h"
#include <chrono>
#include <algorithm>
typedef unsigned long long u64;
struct Wk{ u64 b[64],v[64]; unsigned p; int t,h; }; static const int DL[4]={64,1,-64,-1};
static void st(Wk&w){ unsigned r=w.p>>6; u64 m=1ull<<(w.p&63); int c=(w.b[r]&m)!=0; w.b[r]^=m; w.v[r]|=m; w.h=(w.h+(c?3:1))&3; w.p=(unsigned)(w.p+DL[w.h])&4095u; w.t++; }
int main(int ac,char**av){ std::string root=av[1]; int wg=atoi(av[2]); size_t lanes=atoi(av[3]); GAnt G; if(!G.init(root,0,wg,lanes,3000000)) return 1; std::vector<GPar> P; unsigned long long s=12345; auto rnd=[&]{ s^=s<<13;s^=s>>7;s^=s<<17; return s; };
  while(P.size()<45000){ GPar g; memset(&g,0,sizeof g); g.k=5; int tk[5]; for(int&x:tk) x=(int)(rnd()%900); std::sort(tk,tk+5); Wk w; memset(&w,0,sizeof w); w.p=2080; int i=0; while(i<5&&w.t<1000){ if(w.t>=tk[i]&&!((w.v[w.p>>6]>>(w.p&63))&1)){ w.b[w.p>>6]|=1ull<<(w.p&63); g.xy[i][0]=(int)(w.p&63)-32; g.xy[i][1]=(int)(w.p>>6)-32; i++; } st(w); } if(i<5) continue; g.lo=w.t; g.hi=1000; P.push_back(g); }
  std::vector<GOut> out; int n=0; auto run=[&](const char*nm,int GF,int TE){ G.GF=GF; G.TE=TE; G.tBase=G.tLeaf=0; long c=0; for(int r=0;r<4;r++){ out.clear(); G.run(P.data(),(int)P.size(),out,n); if(r){ c+=n; } else G.tBase=G.tLeaf=0; } printf("%s: base %.1f ms leaf %.1f ms per batch of %d, %.3g boards/s\n",nm,G.tBase*1e3/3,G.tLeaf*1e3/3,n,c/(G.tBase+G.tLeaf)); fflush(stdout); };
  run("normal",640,9000); run("stop after 64 steps",1,1); run("GF 1280",1280,9000); run("no events (TE 700)",640,1400); }
