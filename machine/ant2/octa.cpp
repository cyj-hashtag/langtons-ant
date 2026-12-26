// octa maxside maxcut threads : black octagon outlines (sides w x h, corners cut by s1..s4), white inside and outside; ant started anywhere next to the east side. Which run forever?
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
#include <set>
const int S=3072; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct Sh{ int a,b,s[4]; };
// outline: horizontal sides of a+1 cells, vertical sides of b+1 cells, cuts s: NE,NW,SW,SE
static void outline(const Sh&q,std::vector<std::pair<int,int>>&c){ std::set<std::pair<int,int>> o; int x=0,y=0; auto go=[&](int dx,int dy,int n){ for(int i=0;i<n;i++){ x+=dx;y+=dy;o.insert({x,y}); } }; o.insert({0,0}); go(0,1,q.b); go(-1,1,q.s[0]); go(-1,0,q.a); go(-1,-1,q.s[1]); go(0,-1,q.b+q.s[0]+q.s[3]-q.s[1]-q.s[2]); go(1,-1,q.s[2]); go(1,0,q.a+q.s[0]+q.s[1]-q.s[2]-q.s[3]); go(1,1,q.s[3]); c.assign(o.begin(),o.end()); if(x||y) c.clear(); }
int main(int ac,char**av){ int A=atoi(av[1]),Cm=atoi(av[2]),nt=atoi(av[3]); std::vector<Sh> J; for(int a=0;a<=A;a++) for(int b=0;b<=A;b++) for(int s=1;s<=Cm;s++) J.push_back({a,b,{s,s,s,s}}); std::atomic<size_t> nx{0}; std::mutex mu; long tot=0,good=0; struct G{int n,a,b,s,dx,y,h;long t;}; std::vector<G> L; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&]{ std::vector<uint8_t> g((size_t)S*S,0); std::vector<uint32_t> tch; std::vector<std::pair<int,int>> c; uint8_t ring[128]; for(;;){ size_t j=nx++; if(j>=J.size()) break; outline(J[j],c); if(c.empty()) continue; for(int dx=0;dx<=3;dx++) for(int y0=-1;y0<=J[j].b+1;y0++) for(int h0=0;h0<4;h0++){ for(uint32_t p:tch) g[p]=0; tch.clear(); for(auto&q:c){ size_t p=(size_t)(S/2+q.second)*S+S/2+q.first; g[p]=1; tch.push_back((uint32_t)p); }
                int x=S/2+dx,y=S/2+y0,h=h0,per=0,hw=0; long n=0; for(;n<400000;n++){ size_t p=(size_t)y*S+x; int cc=g[p]; g[p]^=1; tch.push_back((uint32_t)p); h=(h+(cc?3:1))&3; x+=DX[h]; y+=DY[h]; if(n>=104&&ring[(n-104)&127]==cc) per++; else per=0; ring[n&127]=(uint8_t)cc; if(per>1500){hw=1;break;} if(x<4||y<4||x>S-5||y>S-5) break; }
                std::lock_guard<std::mutex> l(mu); tot++; if(!hw){ good++; L.push_back({(int)c.size(),J[j].a,J[j].b,J[j].s[0],dx,y0,h0,n}); } } } });
    for(auto&x:th) x.join(); printf("starts tried %ld, no highway within 400000 steps: %ld\n",tot,good); std::sort(L.begin(),L.end(),[](auto&x,auto&y){return x.n!=y.n?x.n<y.n:x.t>y.t;}); for(size_t i=0;i<L.size()&&i<12;i++) printf("  %d black squares: sides %d x %d, cut %d, ant at dx %d y %d heading %d: still going after %ld steps\n",L[i].n,L[i].a,L[i].b,L[i].s,L[i].dx,L[i].y,L[i].h,L[i].t); }
