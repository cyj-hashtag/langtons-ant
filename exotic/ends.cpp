// ends seconds threads boxsize : a half-infinite solid line with a random right end. The ant arrives as runner A (20-step below) or B (4-step above). How does it leave to the left?
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <thread>
#include <mutex>
#include <chrono>
#include <map>
#include <string>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),BX=atoi(av[3]); const int W=420,H=260,X0=300,Y0=130; std::mutex mu; std::map<std::string,long> M; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g(W*H,0); std::vector<uint32_t> tc; std::vector<uint8_t> t(9000); u64 r=0x9E3779B97F4A7C15ull*(k+1)^99; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; std::map<std::string,long> m;
        while(el()<sec) for(int rep=0;rep<64;rep++){ for(uint32_t a:tc) g[a]=0; tc.clear(); auto put=[&](int x,int y){ size_t a=(size_t)y*W+x; if(!g[a]){ g[a]=1; tc.push_back((uint32_t)a);} }; for(int x=X0-250;x<=X0;x++) put(x,Y0); int q=1+rnd()%5; for(int j=-BX;j<=BX;j++) for(int i=-BX;i<=BX;i++) if((int)(rnd()%10)<q){ size_t p=(size_t)(Y0+j)*W+X0+i; g[p]^=1; tc.push_back((uint32_t)p); }
            int A=rnd()&1,x=X0-60-(int)(rnd()%4),y,h; if(A){ y=Y0-2; h=2; } else { y=Y0+1; h=0; } int n=0; bool out=false,back=false; for(;n<6000;n++){ size_t p=(size_t)y*W+x; int c=g[p]; g[p]^=1; tc.push_back((uint32_t)p); t[n]=c; h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(x<X0-110){ back=true; break; } if(x>W-5||y<5||y>H-5||y>Y0+60||y<Y0-60){ out=true; break; } }
            std::string s=A?"A(20 below) -> ":"B(4 above)  -> "; if(out) s+="runs away"; else if(!back) s+="stuck in chaos"; else { int per=0; for(int p:{4,20,12,16,24,32}){ bool ok=true; for(int i=n-60;i<=n&&ok;i++) if(t[i]!=t[i-p]) ok=false; if(ok){ per=p; break; } } s+="leaves left, period "+std::to_string(per); if(per){ int xx=X0-80; std::string rows; for(int j=-12;j<=12;j++) if(g[(size_t)(Y0+j)*W+xx]&&g[(size_t)(Y0+j)*W+xx+1]) rows+=" "+std::to_string(j); s+=" line now at"+rows; } } m[s]++; }
        std::lock_guard<std::mutex> l(mu); for(auto&p:m) M[p.first]+=p.second; });
    for(auto&x:th) x.join(); long a=0,b=0; for(auto&p:M) (p.first[0]=='A'?a:b)+=p.second; for(auto&p:M) if(p.second>3) printf("  %-60s %9ld  (%.3g)\n",p.first.c_str(),p.second,(double)p.second/(p.first[0]=='A'?a:b)); }
