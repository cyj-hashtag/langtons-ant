// finite column of n squares: exactly n cycles, then the usual highway?  L = 5,7,..,21 and n = 0..100
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std; const int W=4096; static uint8_t g[W][W]; const int dx[4]={0,1,0,-1},dy[4]={1,0,-1,0};
int main(){ int all=0,okc=0,okh=0; long worst=0; int wl=0,wn=0;
  for(int L=5;L<=21;L+=2) for(int n=0;n<=100;n++){ all++; const int P=16*L+32;
    auto run=[&](int food,long steps,vector<uint8_t>&w,vector<pair<int,int>>&ps,bool stop){ memset(g,0,sizeof g); auto at=[&](int x,int y)->uint8_t&{return g[y+W/2][x+W/2];}; for(int x=2-L;x<=1;x++) at(x,-1)=1; at(-L,-1)=at(0,0)=at(1,0)=1; for(int k=0;k<food;k++) at(1-L,4*k)=1; int X=0,Y=0,H=0; w.clear(); ps.clear();
      for(long t=0;t<steps;t++){ uint8_t&c=at(X,Y); w.push_back(c); ps.push_back({X,Y}); H=(H+(c?3:1))&3; c^=1; X+=dx[H]; Y+=dy[H]; if(abs(X)>W/2-4||abs(Y)>W/2-4) break;
        if(stop&&t%2080==2079&&t>5200){ bool r=true; for(int i=0;i<104*40&&r;i++) if(w[t-i]!=w[t-i-104]) r=false; if(r) break; } } };
    vector<uint8_t> w0,w; vector<pair<int,int>> p0,p; run(130,P,w0,p0,false); run(n,3000000,w,p,true); int c=0; while((size_t)(c+1)*P<=w.size()&&equal(w0.begin(),w0.end(),w.begin()+(size_t)c*P)) c++; okc+=c==n; if(c!=n) printf("L %d n %d: %d cycles\n",L,n,c);
    long e=w.size(),t=e-104; while(t>0&&w[t-1]==w[t+103]) t--; int per=(e-t)/104, ddx=abs(p[e-1].first-p[e-105].first), ddy=abs(p[e-1].second-p[e-105].second); bool h=per>=40&&ddx==2&&ddy==2; okh+=h; if(!h) printf("L %d n %d: no highway in %ld steps\n",L,n,e); long d=t-(long)n*P; if(d>worst){ worst=d; wl=L; wn=n; } }
  printf("%d starts: exactly n cycles in %d, usual highway (104 steps, 2 by 2 squares, at least 40 periods seen) in %d; longest wait after the last cycle %ld steps (L %d, n %d)\n",all,okc,okh,worst,wl,wn); }
