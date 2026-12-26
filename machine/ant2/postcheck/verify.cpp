// Second, independent check of the claims in the post (different code and data layout from curtain_demo.py).
// Page convention: ant on (0,0) facing north, white: right, black: left, flip, step; x east, y north.
// Start(L): black (2-L..1,-1), (-L,-1), (0,0), (1,0) and the column (1-L,4k), k = 0,1,2,...
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <set>
using namespace std;
const int W=2048; static uint8_t g[W][W]; static int X,Y,H; static long T;
static const int dx[4]={0,1,0,-1}, dy[4]={1,0,-1,0};
inline uint8_t&at(int x,int y){ return g[y+W/2][x+W/2]; }
inline int stepant(){ uint8_t&c=at(X,Y); int turn=c?3:1; int r=c; c^=1; H=(H+turn)&3; X+=dx[H]; Y+=dy[H]; T++; return r; }
void start(int L,int food){ memset(g,0,sizeof g); X=Y=H=0; T=0; for(int x=2-L;x<=1;x++) at(x,-1)=1; at(-L,-1)=1; at(0,0)=1; at(1,0)=1; for(int k=0;k<food;k++) at(1-L,4*k)=1; }
int nblack(){ int n=0; for(int i=0;i<W;i++) for(int j=0;j<W;j++) n+=g[i][j]; return n; }
int main(){
  // 1. endless column: period and drift, exact.  Column long enough never to be used up in the test.
  int bad=0;
  for(int L=5;L<=101;L+=2){
    const int P=16*L+32, C=6, F=60; start(L,F); vector<vector<uint8_t>> snap; int minrow=1<<30,maxrow=-(1<<30); vector<int> lo,hi; string w[C+1];
    bool pos=true; set<pair<int,int>> readset;
    for(int c=0;c<=C;c++){ // snapshot at the start of cycle c, frame moved down by 4c
      if(X!=0||Y!=4*c||H!=0) pos=false;
      vector<uint8_t> s; for(int y=-60;y<=4*(F-C-2);y++) for(int x=-L-60;x<=60;x++) s.push_back(at(x,y+4*c)); snap.push_back(s);
      if(c==C) break;
      int a=1<<30,b=-(1<<30); for(int i=0;i<P;i++){ readset.insert({X,Y-4*c}); a=min(a,Y-4*c); b=max(b,Y-4*c); w[c]+=char('0'+stepant()); } lo.push_back(a); hi.push_back(b);
    }
    // rows (in the moving frame) that a cycle reads: m..; the ant can never read below them again, so compare only rows >= m
    int m=1<<30,M=-(1<<30); for(int c=0;c<C;c++){ m=min(m,lo[c]); M=max(M,hi[c]); }
    int width=60+L+60+1; bool same=true; size_t skip=(size_t)(m+60)*width;
    // proof of "for ever": pictures 1 and 2 agree on every row that is ever read again, so by determinism all later cycles are the same
    for(int c=2;c<=C;c++) for(size_t i=skip;i<snap[1].size();i++) if(snap[c][i]!=snap[1][i]) same=false;
    // picture 0 differs from picture 1 only in trail squares; none of them may ever be read
    int diff=0; for(size_t i=skip;i<snap[1].size();i++) if(snap[0][i]!=snap[1][i]){ diff++; int y=(int)(i/width)-60,x=(int)(i%width)-L-60; if(readset.count({x,y})) same=false; }
    bool words=true; for(int c=1;c<C;c++) if(w[c]!=w[0]) words=false;
    // is P the smallest period of the walk?
    int q=P; for(int d=1;d<P;d++) if(P%d==0){ bool r=true; for(int i=d;i<P;i++) if(w[0][i]!=w[0][i-d]){ r=false; break; } if(r){ q=d; break; } }
    if(!(pos&&same&&words&&q==P)) { bad++; printf("L=%d FAILS pos %d picture %d reads %d period %d\n",L,pos,same,words,q); }
    if(L<=13||L==101) printf("L=%3d: period %4d, moves (0,+4), pictures 1..6 identical from row %d up: %s; picture 0 differs in %d trail squares there, never read; rows read %d..%d\n",L,P,m,same?"yes":"NO",diff,m,M);
  }
  printf("endless column, L = 5,7,...,101: %s\n",bad?"SOME FAIL":"all exact");
  // 2. finite column of n squares: how many full cycles, and when does the usual highway start?
  for(int n: {0,1,2,3,5,10,20,40,60,100}){
    int L=5,P=112; start(L,n); int b0=nblack(); int cyc=0; string w0; 
    { start(L,60); for(int i=0;i<P;i++) w0+=char('0'+stepant()); start(L,n); }
    vector<uint8_t> rd; rd.reserve(400000);
    while(T<400000 && abs(X)<W/2-8 && abs(Y)<W/2-8) rd.push_back(stepant());
    while((size_t)(cyc+1)*P<=rd.size()){ bool r=true; for(int i=0;i<P;i++) if(rd[cyc*P+i]!=(uint8_t)(w0[i]-'0')){ r=false; break; } if(!r) break; cyc++; }
    long s=rd.size(); long on=s-104; while(on>0&&rd[on-1]==rd[on+103]) on--; // first step from which reads have period 104
    printf("column of %3d squares (%3d black in all): %3d full cycles; usual highway (period 104) from step %ld, seen for %ld periods, ant then at (%d,%d)\n",n,b0,cyc,on,(s-on)/104,X,Y);
  }
}
