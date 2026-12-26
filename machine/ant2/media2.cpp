// media hmax rounds : all strips with period 1,2 or 4 and at most hmax rows (rows may be empty inside), every way to run along them, and what is left behind. New strips are added for some rounds. Then all closed sweeps E,W or E,W,E,W with a drift.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <algorithm>
#include <thread>
#include <mutex>
#include <atomic>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; const int W=260,H=72,BY=30;
typedef std::vector<uint8_t> Med;  // rows from bottom to top, 4-bit pattern each (bit x mod 4), first and last row not empty
static Med rotm(const Med&m,int k){ Med r=m; for(auto&v:r) v=(uint8_t)(((v<<k)|(v>>(4-k)))&15); return r; }
static std::pair<Med,int> canon(const Med&m){ Med b=m; int bk=0; for(int k=1;k<4;k++){ Med r=rotm(m,k); if(r<b){ b=r; bk=k; } } return {b,bk}; }  // b = m rotated by bk
static std::string str(const Med&m){ std::string s; for(int i=(int)m.size()-1;i>=0;i--){ for(int x=0;x<4;x++) s+=(m[i]>>x)&1?'#':'.'; if(i) s+='/'; } return s; }
struct Edge{ int dir,to,dy,ph,p,c,k; };   // k = parity class of the ant relative to the strip (x+y+heading mod 2)
struct Run{ int dir; Med m; int dy,p,c; int x,y,h; };
static void runs(const Med&m,std::vector<Run>&out){ static thread_local std::vector<uint8_t> g(W*H); static thread_local std::vector<int8_t> t(9000); static thread_local std::vector<short> X(9001),Y(9001); int h0=(int)m.size(); std::set<std::pair<int,std::pair<Med,int>>> seen;
    for(int ph=0;ph<4;ph++) for(int dy=-3;dy<h0+3;dy++) for(int hd=0;hd<4;hd++){ for(int y=0;y<H;y++){ int r=y-BY; uint8_t v=r>=0&&r<h0?m[r]:0; for(int x=0;x<W;x++) g[y*W+x]=(v>>(x&3))&1; } int x=128+ph,y=BY+dy,h=hd,n=0; bool ok=false; for(;n<8000;n++){ X[n]=x;Y[n]=y; if(x<36||x>W-37){ ok=true; break; } if(y<4||y>H-5) break; uint8_t&c=g[y*W+x]; t[n]=c; c^=1; h=(h+(t[n]?3:1))&3; x+=DX[h]; y+=DY[h]; }
        if(!ok||n<200) continue; int p=0; for(int q=2;q<=160&&!p;q+=2){ bool e=true; int need=std::min(n-q-1,std::max(3*q,120)); if(need<2*q) break; for(int i=n-1;i>=n-need&&e;i--) if(t[i]!=t[i-q]) e=false; if(e) p=q; } if(!p) continue; int cx=X[n]-X[n-p]; if(!cx||Y[n]!=Y[n-p]) continue; int dir=cx>0?1:-1; // strip left behind: 24 columns well behind the ant
        int a=dir>0?W-37-60:36+36; Med r; bool per=true; int lo=-1,hi=-1; std::vector<uint8_t> rows(H,0); for(int yy=0;yy<H&&per;yy++){ uint8_t v=0; for(int q=0;q<4;q++) if(g[yy*W+a+q]) v|=1<<((a+q)&3); for(int q=4;q<24;q++) if(g[yy*W+a+q]!=((v>>((a+q)&3))&1)){ per=false; break; } rows[yy]=v; if(v){ if(lo<0) lo=yy; hi=yy; } } if(!per||lo<0) continue; for(int yy=lo;yy<=hi;yy++) r.push_back(rows[yy]); int kc=(128+ph+dy+hd)&1; auto key=std::make_pair(dir*2+kc,std::make_pair(r,lo-BY)); if(!seen.insert(key).second) continue; out.push_back({dir,r,lo-BY,p,std::abs(cx),128+ph,dy,hd}); } }
