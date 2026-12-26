// turn seconds threads L : a sinking line whose right tip eats the ant's own chain (vertical, then turning the corner to the east). Random rubbish at the corner. Does the sweep go round the corner,
// i.e. does a line now standing upright travel east along the lower side, eating the horizontal chain with its upper tip?
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <chrono>
#include <algorithm>
#include <map>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
int main(int ac,char**av){ double sec=atof(av[1]); int nt=atoi(av[2]),L0=atoi(av[3]); const int W=420,H=420,X0=160,Y0=200; std::mutex mu; long tot=0; std::map<int,long> hist; long ok=0; std::vector<std::string> ex; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th; long eaten=0,hw=0,to=0;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g(W*H,0); std::vector<uint32_t> tc; u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(L0+3); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; long n1=0,o1=0,e1=0,h1=0,t1=0; std::map<int,long> hh; std::vector<uint8_t> t(60000); std::vector<short> yy(60000),xx_(60000);
        while(el()<sec) for(int rep=0;rep<16;rep++){ n1++; for(uint32_t a:tc) g[a]=0; tc.clear(); auto put=[&](int x,int y){ size_t a=(size_t)(Y0+y)*W+X0+x; if(!g[a]){ g[a]=1; tc.push_back((uint32_t)a);} };
            int T=L0+(L0&1),y0=20+(int)(rnd()%4); // line 0..T at row y0, tip state on the left; chain ahead at columns T, T+1 with phase 2 (own chain)
            for(int x=0;x<=T;x++) put(x,y0); put(0,y0-1); put(1,y0-1); for(int j=1;j<=y0;j++) put(T+(((j+2)>>1)&1),y0-j); // horizontal part: the same chain turned by 90 degrees (x,y)->(-y,x), starting near the corner; random offset
            int ox=(int)(rnd()%8),oy=-(int)(rnd()%6); for(int j=1;j<=90;j++){ int cx=(((j+2)>>1)&1),cy=-j; put(T+ox-cy,oy+cx); }
            int q=rnd()%4,a=1+rnd()%6,b=1+rnd()%6; for(int j=-a;j<=a;j++) for(int i=-b;i<=b;i++) if((int)(rnd()%8)<q){ size_t p=(size_t)(Y0+j)*W+X0+T+i; g[p]^=1; tc.push_back((uint32_t)p); }
            int x=1,y=y0-1,h=2,n=0,reg=0,best=0; bool out=false,down=false; int run=0; for(;n<50000;n++){ size_t p=(size_t)(Y0+y)*W+X0+x; int c=g[p]; g[p]^=1; tc.push_back((uint32_t)p); t[n]=c; yy[n]=(short)y; xx_[n]=(short)x; h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(y<3) down=true; if(x<-60||x>T+120||y<-110||y>y0+60){ out=true; break; } if(n>=20&&c==t[n-20]) run++; else run=0; if(run>=30) reg++; if(x>best) best=x; if(x>=T+44&&y<=14&&y>=-60&&n>3000){ // travelled 60 columns east: regular?
                        int a2=0; for(int i=n-1200;i<n;i++) if(i>=20&&t[i]==t[i-20]) a2++; bool hwy=true; for(int i=n-600;i<n&&hwy;i++) if(i<104||t[i]!=t[i-104]) hwy=false; if(hwy){ out=true; break; } int lo=999,hi=-999,runsv=0; for(int i=n-2500;i<n;i++){ lo=std::min(lo,(int)yy[i]); hi=std::max(hi,(int)yy[i]); } int vr=0; for(int i=n-2500;i+20<n;i++) if(t[i]==t[i+20]&&xx_[i]==xx_[i+20]&&std::abs(yy[i]-yy[i+20])==2) vr++; if(hi-lo<L0/2+4||vr<700){ hh[-1]++; break; } o1++; hh[a2/100]++; if(true){ std::lock_guard<std::mutex> l(mu); if(ex.size()<5) ex.push_back("offset "+std::to_string(ox)+","+std::to_string(oy)+" regular "+std::to_string(a2)+"/1200, upright 20-step runs "+std::to_string(vr)+"/2500, height "+std::to_string(hi-lo)+", steps "+std::to_string(n)+" ant "+std::to_string(x-T)+","+std::to_string(y)); } break; } }
            if(down) e1++; if(out) h1++; else if(n>=50000) t1++; }
        std::lock_guard<std::mutex> l(mu); tot+=n1; ok+=o1; eaten+=e1; hw+=h1; to+=t1; for(auto&p:hh) hist[p.first]+=p.second; });
    for(auto&x:th) x.join(); printf("line %d: %ld corners; line reached the corner %.3f, ran away %.3f, time out %.3f, got 60 columns east %ld (%.2g); of these, share of 20-step regular motion in the last 1200 steps (per 100):",L0,tot,(double)eaten/tot,(double)hw/tot,(double)to/tot,ok,(double)ok/tot); for(auto&p:hist) printf(" %d:%ld",p.first,p.second); printf("\n"); for(auto&s:ex) printf("   %s\n",s.c_str()); }
