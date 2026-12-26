// cwords seconds threads L : statistics of the right end of the curtain. For every completed cycle the exact turn word of the cycle is hashed. How many different cycles are there, which are common, does a cycle ever follow itself?
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <chrono>
#include <algorithm>
#include <unordered_map>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct E{ long n=0,later=0,self=0; int steps=0; u64 seed=0; int cyc=0; };
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),L=atoi(av[3]); const int MC=80,X0=60,H=4*MC+160,Wd=L+X0+100; std::mutex mu; std::unordered_map<u64,E> M; long tot=0,rep2=0; std::vector<long> runlen(100,0); auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g((size_t)H*Wd,0); std::vector<uint32_t> tc; u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(L*1000+7); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; std::unordered_map<u64,E> m; long n1=0,r2=0; std::vector<long> rl(100,0); const int YT=H-70;
        while(el()<sec) for(int rep=0;rep<64;rep++){ n1++; for(uint32_t a:tc) g[a]=0; tc.clear(); u64 seed=r; auto put=[&](int x,int y,int v){ size_t a=(size_t)y*Wd+x; if(g[a]!=v){ g[a]=v; tc.push_back((uint32_t)a); } }; for(int x=0;x<=L;x++) put(X0+x,YT,1); put(X0,YT-1,1); put(X0+1,YT-1,1); for(int i=1;i<40;i++) put(X0+(((i-1)/2)%2==0?1:0),YT+i,1); int q=1+rnd()%5,a=2+rnd()%9,b=1+rnd()%8,c=1+rnd()%5,d=2+rnd()%9; for(int j=d;j>=-c;j--) for(int i=-a;i<=b;i++) if((int)(rnd()%10)<q){ size_t p=(size_t)(YT+j)*Wd+X0+L+i; g[p]^=1; tc.push_back((uint32_t)p); }
            int x=X0+1,y=YT-1,hd=2,cyc=0,since=0,lim=2500+16*L; u64 h=1469598103934665603ull,prev=0,prev2=0; int same=0; while(cyc<MC){ size_t p=(size_t)y*Wd+x; int cc=g[p]; g[p]^=1; tc.push_back((uint32_t)p); h=(h^(u64)(cc+1))*1099511628211ull; hd=(hd+(cc?3:1))&3; x+=DX[hd]; y+=DY[hd]; if(++since>lim) break; if(x<X0-6||x>X0+L+60||y>YT+50||y<YT-4*cyc-50) break; if(x==X0+1&&hd==2&&y==YT-1-4*(cyc+1)){ cyc++; E&e=m[h]; e.n++; e.steps=since; if(!e.seed){ e.seed=seed; e.cyc=cyc; } if(cyc>=4) e.later++; if(h==prev){ e.self++; same++; } else same=0; if(h==prev2&&h!=prev) r2++; rl[std::min(same,99)]++; prev2=prev; prev=h; h=1469598103934665603ull; since=0; } } }
        std::lock_guard<std::mutex> l(mu); tot+=n1; rep2+=r2; for(int i=0;i<100;i++) runlen[i]+=rl[i]; for(auto&p:m){ E&e=M[p.first]; e.n+=p.second.n; e.later+=p.second.later; e.self+=p.second.self; e.steps=p.second.steps; if(!e.seed){ e.seed=p.second.seed; e.cyc=p.second.cyc; } } });
    for(auto&x:th) x.join(); long cy=0,later=0; std::vector<std::pair<long,u64>> v,s; for(auto&p:M){ cy+=p.second.n; later+=p.second.later; v.push_back({p.second.n,p.first}); if(p.second.self) s.push_back({p.second.self,p.first}); } std::sort(v.rbegin(),v.rend()); std::sort(s.rbegin(),s.rend()); printf("L=%d: %.3g right ends, %ld cycles completed, %zu different cycle words; from cycle 4 on %ld\n",L,(double)tot,cy,M.size(),later); long acc=0; size_t i=0; for(double f:{0.25,0.5,0.75,0.9}){ while(i<v.size()&&acc<f*cy) acc+=v[i++].first; printf("  %.0f%% of all cycles use the %zu commonest words\n",f*100,i); } printf("  commonest words (count, steps, seen from cycle 4 on, followed by itself):"); for(size_t j=0;j<v.size()&&j<14;j++){ E&e=M[v[j].second]; printf(" %ld/%d/%ld/%ld",e.n,e.steps,e.later,e.self); } printf("\n  words that ever follow themselves: %zu;",s.size()); for(size_t j=0;j<s.size()&&j<12;j++){ E&e=M[s[j].second]; printf(" %ldx (%d steps, seen %ld)",e.self,e.steps,e.n); } printf("\n  same word many times in a row:"); for(int j=0;j<100;j++) if(runlen[j]) printf(" %d:%ld",j+1,runlen[j]); printf("; word A,B,A: %ld\n",rep2); }
