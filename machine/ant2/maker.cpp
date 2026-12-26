// maker protocol nmax threads lowest [maxsteps per visit] : systematic search for a right end of the curtain that rebuilds itself. protocol = arrivals in one cycle, e.g. AB (A: 20-step walk below, line down 3; B: 4-step walk above, line up 1);
// after every arrival the ant must leave to the left as the 4-step walk below (line down 1). Unknown squares are branched on when first seen (at most nmax). Shift per cycle: 4 rows for every A.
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
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; const int W=64,H=96,CX=30,CY=48; // square (x,y) at (CX+x,CY+y)
static const bool CONS=getenv("CONS")!=0; /* control: allow a ready-made pattern ahead */ static std::string PR; static int NM,SH,DD,TM; static std::mutex mu; static std::atomic<long> leaves{0},trunc_{0},nodes{0},found{0},stagefail{0};
struct S{ uint8_t cur[W*H],kn[W*H],ini[W*H]; int x,y,h,st,t,n,row; std::vector<int> log,seen,forced; long lv=0,tr=0,nd=0,sf=0; std::vector<int> pre; size_t pi=0; bool split=false; int depth=0; std::vector<std::vector<int>>*jobs=0; std::vector<int> cho;
    static int id(int x,int y){ return (CY+y)*W+CX+x; }
    void place(char a){ // arrival on the clean line at row `row`, far left; parity of the ant (x+y+h) even, kept for ever
        if(a=='A'){ x=-17; y=row-2; h=2; } else { x=-17; y=row; h=1; } if(((x+y+h)&1)!=par) x--; t=0; }
    int par=0;
    bool clean(int r){ for(int xx=-14;xx<=-10;xx++) for(int yy=-30;yy<=30;yy++) if(cur[id(xx,yy)]!=(yy==r)) return false; return true; }
    void leaf(){ lv++; for(int c:seen){ int g=ini[c]; bool hit=false; for(int q=c-SH*W;q>=0;q-=SH*W) if(kn[q]==2){ if(cur[q]!=g) return; hit=true; break; } if(!hit&&g&&!CONS){ int xx=c%W-CX,yy=c/W-CY; (void)xx;(void)yy; return; } }
        std::lock_guard<std::mutex> l(mu); if(found++<12){ printf("FOUND self-rebuilding right end, %d squares seen (protocol %s). Start pattern (line row marked >):\n",n,PR.c_str()); int y0=99,y1=-99,x1=-99; for(int c:seen){ int yy=c/W-CY,xx=c%W-CX; y0=std::min(y0,yy);y1=std::max(y1,yy);x1=std::max(x1,xx); } for(int yy=y1;yy>=y0;yy--){ printf(yy==0?"  >":"   "); for(int xx=-8;xx<=x1;xx++){ int c=id(xx,yy); printf("%c",kn[c]==2?(ini[c]?'#':'.'):(xx<-6?(yy==0?'#':'.'):' ')); } printf("\n"); } fflush(stdout); } }
    void go(){ for(;;){ int c=id(x,y); if(kn[c]==0&&y<=SH-1-DD){ kn[c]=2; ini[c]=cur[c]=0; seen.push_back(c); forced.push_back(c); if(!step()) return; continue; }
            if(kn[c]==0){ // first look at an unknown square
                if(n>=NM){ tr++; return; } nd++; if(split&&(int)cho.size()==depth){ jobs->push_back(cho); return; } int sx=x,sy=y,sh=h,ss=st,stt=t,sr=row; size_t lg=log.size(),lf=forced.size(),lsn=seen.size(); int only=-1; if(!split&&pi<pre.size()) only=pre[pi++]; for(int v=0;v<2;v++){ if(only>=0&&v!=only) continue; kn[c]=2; ini[c]=cur[c]=v; seen.push_back(c); n++; if(split) cho.push_back(v); size_t spi=pi; stepgo(); pi=spi; if(split) cho.pop_back(); while(log.size()>lg){ cur[log.back()]^=1; log.pop_back(); } x=sx;y=sy;h=sh;st=ss;t=stt;row=sr; n--; while(forced.size()>lf){ kn[forced.back()]=0; cur[forced.back()]=0; forced.pop_back(); } seen.resize(lsn); kn[c]=0; cur[c]=0; } return; }
            if(!step()) return; } }
    void stepgo(){ if(step()) go(); }
    // one step on a known square; false = this branch is over
    bool step(){ int c=id(x,y); int v=cur[c]; cur[c]^=1; log.push_back(c); h=(h+(v?3:1))&3; x+=DX[h]; y+=DY[h]; t++; if(x>22||y>24||y<-DD||t>TM) { sf++; return false; }
        if(x<-16&&t>30){ int r=row+(PR[st]=='A'?-4:0); if(!clean(r)){ sf++; return false; } row=r; st++; if(st==(int)PR.size()){ leaf(); return false; }
            // complete the line for the next arrival: columns left of -14 become ideal at the new row
            place(PR[st]); for(int xx=-CX+1;xx<-13;xx++) for(int yy=-30;yy<=30;yy++){ int q=id(xx,yy); uint8_t w=(yy==row); if(cur[q]!=w){ cur[q]=w; log.push_back(q); } } }
        return true; }
    void init(int p){ memset(cur,0,sizeof cur); memset(kn,0,sizeof kn); memset(ini,0,sizeof ini); for(int yy=-CY;yy<H-CY;yy++) for(int xx=-CX;xx<-6;xx++) kn[id(xx,yy)]=1; for(int xx=-CX;xx<-6;xx++) cur[id(xx,0)]=1; row=0; st=0; n=0; par=p; log.clear(); seen.clear(); forced.clear(); place(PR[0]); } };
int main(int ac,char**av){ PR=av[1]; NM=atoi(av[2]); int nt=atoi(av[3]); DD=atoi(av[4]); TM=ac>5?atoi(av[5]):420; SH=0; for(char c:PR) if(c=='A') SH+=4; auto T0=std::chrono::steady_clock::now(); for(int p=0;p<2;p++){ std::vector<std::vector<int>> jobs; { S*s=new S; s->init(p); s->split=true; s->depth=std::min(16,NM-1); s->jobs=&jobs; s->go(); delete s; } std::atomic<size_t> ni{0}; std::vector<std::thread> th; for(int k=0;k<nt;k++) th.emplace_back([&]{ S*s=new S; for(;;){ size_t i=ni++; if(i>=jobs.size()) break; s->init(p); s->pre=jobs[i]; s->pi=0; s->go(); } leaves+=s->lv; trunc_+=s->tr; nodes+=s->nd; stagefail+=s->sf; delete s; }); for(auto&x:th) x.join(); }
    printf("protocol %s, lowest row -%d, up to %d unknown squares: nodes %.4g, complete cycles %.4g, given up (too many squares) %.4g, left badly or ran away %.4g, self-rebuilding: %ld, %.1f s\n",PR.c_str(),DD,NM,(double)nodes,(double)leaves,(double)trunc_,(double)stagefail,(long)found,std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count()); }
