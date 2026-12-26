// ring type seconds threads side : closed rings built from one wall type, corners random, evolved to turn as many left corners in a row as possible (any wall type counts afterwards). Is there an endless one?
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <atomic>
#include <chrono>
#include <algorithm>
typedef uint64_t u64; const int S=1024,O=430; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; static const int PS[]={16,20,24,30,32,44,48};
struct W{ const char*name; std::vector<std::string> r; }; static std::vector<W> T={ {"32-step",{"XX..","XXXX","XX.."}},{"24-step",{"XX..","....","..XX"}},{"20-step one line",{"XX"}},{"20-step three lines",{"XX","XX","XX"}},{"16-step",{".XX.","..XX",".XX.","..XX"}},{"48b",{".XXXX...","........","X....XXX"}} };
struct Gen{ int a,b,ph[4],sx,sy,sh; std::vector<uint8_t> box[4]; }; const int B=11;
struct Seg{ int s,e,dx,dy; };
struct Sim{ std::vector<uint8_t> g; std::vector<uint32_t> tch; std::vector<uint8_t> t,hd,cov; std::vector<int16_t> px,py; std::vector<Seg> G; Sim():g((size_t)S*S,0){}
    inline void flip(int x,int y){ size_t p=(size_t)y*S+x; g[p]^=1; tch.push_back((uint32_t)p); } inline void set(int x,int y,int v){ size_t p=(size_t)y*S+x; if(g[p]!=v){ g[p]=v; tch.push_back((uint32_t)p);} }
    // number of left corners in a row from the start; hw=true if a highway was seen
    int eval(const W&w,const Gen&q,int maxc,int&steps,bool&hw){ for(uint32_t p:tch) g[p]=0; tch.clear(); int D=(int)w.r.size(),wd=(int)w.r[0].size(); auto P=[&](int d,int along,int ph){ return w.r[d][(((along+ph)%wd)+wd)%wd]=='X'; };
        // outer rectangle x 0..a, y 0..b. top: moving west, along=x; right: moving north, along=-y; bottom: moving east, along=-x; left: moving south, along=y
        for(int d=0;d<D;d++){ for(int x=d;x<=q.a-d;x++){ if(P(d,x,q.ph[0])) set(O+x,O+q.b-d,1); if(P(d,-x,q.ph[2])) set(O+x,O+d,1); } for(int y=d;y<=q.b-d;y++){ if(P(d,-y,q.ph[1])) set(O+q.a-d,O+y,1); if(P(d,y,q.ph[3])) set(O+d,O+y,1); } }
        int cx[4]={O+q.a,O,O,O+q.a},cy[4]={O+q.b,O+q.b,O,O}; for(int c=0;c<4;c++) for(int i=0;i<B*B;i++) if(q.box[c][i]){ int u=i%B-2,v=i/B-2; int x=(c==0||c==3)?cx[c]-u:cx[c]+u,y=(c<2)?cy[c]-v:cy[c]+v; flip(x,y); }
        int x=O+q.a+q.sx,y=O+q.sy,h=q.sh,per=0,n=0,N=0; hw=false; int best=0; for(int stage=6000;;stage*=2){ if(stage>200000) stage=200000; if((int)t.size()<stage+2){ t.resize(stage+2);hd.resize(stage+2);px.resize(stage+2);py.resize(stage+2);cov.resize(stage+2);} bool edge=false; for(;n<stage;n++){ if(x<4||y<4||x>S-5||y>S-5){ edge=true; break; } size_t p=(size_t)y*S+x; int c=g[p]; px[n]=x;py[n]=y;hd[n]=h; t[n]=c; g[p]=c^1; tch.push_back((uint32_t)p); h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(n>=104&&t[n]==t[n-104]) per++; else per=0; if(per>900){ hw=true; n++; break; } }
            int M=n; G.clear(); std::fill(cov.begin(),cov.begin()+M,0); for(int p:PS){ int need=std::max((int)(p*1.1),42-p),run=0; for(int i=p;i<=M;i++){ if(i<M&&t[i]==t[i-p]&&!cov[i]) run++; else { if(run>=need){ int e=i,s=i-run-p; if(hd[e-1]==hd[e-1-p]){ int dx=px[e-1]-px[e-1-p],dy=py[e-1]-py[e-1-p]; if((dx==0)!=(dy==0)) G.push_back({s,e,dx,dy}); } for(int j=s;j<e;j++) cov[j]=1; } run=0; } } } std::sort(G.begin(),G.end(),[](const Seg&a,const Seg&b){return a.s<b.s;});
            int c=0,last=0; bool broke=false; if(G.empty()||G[0].s>400) broke=true; else { last=G[0].e; for(size_t i=1;i<G.size();i++){ auto&A=G[i-1];auto&Bb=G[i]; int cr=A.dx*Bb.dy-A.dy*Bb.dx,dt=A.dx*Bb.dx+A.dy*Bb.dy; if(Bb.s-A.e>400||!(cr>0||(cr==0&&dt>0))){ broke=true; break; } if(cr>0) c++; last=Bb.e; } } best=c; steps=last; if(broke||hw||edge||c>=maxc||stage>=200000||M-last>900) return best; } } };
