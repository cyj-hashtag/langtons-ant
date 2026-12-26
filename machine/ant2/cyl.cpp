// cyl A seeds steps threads : Langton's ant on the cylinder Z^2/<(a,b)>, all 1<=a<=A, 0<=b<=A. Finds every regime that becomes periodic in time.
// A regime whose displacement per period is much shorter than (a,b) is a straight wall (or a highway) that supports its own next layer.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <thread>
#include <mutex>
#include <atomic>
#include <algorithm>
#include <cmath>
typedef uint64_t u64;
struct Rng{ u64 s; u64 operator()(){ s^=s<<13; s^=s>>7; s^=s<<17; return s; } };
static std::string canon(const std::string&w){ int n=(int)w.size(),i=0,j=1,k=0; while(i<n&&j<n&&k<n){ char a=w[(i+k)%n],b=w[(j+k)%n]; if(a==b){k++;continue;} if(a>b) i+=k+1; else j+=k+1; if(i==j) j++; k=0; } int s=std::min(i,j); return w.substr(s)+w.substr(0,s); }
struct Rec{ int p,dx,dy; long n; std::set<std::pair<int,int>> T; };
int main(int ac,char**av){ int A=atoi(av[1]),R=atoi(av[2]); long N=atol(av[3]); int nt=atoi(av[4]); const int H=1<<15,M=60000; std::map<std::string,Rec> all; std::mutex mu; std::atomic<int> job{0}; std::atomic<long> per{0},non{0},out{0}; int nj=A*(A+1); std::vector<std::thread> th; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
    for(int t=0;t<nt;t++) th.emplace_back([&]{ std::vector<uint8_t> g; std::string tu; std::vector<int> pi(M); for(;;){ int j=job++; if(j>=nj) break; int a=1+j/(A+1),b=j%(A+1); g.assign((size_t)a*H,0);
            for(int r=0;r<R;r++){ std::fill(g.begin(),g.end(),0); Rng q{(u64)(j*1000003ull+r*7919ull+88172645463325252ull)}; for(int i=0;i<8;i++) q(); int h=(int)(4+q()%12); if(r) for(int x=0;x<a;x++) for(int y=-h;y<=h;y++) if((q()>>20)&1) g[(size_t)x*H+H/2+y]=1;
                int x=0,y=H/2,d=0; std::string tr; tr.reserve(1<<20); long s=0; bool esc=false; std::vector<uint8_t> T; T.reserve(1<<20); long keep=0; std::vector<uint8_t> ring(M); long X=0,Y=0; std::vector<int> px(M),py(M);
                for(;s<N;s++){ uint8_t&c=g[(size_t)x*H+y]; int tL=c; c^=1; d=(d+(tL?3:1))&3; ring[s%M]=(uint8_t)tL; X+=DX[d]; Y+=DY[d]; px[s%M]=(int)X; py[s%M]=(int)Y; x+=DX[d]; y+=DY[d]; if(x>=a){x-=a;y-=b;} else if(x<0){x+=a;y+=b;} if(y<4||y>H-5){ esc=true; s++; break; } }
                if(s<M){ out++; continue; } // turns of the last M steps, newest first
                std::string w(M,'R'); for(int i=0;i<M;i++) if(ring[((s-1-i)%M+M)%M]) w[i]='L'; pi[0]=0; for(int i=1;i<M;i++){ int k=pi[i-1]; while(k&&w[i]!=w[k]) k=pi[k-1]; if(w[i]==w[k]) k++; pi[i]=k; } int p=M-pi[M-1];
                if(p>M/3){ non++; if(esc) out++; continue; } per++; std::string u(w.begin(),w.begin()+p); std::reverse(u.begin(),u.end()); int i1=(int)((s-1)%M),i0=(int)((s-1-p)%M); int dx=px[i1]-px[i0],dy=py[i1]-py[i0]; std::string c=canon(u); std::lock_guard<std::mutex> l(mu); Rec&z=all[c]; if(!z.n){ z.p=p; z.dx=dx; z.dy=dy; z.n=0; } z.n++; if(z.T.size()<4000) z.T.insert({a,b}); } } });
    for(auto&x:th) x.join(); std::vector<std::pair<std::string,Rec>> L(all.begin(),all.end()); printf("cylinders %d, runs periodic %ld, not periodic %ld, left the grid early %ld, different periodic words %zu\n",nj,(long)per,(long)non,(long)out,L.size());
    // straight regimes: displacement clearly shorter than the circumference on some cylinder
    std::sort(L.begin(),L.end(),[](auto&x,auto&y){ return x.second.T.size()!=y.second.T.size()?x.second.T.size()>y.second.T.size():x.second.p<y.second.p; }); int k=0; for(auto&z:L){ double D=std::hypot(z.second.dx,z.second.dy),mx=0; for(auto&t:z.second.T) mx=std::max(mx,std::hypot(t.first,t.second)); if(mx<2.0*std::max(D,1.0)) continue; if(k++<70) printf("period %5d move (%d,%d) runs %ld cylinders %zu e.g. (%d,%d) (%d,%d) | %s\n",z.second.p,z.second.dx,z.second.dy,z.second.n,z.second.T.size(),z.second.T.begin()->first,z.second.T.begin()->second,z.second.T.rbegin()->first,z.second.T.rbegin()->second,z.second.p<=130?z.first.c_str():(z.first.substr(0,60)+"...").c_str()); } printf("straight regimes: %d\n",k); }
