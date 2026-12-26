// corner2 seconds threads maxlaps : the common 20-step wall round one corner, lap after lap, on the real grid (nothing is forgotten). Each lap the ant is put back far down on the east side,
// where only a perfect black line is needed; that line is completed below the starting point. Reports how many laps the corner keeps working.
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
#include <map>
#include <algorithm>
typedef uint64_t u64; const int S=1024,C0=420,K=3,LEN=110; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),ML=atoi(av[3]); std::mutex mu; std::atomic<long> tries{0}; long H[1000]={0}; std::map<int,long> why; struct R{int c;std::string s;}; std::vector<R> best; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; struct P{int dx,h;}; const P E[3]={{1,0},{1,1},{2,0}};
    std::vector<P> entry; { std::vector<uint8_t> g((size_t)S*S); for(int dx=0;dx<=4;dx++) for(int h=0;h<4;h++){ std::fill(g.begin(),g.end(),0); for(int y=0;y<S;y++) g[(size_t)y*S+C0]=1; int x=C0+dx,y=100,d=h,n=0; std::vector<uint8_t> t; for(;n<1500;n++){ if(x<4||y<4||x>S-5||y>S-5) break; size_t a=(size_t)y*S+x; int c=g[a]; g[a]^=1; t.push_back(c); d=(d+(c?3:1))&3; x+=DX[d]; y+=DY[d]; } if(n<1500) continue; int q=y>160; int per20=1; for(int i=n-200;i<n;i++) if(t[i]!=t[i-20]) per20=0; int gap=0; for(int yy=130;yy<y-14;yy++) gap+=!g[(size_t)yy*S+C0+K]; if(per20) printf("  dx %d heading %d: periodic, now at (%d,%d), holes in the new line %d\n",dx,h,x-C0,y-100,gap); for(int i=n-200;i<n&&q;i++) if(t[i]!=t[i-20]) q=0; for(int yy=130;yy<y-14&&q;yy++) if(!g[(size_t)yy*S+C0+K]) q=0; if(q) entry.push_back({dx,h}); } } printf("entry poses %zu:",entry.size()); for(auto&e:entry) printf(" (dx %d, heading %d)",e.dx,e.h); printf("\n"); fflush(stdout); if(entry.empty()) return 0;
    std::vector<std::thread> th; for(int w=0;w<nt;w++) th.emplace_back([&,w]{ std::vector<uint8_t> g((size_t)S*S,0); std::vector<uint8_t> t(8000); u64 r=0x9E3779B97F4A7C15ull*(w+1)^12345; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; std::vector<long> h1(1000,0); long wy[8]={0},nt1=0;
        while(el()<sec){ int hi=C0+K*ML+60; for(int y=C0-LEN-80;y<std::min(hi,S);y++) memset(&g[(size_t)y*S+C0-LEN-80],0,std::min(hi,S)-(C0-LEN-80)); for(int i=C0-LEN-70;i<=C0;i++){ g[(size_t)i*S+C0]=1; g[(size_t)C0*S+i]=1; } int q=1+rnd()%5,Rz=2+rnd()%6; u64 s0=r; for(int i=0;i<Rz+2;i++) for(int j=0;j<Rz+2;j++) if((int)(rnd()%10)<q) g[(size_t)(C0-Rz+1+i)*S+C0-Rz+1+j]^=1; std::string deco; for(int i=Rz+1;i>=0;i--){ for(int j=0;j<Rz+2;j++) deco+=g[(size_t)(C0-Rz+1+i)*S+C0-Rz+1+j]?'#':'.'; deco+='/'; }
            P e=entry[rnd()%entry.size()]; int ph=rnd()%4,inc=rnd()%4,c=0,f=0; nt1++; for(;c<ML;c++){ int X=C0+K*c,ys=C0+K*c-LEN+ph; for(int y=C0-LEN-70;y<=ys+34;y++){ g[(size_t)y*S+X]=1; } for(int y=C0-LEN-70;y<=ys+34;y++) for(int x=X+1;x<X+9;x++) g[(size_t)y*S+x]=0; int x=X+e.dx,y=ys,d=e.h,n=0,run=0; f=0; for(;n<7000;n++){ size_t a=(size_t)y*S+x; int cc=g[a]; g[a]^=1; t[n]=(uint8_t)cc; d=(d+(cc?3:1))&3; x+=DX[d]; y+=DY[d]; if(n>=20&&t[n]==t[n-20]) run++; else run=0; if(x<X-LEN) break; if(x>X+60||y>X+60||y<C0-LEN-60){ f=1; break; } } if(!f&&n>=7000) f=2; if(!f&&(run<200||y<X+1||y>X+K+3)) f=3; if(!f) for(int xx=X-LEN+34;xx<X-30;xx++) if(!g[(size_t)(X+K)*S+xx]){ f=4; break; } if(!f) for(int yy=ys+40;yy<X-30;yy++) if(!g[(size_t)yy*S+X+K]){ f=5; break; } if(f) break;
                    for(int xx=C0-LEN-70;xx<X-LEN+36;xx++){ g[(size_t)(X+K)*S+xx]=1; } for(int yy=X+K+1;yy<X+K+9;yy++) for(int xx=C0-LEN-70;xx<X-LEN+36;xx++) g[(size_t)yy*S+xx]=0; ph=(ph+inc)&3; }
            h1[std::min(c,999)]++; if(c==0) wy[f]++; if(c>=8){ std::lock_guard<std::mutex> l(mu); if(best.size()<20000) best.push_back({c,deco+" pose "+std::to_string(e.dx)+","+std::to_string(e.h)+" inc "+std::to_string(inc)}); } }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<1000;i++) H[i]+=h1[i]; tries+=nt1; for(int i=0;i<8;i++) why[i]+=wy[i]; });
    for(auto&x:th) x.join(); printf("corners tried %ld\nlaps in a row that the corner worked:",(long)tries); for(int i=0;i<1000;i++) if(H[i]) printf(" %d:%ld",i,H[i]); printf("\n"); std::sort(best.begin(),best.end(),[](auto&a,auto&b){return a.c>b.c;}); for(size_t i=0;i<best.size()&&i<8;i++) printf("%d laps: %s\n",best[i].c,best[i].s.c_str()); }
