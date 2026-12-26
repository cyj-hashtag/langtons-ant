// wtime known.txt boards threads TEND : a 32-step block counts as "wall" if its turns repeat those p steps earlier for some p in {20,24,30,32,44,48}. Largest number of wall blocks among 48 consecutive blocks (1536 steps).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
typedef uint64_t u64; typedef uint32_t u32; const int S=1024; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct Sim{ std::vector<uint8_t> g,v; std::vector<u32> tch; Sim():g((size_t)S*S,0),v((size_t)S*S,0){} void clear(){ for(u32 a:tch){g[a]=0;v[a]=0;} tch.clear(); }
    int run(int TEND,const std::vector<int>&when,int&at){ int x=S/2,y=S/2,h=0,best=0,per=0; size_t k=0; uint8_t ring[128]; u32 acc=0,p1=0x55555555u,p2=0x55555555u; u64 hist=0; at=0; for(int n=0;n<TEND;n++){ size_t a=(size_t)y*S+x; if(!v[a]){ v[a]=1; tch.push_back((u32)a); if(k<when.size()&&n>=when[k]){ g[a]^=1; k++; } } int c=g[a]; g[a]=(uint8_t)(c^1); if(n>=104&&ring[(n-104)&127]==c) per++; else per=0; ring[n&127]=(uint8_t)c; if(per>400) break; h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(x<4||y<4||x>S-5||y>S-5) break; acc=acc*2+c;
            if((n&31)==31){ auto sh=[&](int p)->u32{ return p<32?((acc>>p)|(p1<<(32-p))):p==32?p1:((p1>>(p-32))|(p2<<(64-p))); }; int m=acc==sh(20)||acc==sh(24)||acc==sh(30)||acc==sh(32)||acc==sh(44)||acc==sh(48); hist=hist*2+m; int c48=__builtin_popcountll(hist&((1ull<<48)-1)); if(c48>best){best=c48;at=n;} p2=p1; p1=acc; } } return best; } };
int main(int ac,char**av){ long NB=atol(av[2]); int nt=atoi(av[3]),TE=atoi(av[4]); { Sim s; FILE*f=fopen(av[1],"r"); char b[8192]; while(fgets(b,8192,f)){ char*p=strtok(b," \n"); std::string n=p; int K=0; s.clear(); while((p=strtok(0," \n"))){ int x,y; if(sscanf(p,"%d,%d",&x,&y)==2){ size_t a=(size_t)(S/2+y)*S+S/2+x; s.g[a]=1; s.tch.push_back((u32)a); K++; } } int at; int r=s.run(TE,{},at); if(K<=10||K>=14) printf("%s:%d ",n.c_str(),r); } fclose(f); printf(" <- wall blocks (of 48) of known spirals by step %d\n",TE); }
    std::atomic<long> nx{0}; std::mutex mu; std::vector<long> R(64,0); std::vector<std::thread> th; for(int w=0;w<nt;w++) th.emplace_back([&,w]{ Sim s; u64 r=0x9E3779B97F4A7C15ull*(w+3)^4242; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; std::vector<long> r1(64,0); while(nx.fetch_add(1)<NB){ s.clear(); std::vector<int> when(5); for(int&x:when) x=(int)(rnd()%1000); std::sort(when.begin(),when.end()); int at; r1[s.run(TE,when,at)]++; } std::lock_guard<std::mutex> l(mu); for(int i=0;i<64;i++) R[i]+=r1[i]; }); for(auto&x:th) x.join(); printf("share of random boards reaching n wall blocks:"); long c=0; std::vector<double> q(64); for(int i=63;i>=0;i--){ c+=R[i]; q[i]=(double)c/NB; } for(int i=1;i<64;i++) if(q[i]>0) printf(" %d:%.2g",i,q[i]); printf("\n"); }
