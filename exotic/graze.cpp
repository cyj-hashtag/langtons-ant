// graze seconds threads [pdot] : random walks through the states of the curtain's right end. Every cycle the ground ahead is blank or holds ONE extra black square. Looks for loops of states that need as few squares per cycle as possible; 0 = an endless curtain.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <map>
#include <unordered_map>
#include <thread>
#include <mutex>
#include <atomic>
#include <chrono>
#include <algorithm>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; const int W=96,H=128,CX=30,CY=70; // square (x,y) at (CX+x,CY+y); line row 0, ideal line for x<0 (at least)
struct St{ std::vector<short> b; int off; bool operator==(const St&o)const{ return off==o.off&&b==o.b; } };  // black squares of the end (x>=-?, relative), coded (y+40)*64+(x+8); off = parity class of the ant relative to the end
struct Sim{ uint8_t g[W*H]; int id(int x,int y){ return (CY+y)*W+CX+x; }
    // run one cycle; returns false if the end breaks. in/out: squares with x>=0 (x=0 is the first column that is not ideal line)
    bool cycle(const St&s,int dotx,int doty,St&o,int&steps,int&shift){ memset(g,0,sizeof g); for(int x=-CX;x<0;x++) g[id(x,0)]=1; for(short c:s.b){ int x=(c&63)-8,y=(c>>6)-40; g[id(x,y)]=1; } if(dotx>-90){ if(g[id(dotx,doty)]) return false; g[id(dotx,doty)]=1; } int row=0; steps=0; for(int st=0;st<2;st++){ int x=-15,y,h; if(!st){ y=row-2; h=2; } else { y=row; h=1; } if(((x+y+h)&1)!=s.off) x--; int t=0; for(;;){ int c=id(x,y); int v=g[c]; g[c]^=1; h=(h+(v?3:1))&3; x+=DX[h]; y+=DY[h]; if(++t>1600||x>50||y>40||y<-55) return false; if(x<-14&&t>30) break; } int r=row+(st?1:-3)-1; for(int xx=-12;xx<=-8;xx++) for(int yy=-30;yy<=30;yy++) if(g[id(xx,yy)]!=(yy==r)) return false; row=r; steps+=t; for(int xx=-CX;xx<-10;xx++) for(int yy=-32;yy<=32;yy++) g[id(xx,yy)]=(yy==row); }
        // new end: first column that is not ideal, seen from row -4
        int c=-9; for(;c<45;c++){ bool ideal=true; for(int yy=-34;yy<=14&&ideal;yy++) if(g[id(c,yy-4)]!=(yy==0)) ideal=false; if(!ideal) break; } if(c>=45) return false; int sh=c; o.b.clear(); for(int yy=-34;yy<=14;yy++) for(int xx=c;xx<c+50&&xx<60;xx++) if(g[id(xx,yy-4)]) o.b.push_back((short)(((yy+40)<<6)|(xx-c+8))); o.off=((s.off-(sh-4))%2+2)%2; shift=sh; return true; } };
static u64 hs(const St&s){ u64 h=1469598103934665603ull^(u64)s.off; for(short c:s.b){ h^=(u64)(uint16_t)c; h*=1099511628211ull; } return h; }
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]); double pd=ac>3?atof(av[3]):0.1; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::mutex mu; std::map<std::pair<int,int>,long> loops; std::map<std::pair<int,int>,std::string> ex; long tr=0,walks=0; int longest=0; std::vector<long> streak(200,0); std::atomic<bool> stop{false}; std::unordered_map<u64,int> glob; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ Sim*S=new Sim; u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)T0.time_since_epoch().count(); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>11; }; std::vector<St> arch; long tt=0,ww=0; std::map<std::pair<int,int>,long> lp; std::map<std::pair<int,int>,std::string> lx; std::vector<long> sk(200,0); int lg=0; std::unordered_map<u64,int> loc;
        St base; base.off=0; // "##.#" : first non-ideal column is the gap
        base.b={(short)((40<<6)|(1+8))}; 
        while(el()<sec&&!stop){ ww++; St s=base; if(!arch.empty()&&rnd()%3) s=arch[rnd()%arch.size()]; else { s.off=rnd()&1; if(rnd()&1){ s.b.clear(); } } std::unordered_map<u64,std::pair<int,int>> seen; int c=0,d=0,sh=0,free_=0; std::string tr_; seen[hs(s)]={0,0}; for(;c<400;c++){ St o; int stp,sf; bool ok=false; int dx=-99,dy=0; if((rnd()%1000)>=pd*1000){ tt++; ok=S->cycle(s,-99,0,o,stp,sf); } if(!ok){ for(int q=0;q<60&&!ok;q++){ dx=(int)(rnd()%16)-2; dy=-1-(int)(rnd()%9); tt++; ok=S->cycle(s,dx,dy,o,stp,sf); } if(!ok) break; d++; sk[std::min(free_,199)]++; free_=0; } else { free_++; lg=std::max(lg,free_); }
                if(o.b.size()>260) break; s=o; sh+=sf; loc[hs(s)]++; auto it=seen.find(hs(s)); if(it!=seen.end()){ auto key=std::make_pair(d-it->second.second,c+1-it->second.first); lp[key]++; if(!lx.count(key)){ std::string t="squares:"; for(short z:s.b) t+=" "+std::to_string((z&63)-8)+","+std::to_string((z>>6)-40); lx[key]=t+" class "+std::to_string(s.off); } if(key.first==0){ stop=true; } break; } seen[hs(s)]={c+1,d}; if(rnd()%4==0){ if(arch.size()<4000) arch.push_back(s); else arch[rnd()%4000]=s; } } }
        std::lock_guard<std::mutex> l(mu); tr+=tt; walks+=ww; longest=std::max(longest,lg); for(int i=0;i<200;i++) streak[i]+=sk[i]; for(auto&p:lp){ loops[p.first]+=p.second; if(!ex.count(p.first)) ex[p.first]=lx[p.first]; } for(auto&p:loc) glob[p.first]+=p.second; delete S; });
    for(auto&x:th) x.join(); printf("%.3g cycles simulated, %ld walks, %zu different end states met, longest run without any square: %d cycles\n",(double)tr,walks,glob.size(),longest); printf("cycles without food between two squares:"); for(int i=0;i<40;i++) if(streak[i]) printf(" %d:%ld",i,streak[i]); printf("\nloops found (squares per cycles : times):\n"); std::vector<std::pair<double,std::pair<int,int>>> v; for(auto&p:loops) v.push_back({(double)p.first.first/p.first.second,p.first}); std::sort(v.begin(),v.end()); int i=0; for(auto&p:v) if(i++<14) printf("   %d squares in %d cycles (x%ld)   %s\n",p.second.first,p.second.second,loops[p.second],ex[p.second].substr(0,230).c_str()); }
