// clean Tmax Hmax maxsteps threads : elevators with nothing but the line (0..T), the tip state and the chain of H rows hanging from the right tip. How long do they last?
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
#include <map>
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct R{ int T,H,trips; long hw; int hmax; };
int main(int ac,char**av){ int TM=atoi(av[1]),HM=atoi(av[2]); long N=atol(av[3]); int nt=atoi(av[4]); const int W=3000,HH=6000,X0=1300,Y0=3000; std::vector<std::pair<int,int>> jobs; for(int T=4;T<=TM;T++) for(int H=1;H<=HM;H++) jobs.push_back({T,H}); std::atomic<size_t> ni{0}; std::vector<R> res(jobs.size()); std::vector<std::thread> th; for(int k=0;k<nt;k++) th.emplace_back([&]{ std::vector<uint8_t> g((size_t)W*HH,0); std::vector<uint32_t> tc; for(;;){ size_t j=ni++; if(j>=jobs.size()) break; int T=jobs[j].first,H=jobs[j].second; for(uint32_t a:tc) g[a]=0; tc.clear(); auto put=[&](int x,int y){ size_t a=(size_t)(Y0+y)*W+X0+x; if(!g[a]){ g[a]=1; tc.push_back((uint32_t)a);} }; for(int x=0;x<=T;x++) put(x,0); put(0,-1); put(1,-1); for(int i=1;i<=H;i++) put(T+(((i-1)%4==0||(i-1)%4==3)?1:2),-i);
            int x=1,y=-1,h=2,mid=T/2,trips=0,dir=-1,ext=0,per=0; long n=0; uint8_t ring[128]; memset(ring,2,128); long hw=0; int lo=0,hi=0; for(;n<N;n++){ size_t p=(size_t)(Y0+y)*W+X0+x; int c=g[p]; g[p]^=1; tc.push_back((uint32_t)p); if(ring[(n-104)&127]==c) per++; else per=0; ring[n&127]=c; if(per>700){ hw=n-800; break; } h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(y<lo)lo=y; if(y>hi)hi=y; if(X0+x<4||X0+x>W-5||Y0+y<4||Y0+y>HH-5){ hw=-2; break; } if(x==mid){ if(dir<0){ if(y<ext) ext=y; else if(y>ext+14){ trips++; dir=1; ext=y; } } else { if(y>ext) ext=y; else if(y<ext-14){ trips++; dir=-1; ext=y; } } } if(tc.size()>40000000){ std::sort(tc.begin(),tc.end()); tc.erase(std::unique(tc.begin(),tc.end()),tc.end()); } } res[j]={T,H,trips,n>=N?-1:hw,hi-lo}; } }); for(auto&t:th) t.join();
    std::map<int,int> h; for(auto&r:res) h[r.trips]++; printf("reversals: count"); for(auto&p:h) printf(" %d:%d",p.first,p.second); printf("\n"); std::sort(res.begin(),res.end(),[](const R&a,const R&b){return a.trips>b.trips;}); for(int i=0;i<14&&i<(int)res.size();i++) printf("  T=%d H=%d: %d reversals, highway at %ld, height %d\n",res[i].T,res[i].H,res[i].trips,res[i].hw,res[i].hmax); for(auto&r:res) if(r.hw<0) printf("  NOT FINISHED T=%d H=%d reversals %d code %ld height %d\n",r.T,r.H,r.trips,r.hw,r.hmax); }
