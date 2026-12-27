// two problem.txt threads : two free laps in one cycle, settled motion, complete search in a channel; situations merged; optional set of third laps behind both (LV3=1).
// file:  "P name m  x y ..." (strip, may be 0), then two lines "x y h word" (pass 0 is earlier in the cycle), optional "A n" + n lines "x y h word D" (arriving walls of lap 3).
// Environment: RD (loans closed when BOTH laps are RD diagonals further), PL (a path may go back at most PL diagonals behind its own front), OC0 OC1 (open loans per lap), K0 K1 (loans in all), END0 END1 = W or N (final wall), DS (final walls start left of this diagonal),
// FREE (loans allowed only when the front is left of this diagonal), RD3 OC3 LV3, MAXSOL TB SEC ROWS POP
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <string>
#include <vector>
#include <deque>
#include <fstream>
#include <algorithm>
#include <thread>
#include <atomic>
#include <mutex>
#include <condition_variable>
#include <chrono>
using namespace std; typedef unsigned __int128 u128; typedef uint64_t u64; typedef uint8_t u8; typedef uint32_t u32;
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; static const int Y0=-128,D0=-420,ND=840;
static int env(const char*n,int d){ const char*s=getenv(n); return s?atoi(s):d; }
static inline int pc(u128 a){ return __builtin_popcountll((u64)a)+__builtin_popcountll((u64)(a>>64)); }
static inline u64 mum(u64 a,u64 b){ u128 r=(u128)a*b; return (u64)r^(u64)(r>>64); }
static inline u128 rot(u128 a,int s){ return s?(a>>s)|(a<<(128-s)):a; }
static inline int topbit(u128 t){ return (u64)(t>>64)?127-__builtin_clzll((u64)(t>>64)):63-__builtin_clzll((u64)t); }
struct Cl{ u128 vis,col,odd,vio; };
static int FP[2]={env("FP0",32),env("FP1",32)}; static int ABOVE=env("ABOVE",-1); // forced period before the crossing; lap that must end above the other
static int LAG=env("LAG",8),DE=env("DE",-26),DZ=env("DZ",-6),SETL=env("SETL",32),DC=env("DC",-10000),UP0=env("UP0",0),UPF=env("UPF",-1);
static int RD,PL,OCp[2],Kp[2],DS,FREE_,ROWS,NT; static char EN[2]; static size_t MAXSOL; static u8 med[ND*2]; static u128 noc[2][ND*2];
static vector<atomic<u64>> *tab; static u64 tmask; static atomic<bool> stop_{false},timeup{false}; static atomic<long> nsol{0},lost{0}; static mutex qm; static condition_variable qc; static atomic<int> qn{0}; static int active_=0; static int st0[2][3];
struct A1{ int x,y,h,md,open,per,kl; };
struct Job{ int dlo; vector<Cl> s; A1 a[2]; bool rec; string w[2]; }; static deque<Job> Q;
struct Worker{
    vector<Cl> c; vector<pair<int,Cl>> log; string w[2]; A1 a[2]; bool rec=false; long steps=0; vector<long> pop; u64 rnd=88172645463325252ull;
    Worker():c(ND*4),pop(ND,0){ memset(c.data(),0,c.size()*sizeof(Cl)); }
    static inline int ci(int x,int y){ return ((x-y-D0)<<1)|(y&1); }
    inline Cl&C(int p,int k){ return c[(size_t)k*2+p]; }
    inline void save(int p,int k){ log.push_back({k*2+p,C(p,k)}); }
    void step(int p,bool flip,bool chk=true){ A1&t=a[p]; int k=ci(t.x,t.y),i=(t.y-Y0)>>1; u128 b=(u128)1<<i; save(p,k); save(1-p,k); Cl&m=C(p,k),&o=C(1-p,k); bool col; if(!(m.vis&b)){ int v=med[k]; if(i<127) v^=(pc(m.odd>>(i+1))^pc(o.odd>>(i+1)))&1; if(p==1&&(o.odd&b)) v^=1; col=(v&1)^(flip?1:0); m.vis|=b; if(flip){ m.vio|=b; t.open++; } if(!chk) noc[p][k]|=b; } else col=(m.col&b)!=0;
        if(col) m.col&=~b; else m.col|=b; m.odd^=b; u128 low=m.vis&~noc[p][k]&(b-1); if(low){ int q=pc(m.vio&low); m.vio^=low; t.open+=pc(low)-2*q; } low=o.vis&~noc[1-p][k]&(p==0?(b|(b-1)):(b-1)); if(low){ int q=pc(o.vio&low); o.vio^=low; a[1-p].open+=pc(low)-2*q; }
        w[p].push_back(col?'L':'R'); steps++; size_t n=w[p].size(); if(n>32&&w[p][n-1]==w[p][n-33]) t.per++; else t.per=0; t.h=(t.h+(col?3:1))&3; t.x+=DX[t.h]; t.y+=DY[t.h]; if(t.x-t.y<t.md){ t.md=t.x-t.y; rec=true; } }
    void undo(size_t m){ while(log.size()>m){ c[log.back().first]=log.back().second; log.pop_back(); } }
    bool seen(){ int i0=(a[0].y-Y0)>>1; if(ROWS) i0=0; u64 h1=0x51; for(int p=0;p<2;p++) h1=mum(h1^((u64)(a[p].md+1000)<<40)^((u64)(a[p].x-a[p].y+1000)<<20)^((u64)(((a[p].y-Y0)-2*i0+512)&1023)<<4)^a[p].h,0x9E3779B97F4A7C15ull); int lo=min(a[0].md,a[1].md),hi=max(a[0].md,a[1].md);
        for(int d=lo;d<=hi+max(RD,PL)+1;d++) for(int r=0;r<2;r++){ int k=((d-D0)<<1)|r; Cl&m=C(0,k),&n=C(1,k); u128 un=m.vis|n.vis; if(!un){ h1=mum(h1^0xA0761D6478BD642Full,0xE7037ED1A0B428DBull); continue; }
                u128 od=m.odd^n.odd,both=m.vis&n.vis,o=0,t=both; // squares visited by both: only the parity of whole runs matters below; otherwise keep the parity bit
                while(t){ int i=topbit(t),q=0; while(i>=0&&(both>>i&1)){ q^=(int)(od>>i&1); i--; } if(q) o|=(u128)1<<(i+1); if(i<0) break; t&=((u128)1<<i)-1; } o^=od&~both; u128 e1=m.odd&~n.vis;
                u128 z[7]={rot(m.vis,i0),rot(m.col&m.vis,i0),rot(m.vio,i0),rot(n.vis,i0),rot(n.col&n.vis,i0),rot(n.vio,i0),rot(o,i0)}; for(int j=0;j<7;j++) h1=mum(h1^(u64)z[j],(u64)(z[j]>>64)^(0x8EBC6AF09C88C6E3ull*(2*j+1))); u128 e2=rot(e1,i0); h1=mum(h1^(u64)e2,(u64)(e2>>64)^0x452821E638D01377ull); }
        h1=mum(h1,0x165667B19E3779F9ull); u64 key=h1|1; size_t q=(h1&tmask)&~7ull; auto&T=*tab; for(int i=0;i<8;i++){ u64 e=T[q+i].load(memory_order_relaxed); if(e==key) return true; if(!e){ T[q+i].store(key,memory_order_relaxed); return false; } } rnd^=rnd<<13; rnd^=rnd>>7; rnd^=rnd<<17; lost.fetch_add(1,memory_order_relaxed); T[q+(rnd&7)].store(key,memory_order_relaxed); return false; }
    bool wallok(int p){ int xx=0,yy=0,hh=a[p].h; size_t n=w[p].size(); for(int i=0;i<32;i++){ hh=(hh+(w[p][n-32+i]=='L'?3:1))&3; xx+=DX[hh]; yy+=DY[hh]; } return EN[p]=='N'?(xx==0&&yy==4):(xx==-4&&yy==0); }
    int fin(int p){ // 0 not yet, 1 on its final wall, -1 on another wall
        A1&t=a[p]; if(t.per<(EN[p]=='N'?160:128)||t.md>DS) return 0; int xx=0,yy=0,hh=t.h; size_t n=w[p].size(); for(int i=0;i<32;i++){ hh=(hh+(w[p][n-32+i]=='L'?3:1))&3; xx+=DX[hh]; yy+=DY[hh]; } if(EN[p]=='N') return xx==0&&yy==4?1:-1; return xx==-4&&yy==0?1:-1; }
    // the lap that lies above (UP0 before diagonal DC, the other one behind it; UP=0/1 fixed) runs LAG diagonals ahead, so that the lower one reads finished squares
    int pick(){ int u=UPF>=0?UPF:0; if(UPF<0){ int m=max(a[0].md,a[1].md); u=m>DC?UP0:1-UP0; } return a[u].md>a[1-u].md-LAG?u:1-u; }
    void go(){ for(;;){ if(stop_.load(memory_order_relaxed)) return; int hi=max(a[0].md,a[1].md); for(int p=0;p<2;p++){ A1&t=a[p]; if((t.open>OCp[p]&&t.md<=FREE_-LAG)||t.y<Y0+12||t.y>115||t.x-t.y>t.md+PL||t.md<D0+60||w[p].size()>30000) return; }
            for(int d=hi+RD;d<=hi+max(RD,PL)+2;d++) for(int r=0;r<2;r++){ int k=((d-D0)<<1)|r; if(C(0,k).vio||C(1,k).vio) return; }
            if(rec){ rec=false; if(seen()) return; pop[hi-D0]++; int f0=fin(0),f1=fin(1); if(f0<0||f1<0) return; if(f0&&f1){ bool ok=true; if(EN[0]=='W'&&a[0].open) ok=false; if(EN[1]=='W'&&a[1].open) ok=false; if(ABOVE>=0&&EN[0]=='W'&&EN[1]=='W'&&a[ABOVE].y<a[1-ABOVE].y+6) ok=false; if(ok){ long s=nsol.fetch_add(1); if((size_t)s<MAXSOL){ lock_guard<mutex> g(qm); printf("  SOL\n    W0 %d %d %d %s\n    W1 %d %d %d %s\n",st0[0][0],st0[0][1],st0[0][2],w[0].c_str(),st0[1][0],st0[1][1],st0[1][2],w[1].c_str()); fflush(stdout); } if((size_t)s+1>=MAXSOL) stop_=true; return; } } }
            int p=pick(); A1&t=a[p]; bool set_=t.per>=SETL&&t.md<DZ&&wallok(p); if(!set_&&t.md<DE) return; if(t.md>FREE_||set_){ // forced to follow the straight wall: before the crossing, and again once it is settled behind it
                size_t n=w[p].size(); bool want=w[p][n-(set_?32:FP[p])]=='L'; int k=ci(t.x,t.y),i=(t.y-Y0)>>1; u128 b=(u128)1<<i; Cl&m=C(p,k),&o=C(1-p,k); bool fl=false; if(!(m.vis&b)){ int v=med[k]; if(i<127) v^=(pc(m.odd>>(i+1))^pc(o.odd>>(i+1)))&1; if(p==1&&(o.odd&b)) v^=1; fl=((v&1)!=0)!=want; } else if(((m.col&b)!=0)!=want) return; step(p,fl); continue; }
            if(t.kl>0&&t.open<OCp[p]){ int k=ci(t.x,t.y); u128 b=(u128)1<<((t.y-Y0)>>1); if(!(C(p,k).vis&b)){ size_t m=log.size(),w0=w[0].size(),w1=w[1].size(); A1 s0=a[0],s1=a[1]; t.kl--; step(p,true); if(qn.load(memory_order_relaxed)<NT) push(); else go(); undo(m); w[0].resize(w0); w[1].resize(w1); a[0]=s0; a[1]=s1; rec=false; if(stop_.load(memory_order_relaxed)) return; } }
            step(p,false); } }
    void push(){ Job j; int lo=min(a[0].md,a[1].md)-2,hi=min(max(a[0].md,a[1].md)+max(RD,PL)+14,D0+ND-1); j.dlo=lo; j.s.assign(c.begin()+(size_t)((lo-D0)<<1)*2,c.begin()+(size_t)(((hi-D0)<<1)|1)*2+2); j.a[0]=a[0]; j.a[1]=a[1]; j.rec=rec; j.w[0]=w[0]; j.w[1]=w[1]; { lock_guard<mutex> g(qm); Q.push_back(move(j)); qn++; } qc.notify_one(); }
    void run(){ for(;;){ Job j; { unique_lock<mutex> g(qm); while(Q.empty()&&active_>0&&!stop_) qc.wait(g); if(Q.empty()||stop_){ qc.notify_all(); return; } j=move(Q.front()); Q.pop_front(); qn--; active_++; }
            size_t o=(size_t)((j.dlo-D0)<<1)*2; copy(j.s.begin(),j.s.end(),c.begin()+o); a[0]=j.a[0]; a[1]=j.a[1]; rec=j.rec; w[0]=j.w[0]; w[1]=j.w[1]; log.clear(); go(); undo(0); Cl z; memset(&z,0,sizeof z); fill(c.begin()+o,c.begin()+o+j.s.size(),z); { lock_guard<mutex> g(qm); active_--; } qc.notify_all(); } }
};
int main(int ac,char**av){ ifstream f(av[1]); NT=ac>2?atoi(av[2]):8; RD=env("RD",5); PL=env("PL",RD+6); OCp[0]=env("OC0",5); OCp[1]=env("OC1",8); Kp[0]=env("K0",60); Kp[1]=env("K1",250); DS=env("DS",-20); FREE_=env("FREE",1000); ROWS=env("ROWS",0); MAXSOL=env("MAXSOL",1); EN[0]=getenv("END0")?getenv("END0")[0]:'W'; EN[1]=getenv("END1")?getenv("END1")[0]:'N'; int TB=env("TB",24),SEC=env("SEC",60); string tag,nm; int m; f>>tag>>nm>>m; for(int i=0;i<m;i++){ int x,y; f>>x>>y; med[((x-y-D0)<<1)|(y&1)]=1; }
    string pre[2]; for(int p=0;p<2;p++) f>>st0[p][0]>>st0[p][1]>>st0[p][2]>>pre[p]; tmask=((u64)1<<TB)-1; tab=new vector<atomic<u64>>((size_t)1<<TB); Worker z; for(int p=0;p<2;p++) z.a[p]={st0[p][0],st0[p][1],st0[p][2],st0[p][0]-st0[p][1],0,0,Kp[p]};
    // the arriving walls: alternate so that the laps advance together
    size_t i[2]={0,0}; while(i[0]<pre[0].size()||i[1]<pre[1].size()){ int p=i[0]>=pre[0].size()?1:i[1]>=pre[1].size()?0:z.pick(); bool chk=i[p]>=96; char t=pre[p][i[p]++]; A1&q=z.a[p]; int k=Worker::ci(q.x,q.y),r=(q.y-Y0)>>1; u128 b=(u128)1<<r; Cl&mm=z.C(p,k),&o=z.C(1-p,k); bool L=t=='L'; if(mm.vis&b){ if(((mm.col&b)!=0)!=L){ printf("prefix %d does not fit at turn %zu\n",p,i[p]); return 4; } z.step(p,false,chk); } else { int v=med[k]^((pc(mm.odd>>(r+1))^pc(o.odd>>(r+1)))&1); if(p==1&&(o.odd&b)) v^=1; bool fl=((v&1)!=0)!=L; z.step(p,fl,chk); if(!chk&&fl){ z.C(p,k).vio&=~b; z.a[p].open--; } } }
    z.log.clear(); Job j; j.dlo=D0; j.s=z.c; j.a[0]=z.a[0]; j.a[1]=z.a[1]; j.rec=false; j.w[0]=z.w[0]; j.w[1]=z.w[1]; Q.push_back(j); qn=1; vector<Worker*> W; vector<thread> T; auto t0=chrono::steady_clock::now(); for(int q=0;q<NT;q++) W.push_back(new Worker()); for(auto p:W) T.emplace_back([p]{ p->run(); }); atomic<bool> fi{false}; thread clk([&]{ while(!fi){ this_thread::sleep_for(chrono::milliseconds(20)); if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>SEC){ timeup=true; stop_=true; qc.notify_all(); break; } } }); for(auto&t:T) t.join(); fi=true; clk.join();
    long st=0; vector<long> P(ND,0); for(auto p:W){ st+=p->steps; for(int q=0;q<ND;q++) P[q]+=p->pop[q]; } long tot=0; for(long v:P) tot+=v; printf("END %s time %.1f steps %.3g situations %ld lost %ld open at start %d %d; solutions %ld%s\n",nm.c_str(),chrono::duration<double>(chrono::steady_clock::now()-t0).count(),(double)st,tot,(long)lost,z.a[0].open,z.a[1].open,(long)nsol,timeup?" TIMEUP":(nsol>=(long)MAXSOL?" MAXSOL":" complete")); if(env("POP",0)){ printf("POP"); for(int q=ND-1;q>=0;q--) if(P[q]) printf(" %d:%ld",q+D0,P[q]); printf("\n"); } fflush(stdout); _Exit(0); }