int main(int ac,char**av){ const W&w=T[atoi(av[1])]; const int STG=ac>5?atoi(av[5]):1500; double sec=atof(av[2]); int nt=atoi(av[3]),L=atoi(av[4]); std::mutex mu; std::atomic<long> ev{0}; std::vector<long> H(400,0); int gb=0; std::string gs; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ Sim s; u64 r=0x9E3779B97F4A7C15ull*(k+1)^999; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; long e1=0; std::vector<long> h1(400,0); auto fresh=[&]{ Gen q; q.a=L+rnd()%8; q.b=L+rnd()%8; for(int&p:q.ph) p=rnd()%8; q.sx=(int)(rnd()%4); q.sy=(int)(rnd()%9)-1; q.sh=rnd()%4; for(auto&b:q.box){ b.assign(B*B,0); int d=rnd()%4; if(d) for(auto&z:b) z=(int)(rnd()%12)<d; } return q; };
        while(el()<sec){ Gen q; int f=-1,st=0,steps; bool hw; for(int i=0;i<40;i++){ Gen z=fresh(); int v=s.eval(w,z,120,steps,hw); e1++; if(v>f){f=v;q=z;} } int stag=0; while(stag<STG&&f<120&&el()<sec){ Gen z=q; int m=1+rnd()%4; for(int i=0;i<m;i++){ int u=rnd()%20; if(u==0) z.a+=(int)(rnd()%3)-1; else if(u==1) z.b+=(int)(rnd()%3)-1; else if(u==2) z.ph[rnd()%4]=rnd()%8; else if(u==3){ z.sx=(int)(rnd()%4); z.sy=(int)(rnd()%9)-1; z.sh=rnd()%4; } else z.box[rnd()%4][rnd()%(B*B)]^=1; } int v=s.eval(w,z,120,steps,hw); e1++; if(v>=f){ if(v>f) stag=0; f=v; q=z; } stag++; }
            h1[std::min(f,399)]++; if(f>gb){ std::lock_guard<std::mutex> l(mu); if(f>gb){ gb=f; s.eval(w,q,120,steps,hw); int n=0; char b[200]; sprintf(b,"ring %d x %d, %d corners in %d steps",q.a,q.b,f,steps); gs=b; } } }
        std::lock_guard<std::mutex> l(mu); ev+=e1; for(int i=0;i<400;i++) H[i]+=h1[i]; });
    for(auto&x:th) x.join(); printf("%s, side about %d: %.3g rings tested; best corners in a row per evolution run:",w.name,L,(double)ev); for(int i=0;i<400;i++) if(H[i]) printf(" %d:%ld",i,H[i]); printf("\n   best: %s\n",gs.c_str()); }
