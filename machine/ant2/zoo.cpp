// zoo boards steps threads : natural frequency of every periodic straight motion (period 2..140) in random boards with 4-6 squares, and which motion follows which around a corner
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <map>
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
typedef uint64_t u64; const int S=1024; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
static std::string canon(const std::string&w){ int n=(int)w.size(),i=0,j=1,k=0; while(i<n&&j<n&&k<n){ char a=w[(i+k)%n],b=w[(j+k)%n]; if(a==b){k++;continue;} if(a>b) i+=k+1; else j+=k+1; if(i==j) j++; k=0; } int s=std::min(i,j); return w.substr(s)+w.substr(0,s); }
struct Seg{ int s,e,p,dx,dy; std::string w; };
int main(int ac,char**av){ long NB=atol(av[1]); int N=atoi(av[2]),nt=atoi(av[3]); std::atomic<long> nx{0}; std::mutex mu; std::map<std::string,std::pair<long,long>> cnt; std::map<std::string,std::vector<int>> mv; std::map<std::string,long> tr; std::atomic<long> hw{0},stepsT{0}; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ std::vector<uint8_t> g((size_t)S*S,0),v((size_t)S*S,0); std::vector<uint32_t> tch; std::vector<uint8_t> t(N+2); std::vector<int16_t> px(N+2),py(N+2); std::vector<uint8_t> hd(N+2); u64 r=88172645463325252ull+w*1000003ull*7919; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; std::map<std::string,std::pair<long,long>> c1; std::map<std::string,std::vector<int>> m1; std::map<std::string,long> t1;
        while(nx.fetch_add(1)<NB){ for(uint32_t a:tch){g[a]=0;v[a]=0;} tch.clear(); int K=4+rnd()%3; std::vector<int> when(K); for(int&x:when) x=(int)(rnd()%1000); std::sort(when.begin(),when.end()); int x=S/2,y=S/2,h=0,k=0,n=0,per=0; for(;n<N;n++){ size_t a=(size_t)y*S+x; if(!v[a]){ v[a]=1; tch.push_back((uint32_t)a); if(k<K&&n>=when[k]){ g[a]^=1; k++; } } px[n]=(int16_t)x; py[n]=(int16_t)y; hd[n]=(uint8_t)h; int c=g[a]; t[n]=(uint8_t)c; g[a]=(uint8_t)(c^1); h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(n>=104&&t[n]==t[n-104]) per++; else per=0; if(per>520){ hw++; n++; break; } if(x<4||y<4||x>S-5||y>S-5) break; }
            int M=n-(per>520?620:0); if(M<200) continue; stepsT+=M; std::vector<Seg> G; std::vector<uint8_t> cov(M,0);
            for(int p=2;p<=140;p++){ int need=std::max(p*3/2,40-p); int run=0; for(int i=p;i<=M;i++){ if(i<M&&t[i]==t[i-p]&&!cov[i]) run++; else { if(run>=need){ int e=i,s=i-run-p; if(hd[e-1]==hd[e-1-p]){ int dx=px[e-1]-px[e-1-p],dy=py[e-1]-py[e-1-p]; if(dx||dy){ std::string u(p,'R'); for(int j=0;j<p;j++) if(t[s+j]) u[j]='L'; G.push_back({s,e,p,dx,dy,canon(u)}); } } for(int j=s;j<e;j++) cov[j]=1; } run=0; } } }
            std::sort(G.begin(),G.end(),[](const Seg&a,const Seg&b){return a.s<b.s;}); for(size_t i=0;i<G.size();i++){ auto&z=c1[G[i].w]; z.first++; z.second+=G[i].e-G[i].s; auto&m=m1[G[i].w]; if(m.empty()) m={G[i].p,G[i].dx,G[i].dy}; if(i+1<G.size()&&G[i+1].s-G[i].e<=400&&G[i+1].s>=G[i].e-8){ auto&a=G[i];auto&b=G[i+1]; int cr=a.dx*b.dy-a.dy*b.dx,dt=a.dx*b.dx+a.dy*b.dy; const char*q=cr>0?"left":cr<0?"right":dt>0?"straight":"back"; char bf[64]; sprintf(bf,"%d>%d %s",a.p,b.p,q); t1[bf]++; } } }
        std::lock_guard<std::mutex> l(mu); for(auto&z:c1){ cnt[z.first].first+=z.second.first; cnt[z.first].second+=z.second.second; mv[z.first]=m1[z.first]; } for(auto&z:t1) tr[z.first]+=z.second; });
    for(auto&x:th) x.join(); std::vector<std::pair<std::string,std::pair<long,long>>> L(cnt.begin(),cnt.end()); std::sort(L.begin(),L.end(),[](auto&a,auto&b){return a.second.second>b.second.second;}); printf("boards %ld, chaotic steps %.3g, %ld reached the highway; different periodic straight motions %zu\n",NB,(double)stepsT,(long)hw,L.size()); for(size_t i=0;i<L.size()&&i<16;i++){ auto&m=mv[L[i].first]; printf("  period %3d move (%d,%d): %8ld times, %10ld steps | %s\n",m[0],m[1],m[2],L[i].second.first,L[i].second.second,L[i].first.substr(0,70).c_str()); }
    std::vector<std::pair<std::string,long>> T(tr.begin(),tr.end()); std::sort(T.begin(),T.end(),[](auto&a,auto&b){return a.second>b.second;}); printf("which motion follows which (periods, turn):"); for(size_t i=0;i<T.size()&&i<40;i++) printf(" %s:%ld;",T[i].first.c_str(),T[i].second); printf("\n"); }
