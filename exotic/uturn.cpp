// uturn seconds threads L0 : a line rides down, its right tip eats the ant's own chain (which ends H rows below in random rubbish), its left tip lays a chain. Does the ride ever turn round?
// A ride is recognised only by the motion: the turns repeat with some period P (60..1200) for at least 3 periods and the ant is displaced by exactly (0,+4) (up) or (0,-4) (down) per period.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <map>
#include <thread>
#include <mutex>
#include <chrono>
#include <algorithm>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),L0=atoi(av[3]); const int W=400,H=700,X0=150,Y0=350,NM=30000; std::mutex mu; long tot=0,down0=0; std::map<std::string,long> hist; std::vector<std::pair<int,std::string>> ex; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g(W*H,0); std::vector<uint32_t> tc; std::vector<uint8_t> t(NM+2); std::vector<short> X(NM+2),Y(NM+2); u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(L0*13+1)^(u64)T0.time_since_epoch().count(); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; long n1=0,d0=0; std::map<std::string,long> hh;
        while(el()<sec) for(int rep=0;rep<8;rep++){ n1++; for(uint32_t a:tc) g[a]=0; tc.clear(); auto put=[&](int x,int y){ size_t a=(size_t)(Y0+y)*W+X0+x; if(!g[a]){ g[a]=1; tc.push_back((uint32_t)a);} }; int T=(L0+(int)(rnd()%9))&~1,HH=14+(int)(rnd()%8); for(int x=0;x<=T;x++) put(x,0); put(0,-1); put(1,-1); for(int j=1;j<=HH;j++) put(T+(((j+2)>>1)&1),-j); int q=rnd()%4,a=1+rnd()%7,b=1+rnd()%7; std::string s="T="+std::to_string(T)+" H="+std::to_string(HH)+" "; for(int j=a;j>=-a;j--){ for(int i=-b;i<=b;i++){ if((int)(rnd()%8)<q){ size_t p=(size_t)(Y0-HH-1+j)*W+X0+T+i; g[p]^=1; tc.push_back((uint32_t)p); } s+=g[(size_t)(Y0-HH-1+j)*W+X0+T+i]?'#':'.'; } s+='/'; }
            int x=1,y=-1,h=2,n=0; bool hw=false; int per=0; for(;n<NM;n++){ size_t p=(size_t)(Y0+y)*W+X0+x; int c=g[p]; g[p]^=1; tc.push_back((uint32_t)p); t[n]=c; X[n]=x;Y[n]=y; if(n>=104&&t[n-104]==c) per++; else per=0; if(per>520){ hw=true; break; } h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(X0+x<4||X0+x>W-5||Y0+y<4||Y0+y>H-5) break; }
            // rides: scan for periods
            std::string rides; int i=400; int ups=0; while(i+200<n){ int best=0,dir=0; for(int P=60;P<=1100&&i+3*P+4<n;P+=2){ if(X[i+P]!=X[i]) continue; int dy=Y[i+P]-Y[i]; if(dy!=4&&dy!=-4) continue; if(t[i+7]!=t[i+7+P]||t[i+31]!=t[i+31+P]) continue; bool ok=true; for(int j=0;j<2*P&&ok;j++) if(t[i+j]!=t[i+j+P]) ok=false; if(ok){ best=P; dir=dy>0?1:-1; break; } } if(best){ int e=i+3*best; while(e<n&&t[e]==t[e-best]) e++; if(rides.empty()||rides.back()!=(dir>0?'U':'D')) rides+=dir>0?'U':'D'; if(dir>0) ups++; i=e; } else i+=60; }
            if(!rides.empty()&&rides[0]=='D') d0++; hh[rides.substr(0,12)]++; if(rides.find("DU")!=std::string::npos||rides.find("UD")!=std::string::npos){ std::lock_guard<std::mutex> l(mu); if(ex.size()<2000) ex.push_back({(int)rides.size(),rides+" "+s}); } }
        std::lock_guard<std::mutex> l(mu); tot+=n1; down0+=d0; for(auto&p:hh) hist[p.first]+=p.second; });
    for(auto&x:th) x.join(); printf("line about %d: %ld starts; rides seen in order (D = down, U = up, - = none):",L0,tot); std::vector<std::pair<long,std::string>> v; for(auto&p:hist) v.push_back({p.second,p.first.empty()?"-":p.first}); std::sort(v.rbegin(),v.rend()); for(auto&p:v) printf(" %s:%ld",p.second.c_str(),p.first); printf("\n"); std::sort(ex.begin(),ex.end(),[](auto&a,auto&b){return a.first>b.first;}); for(size_t i=0;i<ex.size()&&i<3;i++) printf("   %s\n",ex[i].second.c_str()); }
