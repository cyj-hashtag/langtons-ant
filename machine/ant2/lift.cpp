// lift seconds threads L0 maxtrips [show] : the line moves down, its left tip lays a chain, its right tip eats a ready-made chain that ends H rows below in random rubbish. Does the ant turn the line round and ride up again, eating the new chain, and so on?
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
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),L0=atoi(av[3]),MT=atoi(av[4]),show=ac>5?atoi(av[5]):3; const long NMAX=ac>6?atol(av[6]):400000; const int W=600,HH=2400,X0=260,Y0=1220; std::mutex mu; std::vector<long> H1(MT+1,0),C1(400,0); long tot=0; struct R{ int c; std::string s; }; std::vector<R> best; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th; long why[4]={0};
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g((size_t)W*HH,0); std::vector<uint32_t> tc; u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(L0*77+5); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; std::vector<long> h1(MT+1,0),c1(400,0); long n1=0,w1[4]={0};
        while(el()<sec) for(int rep=0;rep<16;rep++){ n1++; for(uint32_t a:tc) g[a]=0; tc.clear(); auto put=[&](int x,int y){ size_t a=(size_t)(Y0+y)*W+X0+x; if(!g[a]){ g[a]=1; tc.push_back((uint32_t)a);} }; int T=L0+rnd()%8,H=16+4*(rnd()%3)+rnd()%4; for(int x=0;x<=T;x++) put(x,0); put(0,-1); put(1,-1); for(int i=1;i<=H;i++) put(T+(((i-1)%4==0||(i-1)%4==3)?1:2),-i); int q=rnd()%4,a=1+rnd()%7,b=1+rnd()%7; std::string s="L="+std::to_string(T)+" H="+std::to_string(H)+" "; for(int j=a;j>=-a;j--){ for(int i=-b;i<=b;i++){ if((int)(rnd()%8)<q){ size_t p=(size_t)(Y0-H-1+j)*W+X0+T+i; g[p]^=1; tc.push_back((uint32_t)p); } if(show) s+=g[(size_t)(Y0-H-1+j)*W+X0+T+i]?'#':'.'; } s+='/'; }
            int x=1,y=-1,h=2,mid=T/2,trips=0,dir=-1,ext=0,since=0,cyc=0; long n=0; int lastrow=0,top=0,bot=0; int lo=0,hi=0; bool hw=false; uint8_t ring[128]; memset(ring,2,128); int per=0; for(;n<NMAX;n++){ size_t p=(size_t)(Y0+y)*W+X0+x; int c=g[p]; g[p]^=1; tc.push_back((uint32_t)p); if(ring[(n-104)&127]==c) per++; else per=0; ring[n&127]=c; if(per>700){ hw=true; break; } h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(X0+x<4||X0+x>W-5||Y0+y<4||Y0+y>HH-5) break; if(x==mid){ // the ant is on the line: remember how low / high the line has been, count changes of direction of at least 12 rows
                        if(dir<0){ if(y<ext) ext=y; else if(y>ext+14){ trips++; dir=1; ext=y; if(trips>=MT) break; } } else { if(y>ext) ext=y; else if(y<ext-14){ trips++; dir=-1; ext=y; if(trips>=MT) break; } } } }
            h1[std::min(trips,MT)]++; w1[hw?0:trips>=MT?1:n>=NMAX?2:3]++; if(show&&trips>=5){ std::lock_guard<std::mutex> l(mu); if(best.size()<3000||trips>best.back().c) best.push_back({trips,s}); } }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<=MT;i++) H1[i]+=h1[i]; for(int i=0;i<4;i++) why[i]+=w1[i]; tot+=n1; });
    for(auto&x:th) x.join(); printf("lift, line about %d: %.3g starts; changes of direction:",L0,(double)tot); for(int i=0;i<=MT;i++) if(H1[i]) printf(" %d:%ld",i,H1[i]); printf(" | highway %ld, all trips done %ld, still going %ld, left the board %ld\n",why[0],why[1],why[2],why[3]); std::sort(best.begin(),best.end(),[](auto&a,auto&b){return a.c>b.c;}); for(int i=0;i<(int)best.size()&&i<show;i++) printf("   %d: %s\n",best[i].c,best[i].s.c_str()); }
