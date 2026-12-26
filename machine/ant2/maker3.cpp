// maker3 (ends may move sideways) seq nmax threads depth [maxsteps cons] : systematic search for a right end of a solid line that rebuilds itself on blank ground.
// seq = arrival/departure pairs of one cycle. Arrivals: A = 20-step walk below (line -3), B = 4-step walk above (line +1). Departures: a = 4-step walk below (line -1), b = 20-step walk above (line +3).
// The line moves by s rows per cycle; ground ahead is blank; depth = how far ahead the ant may go. Left ends are the same thing turned by 180 degrees (A<->b, B<->a swap roles).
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
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; const int W=64,H=112,CX=30,CY=56; static std::string PR; static int NM,SS,DD,TM; static bool CONS; static std::mutex mu; static long byd[32]; static std::atomic<long> leaves{0},trunc_{0},nodes{0},found{0},bad_{0};
struct S{ uint8_t cur[W*H],kn[W*H],ini[W*H]; int x,y,h,st,t,n,row,par; std::vector<int> log,seen,forced; long lv=0,tr=0,nd=0,sf=0; std::vector<int> pre,cho; size_t pi=0; bool split=false; int depth=0; std::vector<std::vector<int>>*jobs=0;
    static int id(int x,int y){ return (CY+y)*W+CX+x; }
    void place(char a){ if(a=='A'){ x=-17; y=row-2; h=2; } else { x=-17; y=row; h=1; } if(((x+y+h)&1)!=par) x--; t=0; }
    bool clean(int r){ for(int xx=-14;xx<=-10;xx++) for(int yy=-36;yy<=36;yy++) if(cur[id(xx,yy)]!=(yy==r)) return false; return true; }
    void leaf(){ lv++; int D=-1; for(int dx=0;dx<=14&&D<0;dx+=2){ const int d=SS*W+dx; bool ok=true; for(size_t i=0;i<seen.size()&&ok;i++){ int c=seen[i],g=ini[c]; bool hit=false; for(int q=c+d;q>=0&&q<W*H&&(q%W)>=(c%W);q+=d) if(kn[q]==2){ if(cur[q]!=g) ok=false; hit=true; break; } if(!hit&&g) ok=false; int q=c-d; if(ok&&q>=0&&q<W*H&&(q%W)<=(c%W)&&q%W-CX<-6&&cur[c]!=(q/W-CY==0)) ok=false; } if(ok) D=dx; } if(D<0) return; { std::lock_guard<std::mutex> l(mu); byd[D]++; }
        std::lock_guard<std::mutex> l(mu); if(found++<3){ printf("  FOUND %s: end moves %d sideways per cycle, %d squares seen, start pattern (> line):\n",PR.c_str(),D,n); int y0=99,y1=-99,x1=-99; for(int c:seen){ int yy=c/W-CY,xx=c%W-CX; y0=std::min(y0,yy);y1=std::max(y1,yy);x1=std::max(x1,xx); } for(int yy=y1;yy>=y0;yy--){ printf(yy==0?"    >":"     "); for(int xx=-8;xx<=x1;xx++){ int c=id(xx,yy); printf("%c",kn[c]==2?(ini[c]?'#':'.'):(xx<-6?(yy==0?'#':'.'):' ')); } printf("\n"); } fflush(stdout); } }
    bool ahead(int yy){ return SS<0?yy<=-SS-1-DD:yy>=DD-SS+1; }
    void go(){ for(;;){ int c=id(x,y); if(kn[c]==0&&ahead(y)){ kn[c]=2; ini[c]=cur[c]=0; seen.push_back(c); forced.push_back(c); if(!step()) return; continue; }
            if(kn[c]==0){ if(n>=NM){ tr++; return; } nd++; if(split&&(int)cho.size()==depth){ jobs->push_back(cho); return; } int sx=x,sy=y,sh=h,ss=st,stt=t,sr=row; size_t lg=log.size(),lf=forced.size(),lsn=seen.size(); int only=-1; if(!split&&pi<pre.size()) only=pre[pi++]; for(int v=0;v<2;v++){ if(only>=0&&v!=only) continue; kn[c]=2; ini[c]=cur[c]=v; seen.push_back(c); n++; if(split) cho.push_back(v); size_t spi=pi; if(step()) go(); pi=spi; if(split) cho.pop_back(); while(log.size()>lg){ cur[log.back()]^=1; log.pop_back(); } x=sx;y=sy;h=sh;st=ss;t=stt;row=sr; n--; while(forced.size()>lf){ kn[forced.back()]=0; cur[forced.back()]=0; forced.pop_back(); } seen.resize(lsn); kn[c]=0; cur[c]=0; } return; }
            if(!step()) return; } }
    bool step(){ int c=id(x,y); int v=cur[c]; cur[c]^=1; log.push_back(c); h=(h+(v?3:1))&3; x+=DX[h]; y+=DY[h]; t++; if(x>22||y>(SS>0?DD:26)||y<(SS<0?-DD:-26)||t>TM) { sf++; return false; }
        if(x<-16&&t>30){ int r=row+(PR[st]=='A'?-3:1)+(PR[st+1]=='a'?-1:3); if(!clean(r)){ sf++; return false; } row=r; st+=2; if(st==(int)PR.size()){ leaf(); return false; } place(PR[st]); for(int xx=-CX+1;xx<-13;xx++) for(int yy=-36;yy<=36;yy++){ int q=id(xx,yy); uint8_t w=(yy==row); if(cur[q]!=w){ cur[q]=w; log.push_back(q); } } }
        return true; }
    void init(int p){ memset(cur,0,sizeof cur); memset(kn,0,sizeof kn); memset(ini,0,sizeof ini); for(int yy=-CY;yy<H-CY;yy++) for(int xx=-CX;xx<-6;xx++) kn[id(xx,yy)]=1; for(int xx=-CX;xx<-6;xx++) cur[id(xx,0)]=1; row=0; st=0; n=0; par=p; log.clear(); seen.clear(); forced.clear(); place(PR[0]); } };
int main(int ac,char**av){ PR=av[1]; NM=atoi(av[2]); int nt=atoi(av[3]); DD=atoi(av[4]); TM=ac>5?atoi(av[5]):420; CONS=ac>6&&atoi(av[6]); SS=0; for(char c:PR) SS+=c=='A'?-3:c=='B'?1:c=='a'?-1:3; if(!SS){ printf("%s: the line does not move\n",PR.c_str()); return 0; } auto T0=std::chrono::steady_clock::now(); for(int p=0;p<2;p++){ std::vector<std::vector<int>> jobs; { S*s=new S; s->init(p); s->split=true; s->depth=std::min(16,NM-1); s->jobs=&jobs; s->go(); delete s; } std::atomic<size_t> ni{0}; std::vector<std::thread> th; for(int k=0;k<nt;k++) th.emplace_back([&]{ S*s=new S; for(;;){ size_t i=ni++; if(i>=jobs.size()) break; s->init(p); s->pre=jobs[i]; s->pi=0; s->go(); } leaves+=s->lv; trunc_+=s->tr; nodes+=s->nd; bad_+=s->sf; delete s; }); for(auto&x:th) x.join(); }
    printf("%-8s line moves %+d, reach %2d, up to %d unknown squares: nodes %.3g, complete cycles %.3g, SELF-REBUILDING: %ld  (%.1f s)",PR.c_str(),SS,DD,NM,(double)nodes,(double)leaves,(long)found,std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count()); for(int i=0;i<32;i++) if(byd[i]) printf(" sideways %d: %ld",i,byd[i]); printf("\n"); }
