// wind known.txt boards threads TEND : net quarter turns of the ant around the centre of its visited box (sampled every 32 steps), largest rise (counter-clockwise) and largest fall (clockwise) up to TEND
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
typedef uint64_t u64; const int S=1024; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct Sim{ std::vector<uint8_t> g,v; std::vector<uint32_t> tch; Sim():g((size_t)S*S,0),v((size_t)S*S,0){} void clear(){ for(uint32_t a:tch){g[a]=0;v[a]=0;} tch.clear(); }
    // when: steps at which a new square is turned black (random boards); returns rise and fall
    void run(int TEND,const std::vector<int>&when,int&rise,int&fall,bool&hw){ int x=S/2,y=S/2,h=0,x0=x,x1=x,y0=y,y1=y,q=-1,W=0,lo=0,hiW=0; size_t k=0; rise=fall=0; uint8_t ring[128]; int per=0; hw=false; for(int n=0;n<TEND;n++){ size_t a=(size_t)y*S+x; if(!v[a]){ v[a]=1; tch.push_back((uint32_t)a); if(k<when.size()&&n>=when[k]){ g[a]^=1; k++; } } int c=g[a]; g[a]=(uint8_t)(c^1); if(n>=104&&ring[(n-104)&127]==c) per++; else per=0; ring[n&127]=(uint8_t)c; if(per>400){ hw=true; break; } h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(x<4||y<4||x>S-5||y>S-5) break;
            if((n&31)==31){ x0=std::min(x0,x);x1=std::max(x1,x);y0=std::min(y0,y);y1=std::max(y1,y); int cx=x0+x1,cy=y0+y1,qq=2*y>cy?(2*x>cx?0:1):(2*x>cx?3:2); if(q>=0){ int d=(qq-q)&3; if(d==1) W++; else if(d==3) W--; } q=qq; lo=std::min(lo,W); hiW=std::max(hiW,W); rise=std::max(rise,W-lo); fall=std::max(fall,hiW-W); } } } };
int main(int ac,char**av){ long NB=atol(av[2]); int nt=atoi(av[3]),TE=atoi(av[4]); { Sim s; FILE*f=fopen(av[1],"r"); char b[8192]; std::string out; while(fgets(b,8192,f)){ char*p=strtok(b," \n"); std::string n=p; int K=0; s.clear(); while((p=strtok(0," \n"))){ int x,y; if(sscanf(p,"%d,%d",&x,&y)==2){ size_t a=(size_t)(S/2+y)*S+S/2+x; s.g[a]=1; s.tch.push_back((uint32_t)a); K++; } } int r,l; bool hw; s.run(TE,{},r,l,hw); if(K<=10||K>=14) printf("%s:%d ",n.c_str(),r); } fclose(f); printf(" <- quarter turns of known spirals by step %d\n",TE); }
    std::atomic<long> nx{0}; std::mutex mu; std::vector<long> R(80,0),F(80,0); long hwn=0; std::vector<std::thread> th; for(int w=0;w<nt;w++) th.emplace_back([&,w]{ Sim s; u64 r=0x9E3779B97F4A7C15ull*(w+3)^4242; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; std::vector<long> r1(80,0),f1(80,0); long h1=0; while(nx.fetch_add(1)<NB){ s.clear(); std::vector<int> when(5); for(int&x:when) x=(int)(rnd()%1000); std::sort(when.begin(),when.end()); int a,b; bool hw; s.run(TE,when,a,b,hw); h1+=hw; r1[std::min(a,79)]++; f1[std::min(b,79)]++; } std::lock_guard<std::mutex> l(mu); hwn+=h1; for(int i=0;i<80;i++){R[i]+=r1[i];F[i]+=f1[i];} }); for(auto&x:th) x.join();
    auto pr=[&](const char*n,std::vector<long>&V){ printf("%s, share of random boards with at least n quarter turns:",n); long c=0; std::vector<double> q(80); for(int i=79;i>=0;i--){ c+=V[i]; q[i]=(double)c/NB; } for(int i=4;i<80;i+=2) if(q[i]>0) printf(" %d:%.2g",i,q[i]); printf("\n"); }; pr("counter-clockwise",R); pr("clockwise",F); printf("on the highway by step %d: %.1f%%\n",TE,100.0*hwn/NB); }
