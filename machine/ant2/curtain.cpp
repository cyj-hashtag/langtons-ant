// curtain seconds threads L maxcycles [show] : a solid line with the perfect left end and a random right end. How many cycles (4 rows each) until it breaks? Endless = maxcycles.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <atomic>
#include <chrono>
#include <algorithm>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),L0=atoi(av[3]),MC=atoi(av[4]),show=ac>5?atoi(av[5]):4; const int X0=60,H=4*MC+160,Wd=L0+8+X0+90; std::mutex mu; std::vector<long> Hs(MC+1,0); std::atomic<long> tot{0}; struct R{ int c; std::string s; }; std::vector<R> best; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g((size_t)H*Wd,0); std::vector<uint32_t> tc; u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(L0*1000+7); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; std::vector<long> h(MC+1,0); long n1=0; const int YT=H-70;   // line row of cycle 0
        auto put=[&](int x,int y,int v){ size_t a=(size_t)y*Wd+x; if(g[a]!=v){ g[a]=v; tc.push_back((uint32_t)a); } };
        while(el()<sec) for(int rep=0;rep<64;rep++){ n1++; for(uint32_t a:tc) g[a]=0; tc.clear(); int L=L0+rnd()%8; for(int x=0;x<=L;x++) put(X0+x,YT,1); put(X0,YT-1,1); put(X0+1,YT-1,1); for(int i=1;i<40;i++) put(X0+(((i-1)/2)%2==0?1:0),YT+i,1); int q=1+rnd()%5,a=2+rnd()%9,b=1+rnd()%8,c=1+rnd()%5,d=2+rnd()%9; std::string s="L="+std::to_string(L)+" "; for(int j=d;j>=-c;j--){ for(int i=-a;i<=b;i++){ if((int)(rnd()%10)<q){ size_t p=(size_t)(YT+j)*Wd+X0+L+i; g[p]^=1; tc.push_back((uint32_t)p); } if(show) s+=(i==0&&j==0)?(g[(size_t)(YT+j)*Wd+X0+L+i]?'@':'o'):(g[(size_t)(YT+j)*Wd+X0+L+i]?'#':'.'); } s+='/'; }
            int x=X0+1,y=YT-1,hd=2,cyc=0,since=0,lim=2500+16*L; while(cyc<MC){ size_t p=(size_t)y*Wd+x; int cc=g[p]; g[p]^=1; tc.push_back((uint32_t)p); hd=(hd+(cc?3:1))&3; x+=DX[hd]; y+=DY[hd]; if(++since>lim) break; if(x<X0-6||x>X0+L+60||y>YT+50||y<YT-4*cyc-50) break; if(x==X0+1&&hd==2&&y==YT-1-4*(cyc+1)){ cyc++; since=0; } }
            h[cyc]++; if(show&&cyc>=8){ std::lock_guard<std::mutex> l(mu); if(best.size()<4000||cyc>best.back().c) best.push_back({cyc,s}); } }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<=MC;i++) Hs[i]+=h[i]; tot+=n1; });
    for(auto&x:th) x.join(); printf("line about %d long: %.3g right ends; cycles:",L0,(double)tot); for(int i=0;i<=MC;i++) if(Hs[i]) printf(" %d:%ld",i,Hs[i]); printf(" | endless (%d cycles): %ld\n",MC,Hs[MC]); std::sort(best.begin(),best.end(),[](auto&a,auto&b){return a.c>b.c;}); for(int i=0;i<(int)best.size()&&i<show;i++) printf("   %d cycles: %s\n",best[i].c,best[i].s.c_str()); }
