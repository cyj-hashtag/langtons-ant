// lap problem.txt threads : one lap through a strip that repeats with (2,2): settled motion, complete search in a channel, equal situations merged, many threads on one problem.
// problem file as for wave (tag C, one pass).  A first reading of u sees  M(u) + visits of this lap to u+(2,2), u+(4,4), ... ;  a "loan" is a first reading that only later visits make true.
// Environment: RD loans are closed within RD diagonals, OC open loans, K loans in all, KA loans after the strip, DS the final wall must start left of this diagonal, DA "after the strip" begins here,
// MAXSOL, EXT (keep different rests on the diagonals up to DA+2+EXT apart), ROWS=1 (keep different rows apart), TB table bits, SEC time limit, POP=1 population per diagonal
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <string>
#include <vector>
#include <deque>
#include <set>
#include <fstream>
#include <algorithm>
#include <thread>
#include <atomic>
#include <mutex>
#include <condition_variable>
#include <chrono>
using namespace std; typedef unsigned __int128 u128; typedef uint64_t u64; typedef uint8_t u8;
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; static const int Y0=-128,D0=-420,ND=840;
static int env(const char*n,int d){ const char*s=getenv(n); return s?atoi(s):d; }
struct Cl{ u128 vis,col,odd,vio,vb[2]; };          // vb: readings of the fixed laps that are wrong at the moment
static inline int pc(u128 a){ return __builtin_popcountll((u64)a)+__builtin_popcountll((u64)(a>>64)); }
static inline u64 mum(u64 a,u64 b){ u128 r=(u128)a*b; return (u64)r^(u64)(r>>64); }
static inline u128 rot(u128 a,int s){ return s?(a>>s)|(a<<(128-s)):a; }
static int NF=0,RDB,RL; static int bef[2]; static u128 fo[2][ND*2],fv[2][ND*2],vb0[2][ND*2]; // fixed laps: visits (parity), checked squares, order
static int RD,OC,K,KA,DS,DA,EXT,ROWS,NT; static size_t MAXSOL; static u8 med[ND*2]; static u128 noc[ND*2];
static vector<atomic<u64>> *tab; static u64 tmask; static atomic<bool> stop_{false},timeup{false}; static atomic<long> nsol{0},lost{0}; static mutex qm; static condition_variable qc; static atomic<int> qn{0}; static int active_=0; static string pname; static int st0[3];
struct Job{ int dlo; vector<Cl> s; int x,y,h,md,open,per,kl; bool passed; string w; };
static deque<Job> Q;
struct Worker{
    vector<Cl> c; vector<pair<int,Cl>> log; string w; int x,y,h,md,open,per; bool rec; long steps=0; vector<long> pop; u64 rnd=88172645463325252ull;
    Worker():c(ND*2),pop(ND,0){ memset(c.data(),0,c.size()*sizeof(Cl)); }
    static inline int ci(int x,int y){ return ((x-y-D0)<<1)|(y&1); }
    void step(bool flip,bool chk=true){ int k=ci(x,y),i=(y-Y0)>>1; Cl&m=c[k]; log.push_back({k,m}); u128 b=(u128)1<<i; bool col; if(!(m.vis&b)){ int v=med[k]^(i<127?pc(m.odd>>(i+1))&1:0); for(int q=0;q<NF;q++){ int j=bef[q]?i:i+1; if(j<128) v^=pc(fo[q][k]>>j)&1; } col=v^(flip?1:0); m.vis|=b; if(flip){ m.vio|=b; open++; } if(!chk) noc[k]|=b; } else col=(m.col&b)!=0;
        if(col) m.col&=~b; else m.col|=b; m.odd^=b; u128 low=m.vis&~noc[k]&(b-1); if(low){ int o=pc(m.vio&low); m.vio^=low; open+=pc(low)-2*o; }
        for(int q=0;q<NF;q++) m.vb[q]^=fv[q][k]&(bef[q]?b-1:(b|(b-1)));
        w.push_back(col?'L':'R'); steps++; size_t n=w.size(); if(n>32&&w[n-1]==w[n-33]) per++; else per=0; h=(h+(col?3:1))&3; x+=DX[h]; y+=DY[h]; if(x-y<md){ md=x-y; rec=true; } }
    void undo(size_t m){ while(log.size()>m){ c[log.back().first]=log.back().second; log.pop_back(); } }
    bool seen(int kl,bool passed){ // key of the situation: everything on the diagonals that can still be reached, rows relative to the ant
        int i0=(y-Y0)>>1; u64 h1=mum(((u64)(md+1000)<<20)^((u64)(x-y+1000)<<6)^((y&1)<<2)^h^0x51ull,0x9E3779B97F4A7C15ull); if(ROWS) h1=mum(h1^i0,0xD6E8FEB86659FD93ull);
        for(int d=md;d<=md+max(RD+7,NF?RL:0);d++) for(int r=0;r<2;r++){ Cl&m=c[((d-D0)<<1)|r]; for(int q=0;q<NF;q++) if(m.vb[q]) h1=mum(h1^(u64)m.vb[q]^(u64)(q+1),(u64)(m.vb[q]>>64)^0x243F6A8885A308D3ull); if(!m.vis){ h1=mum(h1^0xA0761D6478BD642Full,0xE7037ED1A0B428DBull); continue; } // visits: only the parity of whole runs of visited squares matters for the squares below
                u128 v=m.vis,o=0; { u128 t=v; while(t){ int top=(u64)(t>>64)?127-__builtin_clzll((u64)(t>>64)):63-__builtin_clzll((u64)t); int p=0,i=top; while(i>=0&&(v>>i&1)){ p^=(int)(m.odd>>i&1); i--; } if(p) o|=(u128)1<<(i+1); if(i<0) break; t&=((u128)1<<i)-1; } }
                u128 a=rot(v,i0),b=rot(m.col&v,i0),e=rot(o,i0),l=rot(m.vio,i0); h1=mum(h1^(u64)a,(u64)(a>>64)^0x8EBC6AF09C88C6E3ull); h1=mum(h1^(u64)b,(u64)(b>>64)^0x589965CC75374CC3ull); h1=mum(h1^(u64)e,(u64)(e>>64)^0x1D8E4E27C47D124Full); h1=mum(h1^(u64)l,(u64)(l>>64)^0xEB44ACCAB455D165ull); }
        if(EXT>-100&&passed) for(int d=md+RD+8;d<=DA+2+EXT;d++) for(int r=0;r<2;r++){ int k=((d-D0)<<1)|r; h1=mum(h1^(u64)(med[k]^(pc(c[k].odd)&1))^0x77ull,0xC2B2AE3D27D4EB4Full); }
        h1=mum(h1,0x165667B19E3779F9ull); u64 left=passed?(u64)min(kl,100):127; u64 key=(h1|1ull<<63)&~127ull; size_t p=(h1&tmask)&~7ull; auto&T=*tab; for(int i=0;i<8;i++){ u64 e=T[p+i].load(memory_order_relaxed); if((e&~127ull)==key){ if((e&127)>=left) return true; T[p+i].store(key|left,memory_order_relaxed); return false; } if(!e){ T[p+i].store(key|left,memory_order_relaxed); return false; } }
        rnd^=rnd<<13; rnd^=rnd>>7; rnd^=rnd<<17; lost.fetch_add(1,memory_order_relaxed); T[p+(rnd&7)].store(key|left,memory_order_relaxed); return false; }
    void go(int kl,bool passed){ for(;;){ if(stop_.load(memory_order_relaxed)) return; if(!passed&&md<DA){ passed=true; kl=min(kl,KA); }
            if(y<Y0+12||y>115||x-y>md+RD+6||md<D0+60||open>OC||w.size()>30000) return; if(NF) for(int d=md+RDB;d<=md+RL;d++) for(int r=0;r<2;r++){ Cl&m=c[((d-D0)<<1)|r]; if(m.vb[0]||m.vb[1]) return; } for(int r=0;r<2;r++) if(c[((md+RD-D0)<<1)|r].vio) return; { int k=log.empty()?0:log.back().first; if((k>>1)+D0>=md+RD&&c[k].vio) return; }
            if(rec){ rec=false; if(seen(kl,passed)) return; pop[md-D0]++; }
            if(per>=128&&md<=DS){ int xx=0,yy=0,hh=h; size_t n=w.size(); for(int t=0;t<32;t++){ hh=(hh+(w[n-32+t]=='L'?3:1))&3; xx+=DX[hh]; yy+=DY[hh]; } if(xx!=-4||yy!=0) return; if(!open){ long s=nsol.fetch_add(1); if((size_t)s<MAXSOL){ lock_guard<mutex> g(qm); printf("%s: solutions 1\n  SOL loans %d; way out: medium 0\n    W0 %d %d %d %s\n",pname.c_str(),0,st0[0],st0[1],st0[2],w.c_str()); fflush(stdout); } if((size_t)s+1>=MAXSOL) stop_=true; return; } if(per>900) return; }
            if(kl>0&&open<OC){ int k=ci(x,y); u128 b=(u128)1<<((y-Y0)>>1); if(!(c[k].vis&b)){ size_t m=log.size(),wl=w.size(); int sx=x,sy=y,sh=h,smd=md,so=open,sp=per; step(true); if(qn.load(memory_order_relaxed)<NT) push(kl-1,passed); else go(kl-1,passed); undo(m); w.resize(wl); x=sx; y=sy; h=sh; md=smd; open=so; per=sp; rec=false; if(stop_.load(memory_order_relaxed)) return; } }
            step(false); } }
    void push(int kl,bool passed){ Job j; int hi=max(max(md+RD+12,NF?md+RL+4:-1000),EXT>-100?DA+EXT+4:-1000); hi=min(hi,D0+ND-1); j.dlo=md-2; j.s.assign(c.begin()+((j.dlo-D0)<<1),c.begin()+(((hi-D0)<<1)|1)+1); j.x=x; j.y=y; j.h=h; j.md=md; j.open=open; j.per=per; j.kl=kl; j.passed=passed; j.w=w; if(rec) j.md=-j.md-100000; { lock_guard<mutex> g(qm); Q.push_back(move(j)); qn++; } qc.notify_one(); }
    void run(){ for(;;){ Job j; { unique_lock<mutex> g(qm); while(Q.empty()&&active_>0&&!stop_) qc.wait(g); if(Q.empty()||stop_){ qc.notify_all(); return; } j=move(Q.front()); Q.pop_front(); qn--; active_++; }
            copy(j.s.begin(),j.s.end(),c.begin()+((j.dlo-D0)<<1)); x=j.x; y=j.y; h=j.h; rec=j.md<-90000; md=rec?-(j.md+100000):j.md; open=j.open; per=j.per; w=j.w; log.clear(); go(j.kl,j.passed); undo(0); Cl z; memset(&z,0,sizeof z); fill(c.begin()+((j.dlo-D0)<<1),c.begin()+((j.dlo-D0)<<1)+j.s.size(),z);
            { lock_guard<mutex> g(qm); active_--; } qc.notify_all(); } }
};
int main(int ac,char**av){ ifstream f(av[1]); NT=ac>2?atoi(av[2]):8; RD=env("RD",5); OC=env("OC",4); K=env("K",200); KA=env("KA",8); DS=env("DS",-1000); DA=env("DA",-1000); EXT=env("EXT",-1000); ROWS=env("ROWS",0); MAXSOL=env("MAXSOL",1); int TB=env("TB",24),SEC=env("SEC",60); string tag; int n,sx,sy,q,m; f>>tag>>pname>>n>>sx>>sy>>q>>m; for(int i=0;i<m;i++){ int x,y; f>>x>>y; med[((x-y-D0)<<1)|(y&1)]=1; }
    string pre; f>>st0[0]>>st0[1]>>st0[2]>>pre; string t2; if(f>>t2&&t2=="F"){ f>>NF; ROWS=1; struct P5{ int k,r; bool L; int t,L0; }; vector<vector<P5>> FP(NF); for(int q=0;q<NF;q++){ int x,y,h; string w; f>>x>>y>>h>>w>>bef[q]; int i=0; for(char t:w){ int d=x-y; if(y>=Y0&&y<Y0+256&&d>=D0&&d<D0+ND){ int k=((d-D0)<<1)|(y&1),r=(y-Y0)>>1; fo[q][k]^=(u128)1<<r; FP[q].push_back({k,r,t=='L',i,(int)w.size()}); } i++; h=(h+(t=='L'?3:1))&3; x+=DX[h]; y+=DY[h]; } }
        for(int q=0;q<NF;q++){ vector<u128> sb(ND*2,0); for(auto&p:FP[q]){ u128 b=(u128)1<<p.r; if(sb[p.k]&b) continue; sb[p.k]|=b; if(p.t<130||p.t>p.L0-130) continue; fv[q][p.k]|=b; int v=med[p.k]; for(int g=0;g<NF;g++){ int j=g<q?p.r:p.r+1; if(j<128) v^=pc(fo[g][p.k]>>j)&1; } if((v!=0)!=p.L) vb0[q][p.k]|=b; } } } RDB=env("RDB",9); RL=max(RD+7,RDB+4); tmask=((u64)1<<TB)-1; tab=new vector<atomic<u64>>((size_t)1<<TB); Worker a; for(int q=0;q<NF;q++) for(int k=0;k<ND*2;k++) a.c[k].vb[q]=vb0[q][k]; a.x=st0[0]; a.y=st0[1]; a.h=st0[2]; a.md=a.x-a.y; a.open=0; a.per=0; a.rec=false; int pi=0; for(char t:pre){ bool chk=pi++>=96; int k=Worker::ci(a.x,a.y),i=(a.y-Y0)>>1; Cl&mm=a.c[k]; u128 b=(u128)1<<i; bool L=t=='L'; if(mm.vis&b){ if(((mm.col&b)!=0)!=L){ printf("prefix does not fit at turn %d\n",pi); return 4; } a.step(false,chk); } else { int v=med[k]^(pc(mm.odd>>(i+1))&1); for(int q=0;q<NF;q++){ int j=bef[q]?i:i+1; if(j<128) v^=pc(fo[q][k]>>j)&1; } a.step((v!=0)!=L,chk); if(!chk&&(v!=0)!=L){ a.c[k].vio&=~b; a.open--; } } }
    a.log.clear(); a.per=0; a.rec=false; Job j; j.dlo=D0; j.s=a.c; j.x=a.x; j.y=a.y; j.h=a.h; j.md=a.md; j.open=a.open; j.per=0; j.kl=K; j.passed=false; j.w=a.w; Q.push_back(j); qn=1; vector<Worker*> W; vector<thread> T; auto t0=chrono::steady_clock::now(); for(int i=0;i<NT;i++) W.push_back(new Worker()); for(auto p:W) T.emplace_back([p]{ p->run(); }); atomic<bool> fin{false}; thread clk([&]{ while(!fin){ this_thread::sleep_for(chrono::milliseconds(20)); if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>SEC){ timeup=true; stop_=true; qc.notify_all(); break; } } }); for(auto&t:T) t.join(); fin=true; clk.join();
    long st=0; vector<long> P(ND,0); for(auto p:W){ st+=p->steps; for(int i=0;i<ND;i++) P[i]+=p->pop[i]; } long tot=0; for(long v:P) tot+=v; printf("END %s time %.1f steps %.3g situations %ld lost %ld solutions %ld%s\n",pname.c_str(),chrono::duration<double>(chrono::steady_clock::now()-t0).count(),(double)st,tot,(long)lost,(long)nsol,timeup?" TIMEUP":(nsol>=(long)MAXSOL?" MAXSOL":" complete")); if(env("POP",0)){ printf("POP"); for(int i=ND-1;i>=0;i--) if(P[i]) printf(" %d:%ld",i+D0,P[i]); printf("\n"); } fflush(stdout); _Exit(0); }
