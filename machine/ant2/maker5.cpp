// maker5 seq NA NB threads depth maxsteps dx R : ONE sideways step dx, the ant stays in columns <= R, so everything in columns > R-dx is blank at the start;  (was maker4) : systematic search for a right end of the curtain that rebuilds itself after one cycle, possibly moved sideways by any even amount dx in -14..14.
// NA = most unknown squares in the first visit, NB = most NEW unknown squares in all later visits together. Also adds up 2^-(squares) over all completed cycles: in a coin-tossing world this is the expected number of solutions for each dx.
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
#include <cmath>
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; const int W=80,H=112,CX=38,CY=56; static std::string PR; static int NA,NB,SS,DD,TM,DXS,RR; static std::mutex mu; static long byd[64]; static double wt[64],wtAll,wA; static std::atomic<long> leaves{0},nodes{0},found{0},aDone{0};
struct S{ uint8_t cur[W*H],kn[W*H],ini[W*H]; int x,y,h,st,t,n,row,par,lim; std::vector<int> log,seen,forced; long lv=0,nd=0,ad=0; double w[64]={0},wa=0,wA1=0; std::vector<int> pre,cho; size_t pi=0; bool split=false; int depth=0; std::vector<std::vector<int>>*jobs=0;
    static int id(int x,int y){ return (CY+y)*W+CX+x; }
    void place(char a){ if(a=='A'){ x=-17; y=row-2; h=2; } else { x=-17; y=row; h=1; } if(((x+y+h)&1)!=par) x--; t=0; }
    bool clean(int r){ for(int xx=-14;xx<=-10;xx++) for(int yy=-36;yy<=36;yy++) if(cur[id(xx,yy)]!=(yy==r)) return false; return true; }
    void leaf(){ lv++; bool early=false; for(int c:seen){ int xx=c%W-CX; if(xx<=-5&&ini[c]!=((c/W-CY)==0)){ early=true; break; } } if(early){ wa+=std::ldexp(1.0,-n); if(n<64) w[n]+=std::ldexp(1.0,-n); }
        for(int dx=DXS;dx<=DXS;dx+=2){ const int d=SS*W+dx; bool ok=true; for(size_t i=0;i<seen.size()&&ok;i++){ int c=seen[i],g=ini[c],xx=c%W,yy=c/W; bool hit=false; for(int j=1;;j++){ int X=xx+j*dx,Y=yy+j*SS; if(X<1||X>=W-1||Y<1||Y>=H-1) break; int q=Y*W+X; if(kn[q]){ if(cur[q]!=g) ok=false; hit=true; break; } } if(!hit&&g) ok=false; if(ok){ int X=xx-dx,Y=yy-SS; if(X-CX<-6&&X>0&&Y>0&&Y<H&&cur[c]!=(Y-CY==0)) ok=false; } }
            if(ok) for(int xx=-9;xx<-6&&ok;xx++) for(int yy=-36;yy<=36;yy++){ int p=id(xx,yy); int X=xx-dx; bool want; if(X<-6) want=(yy==row); else { int q=id(X,yy-SS); if(kn[q]!=2) continue; want=ini[q]; } if(cur[p]!=want){ ok=false; break; } }
            if(!ok) continue; std::lock_guard<std::mutex> l(mu); byd[(dx+14)/2]++; if(found++<4){ printf("  FOUND %s: moves %+d sideways per cycle, %d squares seen, start pattern (> line):\n",PR.c_str(),dx,n); int y0=99,y1=-99,x1=-99; for(int c:seen){ int yy=c/W-CY,xx=c%W-CX; y0=std::min(y0,yy);y1=std::max(y1,yy);x1=std::max(x1,xx); } for(int yy=y1;yy>=y0;yy--){ printf(yy==0?"    >":"     "); for(int xx=-8;xx<=x1;xx++){ int c=id(xx,yy); printf("%c",kn[c]==2?(ini[c]?'#':'.'):(xx<-6?(yy==0?'#':'.'):' ')); } printf("\n"); } fflush(stdout); } } }
    bool ahead(int yy){ return SS<0?yy<=-SS-1-DD:yy>=DD-SS+1; } bool aheadx(int xx){ return xx>RR-DXS; }
    void go(){ for(;;){ int c=id(x,y); if(kn[c]==0&&(ahead(y)||aheadx(x))){ kn[c]=2; ini[c]=cur[c]=0; seen.push_back(c); forced.push_back(c); if(!step()) return; continue; }
            if(kn[c]==0){ if(n>=lim) return; nd++; if(split&&(int)cho.size()==depth){ jobs->push_back(cho); return; } int sx=x,sy=y,sh=h,ss=st,stt=t,sr=row,sl=lim; size_t lg=log.size(),lf=forced.size(),lsn=seen.size(); int only=-1; if(!split&&pi<pre.size()) only=pre[pi++]; for(int v=0;v<2;v++){ if(only>=0&&v!=only) continue; kn[c]=2; ini[c]=cur[c]=v; seen.push_back(c); n++; if(split) cho.push_back(v); size_t spi=pi; if(step()) go(); pi=spi; if(split) cho.pop_back(); while(log.size()>lg){ cur[log.back()]^=1; log.pop_back(); } x=sx;y=sy;h=sh;st=ss;t=stt;row=sr;lim=sl; n--; while(forced.size()>lf){ kn[forced.back()]=0; cur[forced.back()]=0; forced.pop_back(); } seen.resize(lsn); kn[c]=0; cur[c]=0; } return; }
            if(!step()) return; } }
    bool step(){ int c=id(x,y); int v=cur[c]; cur[c]^=1; log.push_back(c); h=(h+(v?3:1))&3; x+=DX[h]; y+=DY[h]; t++; if(x>RR||y>(SS>0?DD:26)||y<(SS<0?-DD:-26)||t>TM) return false;
        if(x<-16&&t>30){ int r=row+(PR[st]=='A'?-3:1)+(PR[st+1]=='a'?-1:3); if(!clean(r)) return false; row=r; st+=2; if(st==2){ ad++; wA1+=std::ldexp(1.0,-n); lim=n+NB; } if(st==(int)PR.size()){ leaf(); return false; } place(PR[st]); for(int xx=-CX+1;xx<-13;xx++) for(int yy=-36;yy<=36;yy++){ int q=id(xx,yy); uint8_t w=(yy==row); if(cur[q]!=w){ cur[q]=w; log.push_back(q); } } }
        return true; }
    void init(int p){ memset(cur,0,sizeof cur); memset(kn,0,sizeof kn); memset(ini,0,sizeof ini); for(int yy=-CY;yy<H-CY;yy++) for(int xx=-CX;xx<-6;xx++) kn[id(xx,yy)]=1; for(int xx=-CX;xx<-6;xx++) cur[id(xx,0)]=1; row=0; st=0; n=0; par=p; lim=NA; log.clear(); seen.clear(); forced.clear(); place(PR[0]); } };
