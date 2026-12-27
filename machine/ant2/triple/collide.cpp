// collide configs.txt threads seconds [seed] : real ant, two laps per cycle (A, then B), everything outside the crossing prepared; random squares at the crossing; reports motions that repeat (shift (2,2) per cycle)
// file: N ; per configuration: name  xc yc (crossing)  px py pw ph (zone for the random patch)  maxs(side of the patch)   xa ya ha  xb yb hb   n  x y ...(black squares)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <string>
#include <vector>
#include <fstream>
#include <map>
#include <thread>
#include <mutex>
#include <atomic>
#include <chrono>
#include <algorithm>
using namespace std; typedef uint64_t u64; typedef uint8_t u8; static const int W=512; static const int DP[4]={W,1,-W,-1};
struct Conf{ string name; int xc,yc,px,py,pw,ph,ms; int a[3],b[3]; vector<int> sq; vector<u8> base; };
struct Hit{ long n=0; int conf; u64 seed; int steps[2]; int rel[2][3]; int kind[2]; int cyc; };
static vector<Conf> C; static map<u64,Hit> H; static mutex mu; static atomic<long> trials{0},st_[8]; static atomic<bool> stop_{false};
static inline u64 nxt(u64&s){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
struct Sim{ vector<u8> g; vector<int> log; int cur=-1; Sim():g(W*W){ log.reserve(1<<17); }
    // one pass; returns 0 fail, else kind of the wall it leaves on (1 west, 2 north); steps, pose relative to the shift
    int pass(int x,int y,int h,int m,const Conf&c,bool isB,int&steps,int*rel){ int p=y*W+x; u64 hist=0; int per=0,fs=0,fr[3]={0,0,0},fk=0; int rem=max(0,8-m); int xl=c.xc-14-7*rem,yt=c.yc+14+7*rem; for(int n=1;n<=3600;n++){ u8 col=g[p]; g[p]=col^1; log.push_back(p); h=(h+(col?3:1))&3; bool same=((hist>>31)&1)==col; hist=hist<<1|col; per=same?per+1:0; p+=DP[h]; int X=p%W,Y=p/W; if(X<6||X>W-7||Y<6||Y>W-7) return 0;
            if(per==0) fs=0; if(per>=72&&(X<c.xc-10||Y>c.yc+12)&&(!fs||X<xl||Y>yt)){ // displacement of the last 32 turns
                int dx=0,dy=0,hh=h; for(int i=0;i<32;i++){ int cc=(int)(hist>>i&1); dx+=(hh==1)-(hh==3); dy+=(hh==0)-(hh==2); hh=(hh+(cc?1:3))&3; } int k=dx==-4&&dy==0?1:dx==0&&dy==4?2:0; if(k){ if(!fs){ fs=n; fr[0]=X-2*m; fr[1]=Y-2*m; fr[2]=h; fk=k; } if(X<xl||Y>yt){ steps=fs; memcpy(rel,fr,sizeof fr); return fk; } } else if(per>200) return 0; } if(Y<c.yc-70+2*m||X>c.xc+110) return 0; } return 0; }
    void restore(const Conf&c){ for(int q:log) g[q]=c.base[q]; log.clear(); }
    int trial(int ci,u64 seed,Hit&hit){ const Conf&c=C[ci]; if(cur!=ci){ g=c.base; cur=ci; log.clear(); } u64 s=seed*0x9E3779B97F4A7C15ull|1; nxt(s); nxt(s); int w=2+(int)(nxt(s)%(c.ms-1)),h=2+(int)(nxt(s)%(c.ms-1)); int x0=c.px+(int)(nxt(s)%max(1,c.pw-w)),y0=c.py+(int)(nxt(s)%max(1,c.ph-h)); int mode=(int)(nxt(s)%3); for(int y=0;y<h;y++) for(int x=0;x<w;x++){ int q=(y0+y)*W+x0+x; u64 r=nxt(s); if(mode==0) g[q]=r&1; else if(mode==1){ if((r&7)==0) g[q]^=1; } else if((r&3)==0) g[q]^=1; log.push_back(q); }
        int stable=0; int ps[2]={0,0},pr[2][3]={{0}},k[2]={0,0}; for(int m=0;m<9;m++){ bool same=m>0; for(int l=0;l<2;l++){ const int*a=l?c.b:c.a; int stp=0,rel[3]; int kd=pass(a[0]+2*m,a[1]+2*m,a[2],m,c,l==1,stp,rel); if(!kd){ restore(c); return m; } if(stp!=ps[l]||rel[0]!=pr[l][0]||rel[1]!=pr[l][1]||rel[2]!=pr[l][2]) same=false; ps[l]=stp; memcpy(pr[l],rel,sizeof rel); k[l]=kd; } stable=same?stable+1:0; if(stable>=4){ hit.conf=ci; hit.seed=seed; for(int l=0;l<2;l++){ hit.steps[l]=ps[l]; memcpy(hit.rel[l],pr[l],sizeof pr[l]); hit.kind[l]=k[l]; } hit.cyc=m; restore(c); return 100; } } restore(c); return 50; }
};
int main(int ac,char**av){ ifstream f(av[1]); int N; f>>N; C.resize(N); for(auto&c:C){ int n; f>>c.name>>c.xc>>c.yc>>c.px>>c.py>>c.pw>>c.ph>>c.ms>>c.a[0]>>c.a[1]>>c.a[2]>>c.b[0]>>c.b[1]>>c.b[2]>>n; c.base.assign(W*W,0); for(int i=0;i<n;i++){ int x,y; f>>x>>y; if(x>=0&&x<W&&y>=0&&y<W) c.base[y*W+x]=1; } } int NT=atoi(av[2]); double SEC=atof(av[3]); u64 sd=ac>4?atoll(av[4]):1; auto t0=chrono::steady_clock::now(); vector<thread> T; atomic<u64> job{0};
    for(int t=0;t<NT;t++) T.emplace_back([&]{ Sim S; Hit h; while(!stop_){ u64 j=job++; int ci=(int)(j%N); for(int i=0;i<4000;i++){ u64 seed=(sd<<44)+j*4000+i; int r=S.trial(ci,seed,h); if(r<8) st_[min(r,5)]++; else if(r==100){ st_[7]++; int kb=h.rel[1][1]-h.rel[0][1]; u64 key=((u64)h.steps[0]*1000003u+h.steps[1])*1000003u+(u64)((h.rel[0][0]-C[ci].xc)*131+(h.rel[0][1]-C[ci].yc))*10007u+(u64)((h.rel[1][0]-C[ci].xc)*131+(h.rel[1][1]-C[ci].yc)); (void)kb; lock_guard<mutex> g(mu); auto&z=H[key]; if(!z.n){ long n=0; z=h; z.n=n; } z.n++; } else st_[6]++; } trials+=4000; if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>SEC) stop_=true; } }); for(auto&t:T) t.join();
    printf("trials %ld in %.0f s; ended in cycle 0:%ld 1:%ld 2:%ld 3:%ld 4:%ld later:%ld, ran on without repeating:%ld, repeating:%ld, different %zu\n",(long)trials,chrono::duration<double>(chrono::steady_clock::now()-t0).count(),(long)st_[0],(long)st_[1],(long)st_[2],(long)st_[3],(long)st_[4],(long)st_[5],(long)st_[6],(long)st_[7],H.size()); vector<pair<long,u64>> o; for(auto&p:H) o.push_back({-p.second.n,p.first}); sort(o.begin(),o.end()); int cnt=0; for(auto&p:o){ Hit&h=H[p.second]; const Conf&c=C[h.conf]; printf("HIT %ld %s seed %llu A steps %d leaves %c at %d %d %d | B steps %d leaves %c at %d %d %d | cycle %d\n",h.n,c.name.c_str(),(unsigned long long)h.seed,h.steps[0],h.kind[0]==1?'W':'N',h.rel[0][0]-c.xc,h.rel[0][1]-c.yc,h.rel[0][2],h.steps[1],h.kind[1]==1?'W':'N',h.rel[1][0]-c.xc,h.rel[1][1]-c.yc,h.rel[1][2],h.cyc); if(++cnt>=400) break; } return 0; }