int main(int ac,char**av){ int hm=atoi(av[1]),R=atoi(av[2]); std::map<Med,int> id; std::vector<Med> M; std::vector<std::vector<Edge>> E; std::vector<std::vector<Run>> RR; auto add=[&](const Med&c){ auto it=id.find(c); if(it!=id.end()) return it->second; int k=(int)M.size(); id[c]=k; M.push_back(c); return k; }; for(int h=1;h<=hm;h++){ long tot=1; for(int i=0;i<h;i++) tot*=16; for(long v=0;v<tot;v++){ Med m; long q=v; for(int i=0;i<h;i++){ m.push_back(q&15); q>>=4; } if(!m[0]||!m[h-1]) continue; auto c=canon(m); if(c.first==m) add(m); } } int base=(int)M.size(); size_t from=0;
    for(int r=0;r<R;r++){ size_t to=M.size(); RR.resize(to); std::atomic<size_t> ni{from}; std::vector<std::thread> th; for(int k=0;k<(int)std::thread::hardware_concurrency()&&k<40;k++) th.emplace_back([&]{ for(;;){ size_t i=ni++; if(i>=to) break; runs(M[i],RR[i]); } }); for(auto&t:th) t.join(); E.resize(to); for(size_t i=from;i<to;i++) for(auto&q:RR[i]){ if(q.m.size()>7) continue; auto c=canon(q.m); int j=add(c.first); E[i].push_back({q.dir,j,q.dy,(4-c.second)&3,q.p,q.c,(q.x+q.y+q.h)&1}); } from=to; printf("round %d: %zu strips examined, %zu known\n",r+1,to,M.size()); }
    E.resize(M.size()); int run1=0,run2=0; for(auto&e:E){ bool a=false,b=false; for(auto&q:e){ if(q.dir>0) a=true; else b=true; } run1+=a||b; run2+=a&&b; } printf("%d basic strips; strips with a clean run %d, in both directions %d\n",base,run1,run2);
    // closed sweeps that ONE ant can do for ever: after every run the class of the ant relative to the new strip is k+dy+ph (mod 2) and must fit the next run
    auto nk=[&](const Edge&e){ return (e.k+e.dy+e.ph)&1; }; std::set<std::string> done; FILE*f=fopen("sweeps.txt","w"); long n2=0,n4=0,n6=0; int LM=ac>3?atoi(ac>3?av[3]:"4"):4; std::vector<const Edge*> st; std::vector<std::vector<int>> from0(M.size());
    for(int i=0;i<(int)M.size();i++){ std::set<std::string> mine; for(int k0=0;k0<2;k0++){ auto rec=[&](auto&&self,int m,int k,int dir,int d,int len)->void{ if(len&&dir>0&&m==i&&k==k0){ if(d){ std::string t=std::to_string(len)+" drift "+std::to_string(d)+" : "+str(M[i]); for(auto*e:st) t+=std::string(" -")+(e->dir>0?"E":"W")+std::to_string(e->p)+"/"+std::to_string(e->c)+"("+std::to_string(e->dy)+")-> "+str(M[e->to]); mine.insert(t); } return; } if(len>=LM) return; if(m>=(int)E.size()) return; for(auto&e:E[m]) if(e.dir==dir&&e.k==k&&e.to>=i&&(M[e.to].size()<=6)){ st.push_back(&e); self(self,e.to,nk(e),-dir,d+e.dy,len+1); st.pop_back(); } }; if(E[i].size()&&M[i].size()<=6) rec(rec,i,k0,1,0,0); } for(auto&t:mine){ fprintf(f,"%s\n",t.c_str()); (t[0]=='2'?n2:t[0]=='4'?n4:n6)++; } } fclose(f); printf("closed sweeps with a drift that one ant can repeat: %ld of length 2, %ld of length 4, %ld of length 6\n",n2,n4,n6); }
