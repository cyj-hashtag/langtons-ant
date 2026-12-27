// all8 TM threads "x,y x,y ..." K [maxsteps] : follows EVERY start with K black squares that begins with the given squares (in the order met), where every further square is a white
// square at the moment the ant reads it for the first time, at step TM at the latest, and the ant has stayed inside -32..31 until then. Each start is followed until the highway is certain:
// the last 5 periods of 104 turns are equal, move by (+-2,+-2), and the whole last period lies ahead (along the drift) of everything visited before those periods and of all black squares.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <thread>
#include <atomic>
#include <mutex>
#include <array>
#include <chrono>
#include <algorithm>
using namespace std; static const int LG=11,S=1<<LG,C0=(S/2)*S+S/2; static const int DL[4]={S,1,-S,-1}; static int TM,K; static long MAXS;
struct A{ vector<uint8_t> g; vector<uint32_t> pos; vector<uint8_t> tr; int p,h; long t; A():g((size_t)S*S,0),pos(MAXS+8),tr(MAXS+8),p(C0),h(0),t(0){}
  static int X(int q){return (q&(S-1))-S/2;} static int Y(int q){return (q>>LG)-S/2;}
  bool in()const{ int x=X(p),y=Y(p); return x>=-32&&x<32&&y>=-32&&y<32; }
  // cell byte: bit0 colour, bit1 visited, bits stored so that undo is exact
  inline void step(){ uint8_t c=g[p]; pos[t]=(uint32_t)p; tr[t]=(uint8_t)((c&1)|((c&2)?0:4)); g[p]=(uint8_t)((c^1)|2); h=(h+((c&1)?3:1))&3; p+=DL[h]; t++; }
  inline void back(long to){ while(t>to){ t--; int q=(int)pos[t]; uint8_t c=tr[t]; p=q; h=(h+((c&1)?1:3))&3; g[q]=(uint8_t)((c&1)|((c&4)?0:2)); } } };
static atomic<long> tot{0},sure{0},open_{0}; static mutex mu; static long worst=0; static vector<int> wc; static vector<long> hist(64,0);
// from the state after the last square: true and the onset when the highway is certain
static bool follow(A&a,long&on){ long run=0; for(long i=a.t-1;i>=104&&((a.tr[i]^a.tr[i-104])&1)==0;i--) run++; long rs=-1,mx=0; int sx=0,sy=0; for(;;){ if(a.t>=MAXS) return false; { int x=A::X(a.p),y=A::Y(a.p); if(((x+S/2)&(S-1))<8||x>S/2-8||y<-S/2+8||y>S/2-8) return false; } a.step(); long i=a.t-1; if(i>=104&&((a.tr[i]^a.tr[i-104])&1)==0) run++; else run=0;
    if(run>=416&&run%104==0){ long st=i-run+1-104; int dx=A::X(a.pos[i])-A::X(a.pos[i-104]),dy=A::Y(a.pos[i])-A::Y(a.pos[i-104]); if(abs(dx)!=2||abs(dy)!=2) continue; int ux=dx/2,uy=dy/2; if(rs!=st||ux!=sx||uy!=sy){ rs=st; sx=ux; sy=uy; mx=-(1<<30); for(long j=0;j<st;j++) mx=max(mx,(long)(ux*A::X(a.pos[j])+uy*A::Y(a.pos[j]))); } long mn=1<<30; for(long j=i-103;j<=i;j++) mn=min(mn,(long)(ux*A::X(a.pos[j])+uy*A::Y(a.pos[j]))); if(mn>mx){ on=st; return true; } } } }
