// cylmed A B MOD "black classes" seconds threads c1x c1y ... : ant on a cylinder (points that differ by c are the same), in front of it striped ground: (x,y) is black if (A x + B y) mod MOD is one of the classes.
// Random junk in the first rows. Prints every periodic motion upwards: circumference c, period, displacement, how often. Vertical entries on x+y even.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <map>
#include <chrono>
#include <sstream>
#include <cmath>
#include <algorithm>
typedef uint64_t u64; typedef uint8_t u8;
int main(int ac,char**av){ const int A=atoi(av[1]),Bb=atoi(av[2]),MOD=atoi(av[3]); std::vector<u8> cls(MOD,0); { std::stringstream s(av[4]); int k; while(s>>k) cls[k]=1; } double sec=atof(av[5]); int nt=atoi(av[6]); struct C{ int L,h; }; std::vector<C> cs; for(int i=7;i+1<ac;i+=2){ int a=atoi(av[i]),b=atoi(av[i+1]); if(a<0){ a=-a; b=-b; } cs.push_back({a,b}); } // (x,y) ~ (x+L,y+h)
    std::mutex mu; struct R{ long n=0; std::string w; long at=0; }; std::map<std::string,R> res; std::vector<long> tries(cs.size(),0); auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th; u64 base=(u64)T0.time_since_epoch().count();
    for(int t=0;t<nt;t++) th.emplace_back([&,t]{ u64 s=(base^(0x9E3779B97F4A7C15ull*(t+1)))|1; auto rn=[&]{ s^=s<<13; s^=s>>7; s^=s<<17; return s*0x2545F4914F6CDD1Dull>>20; }; for(int i=0;i<9;i++) rn(); const int HT=4096,TS=1<<15; std::vector<u8> tw(TS*4); std::map<std::string,R> loc; std::vector<long> tl(cs.size(),0);
        while(el()<sec){ int ci=rn()%cs.size(); const int L=cs[ci].L,h=cs[ci].h; tl[ci]++; std::vector<u8> g((size_t)L*HT); auto md=[&](int a){ a%=MOD; return a<0?a+MOD:a; }; const int Y0=600; int J=2+rn()%12,dens=20+rn()%200; for(int x=0;x<L;x++) for(int y=0;y<HT;y++){ int lev=y-Y0-(int)std::lround((double)h*x/L); u8 v=lev>=J?cls[md(A*x+Bb*(y-Y0))]:lev>=0?((int)(rn()&511)<dens?1:0):0; g[(size_t)y*L+x]=v; }
            int x=rn()%L,y=Y0+J/2+(int)std::lround((double)h*x/L); if((x+y-Y0)&1) y++; int d=(rn()&1)?0:2; long X=x,Y=y; int n=0; bool ok=true; std::vector<long> xs,ys; xs.reserve(TS*4+1); ys.reserve(TS*4+1); int per=0;
            for(;n<TS*4;){ u8&c=g[(size_t)y*L+x]; int cc=c; c^=1; tw[n]=cc; xs.push_back(X); ys.push_back(Y); n++; d=(d+(cc?3:1))&3; if(d==0){ y++; Y++; } else if(d==2){ y--; Y--; } else if(d==1){ x++; X++; if(x==L){ x=0; y-=h; } } else { x--; X--; if(x<0){ x=L-1; y+=h; } } if(y<20||y>HT-20){ ok=y>20; break; }
                if(n%4096==0){ // periodic?
                    for(int p=2;p<=1500&&!per;p+=2){ bool e=true; for(int i=1;i<=std::max(1500,2*p)&&e;i++) if(tw[n-i]!=tw[n-i-p]) e=false; if(e) per=p; } if(per) break; } }
            if(per){ long dx=xs[n-1]-xs[n-1-per],dy=ys[n-1]-ys[n-1-per]; int q=n; while(q>per&&tw[q-1]==tw[q-1-per]) q--; char bf[200]; // height change per period along the axis of the cylinder
                double up=dy-(double)h*dx/L; snprintf(bf,200,"c=(%d,%d) period %d step (%ld,%ld) %s",L,h,per,dx,dy,up>0?"up":"down"); auto&r=loc[bf]; if(!r.n){ r.w.assign(per,' '); for(int i=0;i<per;i++) r.w[i]=tw[n-per+i]?'L':'R'; r.at=q; } r.n++; } }
        std::lock_guard<std::mutex> l(mu); for(auto&p:loc){ auto&r=res[p.first]; if(!r.n) r=p.second; else r.n+=p.second.n; } for(size_t i=0;i<cs.size();i++) tries[i]+=tl[i]; });
    for(auto&x:th) x.join(); for(size_t i=0;i<cs.size();i++) printf("c=(%d,%d): %ld tries\n",cs[i].L,cs[i].h,tries[i]); std::vector<std::pair<long,std::string>> v; for(auto&p:res) v.push_back({p.second.n,p.first}); std::sort(v.rbegin(),v.rend()); int k=0; for(auto&p:v) if(p.second.find(" up")!=std::string::npos&&k++<60) printf("%6ld x %s  %s\n",p.first,p.second.c_str(),res[p.second].w.substr(0,140).c_str()); }