int main(int ac,char**av){ PR=av[1]; NA=atoi(av[2]); NB=atoi(av[3]); int nt=atoi(av[4]); DD=atoi(av[5]); TM=atoi(av[6]); DXS=atoi(av[7]); RR=atoi(av[8]); SS=0; for(char c:PR) SS+=c=='A'?-3:c=='B'?1:c=='a'?-1:3; if(!SS) return 0; auto T0=std::chrono::steady_clock::now(); for(int p=0;p<2;p++){ std::vector<std::vector<int>> jobs; { S*s=new S; s->init(p); s->split=true; s->depth=std::min(16,NA-1); s->jobs=&jobs; s->go(); delete s; } std::atomic<size_t> ni{0}; std::vector<std::thread> th; for(int k=0;k<nt;k++) th.emplace_back([&]{ S*s=new S; for(;;){ size_t i=ni++; if(i>=jobs.size()) break; s->init(p); s->pre=jobs[i]; s->pi=0; s->go(); } leaves+=s->lv; nodes+=s->nd; aDone+=s->ad; { std::lock_guard<std::mutex> l(mu); for(int i=0;i<64;i++) wt[i]+=s->w[i]; wtAll+=s->wa; wA+=s->wA1; } delete s; }); for(auto&x:th) x.join(); }
    printf("%-5s dx %+d width %2d reach %2d, up to %d+%d squares: nodes %.3g, first visits done %.3g (weight %.4f), cycles %.3g, EXPECTED solutions per sideways step %.4f [last level %.5f], FOUND %ld",PR.c_str(),DXS,RR,DD,NA,NB,(double)nodes,(double)aDone,wA,(double)leaves,wtAll,wt[std::min(63,NA)],(long)found); for(int i=0;i<15;i++) if(byd[i]) printf(" dx%+d:%ld",2*i-14,byd[i]); printf(" (%.1f s)\n",std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count()); }