int main(int ac,char**av){ TM=atoi(av[1]); int nt=atoi(av[2]); vector<array<int,2>> B; { char*s=strdup(av[3]); for(char*p=strtok(s," ");p;p=strtok(0," ")){ int x,y; if(sscanf(p,"%d,%d",&x,&y)==2) B.push_back({x,y}); } } K=atoi(av[4]); MAXS=ac>5?atol(av[5]):600000; auto T0=chrono::steady_clock::now();
  auto prep=[&](A&a){ for(auto&q:B) a.g[C0+q[1]*S+q[0]]=1; size_t m=0; while(m<B.size()){ uint8_t c=a.g[a.p]; if((c&3)==1) m++; a.step(); } };
  int free_=K-(int)B.size(),d0=min(free_-1,2); vector<vector<int>> J; { A a; prep(a); vector<int> cur; auto rec=[&](auto&&self,int d)->void{ if(d==0){ J.push_back(cur); return; } long t0=a.t; while(a.t<=TM&&a.in()){ if(!(a.g[a.p]&3)){ int q=a.p; long tt=a.t; a.g[q]=1; a.step(); cur.push_back(q); self(self,d-1); cur.pop_back(); a.back(tt); a.g[q]=0; } a.step(); } a.back(t0); }; rec(rec,d0); }
  atomic<size_t> ni{0}; vector<thread> th; for(int k=0;k<nt;k++) th.emplace_back([&]{ A a; prep(a); long T1=a.t; long lt=0,ls=0,lo=0,lw=0; vector<int> bw; vector<long> lh(64,0); vector<int> cur; for(;;){ size_t i=ni++; if(i>=J.size()) break; a.back(T1); size_t z=0; cur=J[i]; while(z<cur.size()){ if(a.p==cur[z]&&!(a.g[a.p]&3)){ a.g[a.p]=1; z++; } a.step(); }
      long Tj=a.t; auto rec=[&](auto&&self,int d)->void{ long t0=a.t; while(a.t<=TM&&a.in()){ if(!(a.g[a.p]&3)){ int q=a.p,h=a.h; long tt=a.t; a.g[q]=1; a.step(); cur.push_back(q); if(d==1){ lt++; long on; if(follow(a,on)){ ls++; lh[min(63L,on/10000)]++; if(on>lw){ lw=on; bw=cur; } } else { lo++; lock_guard<mutex> l(mu); printf("OPEN"); for(auto&b:B) printf(" %d,%d",b[0],b[1]); for(int c:cur) printf(" %d,%d",A::X(c),A::Y(c)); printf("\n"); fflush(stdout); } } else self(self,d-1); cur.pop_back(); a.back(tt); a.g[q]=0; (void)h; } a.step(); } a.back(t0); };
      rec(rec,free_-d0); // undo the beginning, with its placed squares
      (void)Tj; a.back(T1); for(int q:J[i]) a.g[q]=0; tot+=lt; sure+=ls; open_+=lo; lt=ls=lo=0; { lock_guard<mutex> l(mu); if(lw>worst){ worst=lw; wc=bw; } for(int j=0;j<64;j++){ hist[j]+=lh[j]; lh[j]=0; } } } }); thread rp([&]{ for(;;){ for(int s=0;s<30&&ni<J.size()+nt;s++) this_thread::sleep_for(chrono::seconds(1)); if(ni>=J.size()+nt) return; fprintf(stderr,"%.0fs %zu/%zu beginnings, %ld starts, open %ld\n",chrono::duration<double>(chrono::steady_clock::now()-T0).count(),min((size_t)ni,J.size()),J.size(),(long)tot,(long)open_); } }); for(auto&x:th) x.join(); ni=J.size()+nt; rp.join();
  printf("DONE TM %d, %d squares: %ld starts, highway certain for %ld, open %ld, %.0f s; latest onset %ld:",TM,K,(long)tot,(long)sure,(long)open_,chrono::duration<double>(chrono::steady_clock::now()-T0).count(),worst); for(auto&b:B) printf(" %d,%d",b[0],b[1]); for(int c:wc) printf(" %d,%d",A::X(c),A::Y(c)); printf("\nonsets per 10,000 steps:"); for(int j=0;j<64;j++) if(hist[j]) printf(" %d:%ld",j,hist[j]); printf("\n"); }
