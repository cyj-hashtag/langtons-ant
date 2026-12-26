// chain boards steps threads tmax : longest natural runs of left corners built with ANY periodic wall. A wall = periodic straight motion (period 10..48, not the highway) of at least 2.4 periods and 44 steps.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <map>
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
typedef uint64_t u64; const int S=1024; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; static const int PS[]={10,12,14,20,24,30,32,44,48};
struct Seg{ int s,e,p,dx,dy; };
int main(int ac,char**av){ long NB=atol(av[1]); int N=atoi(av[2]),nt=atoi(av[3]),TM=atoi(av[4]); std::atomic<long> nx{0}; std::mutex mu; long H[4][40]={{0}}; std::atomic<long> steps{0}; struct Best{ int c; std::string b,sq; }; std::vector<Best> top; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ std::vector<uint8_t> g((size_t)S*S,0),v((size_t)S*S,0); std::vector<uint32_t> tch; std::vector<uint8_t> t(N+2),hd(N+2); std::vector<int16_t> px(N+2),py(N+2); u64 r=0x9E3779B97F4A7C15ull*(w+1)^88172645463325252ull; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; long h1[4][40]={{0}}; std::vector<Best> t1; std::vector<u64> B((N>>6)+4); std::vector<uint8_t> cov(N+2);
        while(nx.fetch_add(1)<NB){ for(uint32_t a:tch){g[a]=0;v[a]=0;} tch.clear(); int K=4+rnd()%4; std::vector<int> when(K); for(int&x:when) x=(int)(rnd()%TM); std::sort(when.begin(),when.end()); std::string sq; int x=S/2,y=S/2,h=0,k=0,n=0,per=0; for(;n<N;n++){ size_t a=(size_t)y*S+x; if(!v[a]){ v[a]=1; tch.push_back((uint32_t)a); if(k<K&&n>=when[k]){ g[a]^=1; k++; char q[24]; sprintf(q,"%s%d,%d",sq.empty()?"":" ",x-S/2,y-S/2); sq+=q; } } px[n]=(int16_t)x; py[n]=(int16_t)y; hd[n]=(uint8_t)h; int c=g[a]; t[n]=(uint8_t)c; g[a]=(uint8_t)(c^1); h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(n>=104&&t[n]==t[n-104]) per++; else per=0; if(per>420){ n++; break; } if(x<4||y<4||x>S-5||y>S-5) break; }
            int M=n-(per>420?520:0); if(M<200) continue; steps+=M; std::vector<Seg> G; std::fill(cov.begin(),cov.begin()+M,0); for(int p:PS){ int need=std::max((int)(p*1.4),44-p); int run=0; const uint8_t*T=t.data(); for(int i=p;i<=M;i++){ if(i<M&&T[i]==T[i-p]&&!cov[i]) run++; else { if(run>=need){ int e=i,s=i-run-p; if(hd[e-1]==hd[e-1-p]){ int dx=px[e-1]-px[e-1-p],dy=py[e-1]-py[e-1-p]; if((dx==0)!=(dy==0)) G.push_back({s,e,p,dx,dy}); } for(int j=s;j<e;j++) cov[j]=1; } run=0; } } }
            std::sort(G.begin(),G.end(),[](const Seg&a,const Seg&b){return a.s<b.s;}); for(int lim=0;lim<2;lim++){ int gapmax=lim?400:200,c=0,best=0,bi=0,st=0; for(size_t i=1;i<G.size();i++){ auto&a=G[i-1];auto&b=G[i]; int gp=b.s-a.e,cr=a.dx*b.dy-a.dy*b.dx,dt=a.dx*b.dx+a.dy*b.dy; if(gp<=gapmax&&(cr>0||(cr==0&&dt>0))){ if(c==0) st=(int)i-1; c+=cr>0; } else c=0; if(c>best){best=c;bi=(int)i;} } h1[lim][std::min(best,39)]++;
                if(lim==0&&best>=5){ std::string d; int i0=std::max(0,bi-best-3); for(int i=i0;i<=bi+1&&i<(int)G.size();i++){ char q[64]; sprintf(q," %d:%d%c%d",G[i].s,G[i].p,G[i].dx>0?'E':G[i].dx<0?'W':G[i].dy>0?'N':'S',G[i].e-G[i].s); d+=q; } t1.push_back({best,d,sq}); if(t1.size()>400){ std::sort(t1.begin(),t1.end(),[](auto&a,auto&b){return a.c>b.c;}); t1.resize(60);} } } }
        std::lock_guard<std::mutex> l(mu); for(int a=0;a<2;a++) for(int i=0;i<40;i++) H[a][i]+=h1[a][i]; top.insert(top.end(),t1.begin(),t1.end()); });
    for(auto&x:th) x.join(); printf("boards %ld, chaotic steps %.3g\n",NB,(double)steps); for(int a=0;a<2;a++){ printf("left corners in a row with any wall, gaps up to %d:",a?400:200); for(int i=0;i<40;i++) if(H[a][i]) printf(" %d:%ld",i,H[a][i]); printf("\n"); } std::sort(top.begin(),top.end(),[](auto&a,auto&b){return a.c>b.c;}); for(size_t i=0;i<top.size()&&i<14;i++) printf("%d corners |%s | %s\n",top[i].c,top[i].b.c_str(),top[i].sq.c_str()); }
