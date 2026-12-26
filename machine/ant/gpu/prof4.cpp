#include <cstdio>
// prof4 root WG lanes : leaf3 time against the length of the walk (slope = cost per step, intercept = restart cost)
#include "gant3.h"
#include <algorithm>
typedef unsigned long long u64;
struct Wk{ u64 b[64],v[64]; unsigned p; int t,h; }; static const int DL[4]={64,1,-64,-1};
static void st(Wk&w){ unsigned r=w.p>>6; u64 m=1ull<<(w.p&63); int c=(w.b[r]&m)!=0; w.b[r]^=m; w.v[r]|=m; w.h=(w.h+(c?3:1))&3; w.p=(unsigned)(w.p+DL[w.h])&4095u; w.t++; }
int main(int ac,char**av){ std::string root=av[1]; int wg=atoi(av[2]); size_t lanes=atoi(av[3]); GAnt G; if(!G.init(root,0,wg,lanes,3000000)) return 1; std::vector<GPar> P; unsigned long long s=12345; auto rnd=[&]{ s^=s<<13;s^=s>>7;s^=s<<17; return s; };
  while(P.size()<40000){ GPar g; memset(&g,0,sizeof g); g.k=5; int tk[5]; for(int&x:tk) x=(int)(rnd()%900); std::sort(tk,tk+5); Wk w; memset(&w,0,sizeof w); w.p=2080; int i=0; while(i<5&&w.t<1000){ if(w.t>=tk[i]&&!((w.v[w.p>>6]>>(w.p&63))&1)){ w.b[w.p>>6]|=1ull<<(w.p&63); g.xy[i][0]=(int)(w.p&63)-32; g.xy[i][1]=(int)(w.p>>6)-32; i++; } st(w); } if(i<5) continue; g.lo=w.t; g.hi=1000; P.push_back(g); }
  std::vector<GOut> out; int n=0; printf("WG %d lanes %zu:",wg,lanes); struct R{int gf,ga,gr,te;}; for(R z:{R{1,1,1,9000},R{400,1,1,9000},R{640,1,1,9000},R{1280,1,1,9000},R{2560,1,1,9000},R{640,345,950,9000}}){ G.GF=z.gf; G.GA=z.ga; G.GR=z.gr; G.TE=z.te; double b=0,l=0; for(int r=0;r<5;r++){ out.clear(); G.tBase=G.tLeaf=0; G.run(P.data(),(int)P.size(),out,n); if(r>1){ b+=G.tBase; l+=G.tLeaf; } } printf("  GF%d/GA%d leaf %.1f (base %.1f)",z.gf,z.ga,l/3e-3,b/3e-3); } printf("  ms per %d boards\n",n); }
