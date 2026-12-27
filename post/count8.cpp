// count8 TM : independent check for "every 8-square start behind (-1,1)(-2,-2)(-1,3)(6,0), all squares first read by step TM, ant inside -32..31 until the last square is placed".
// Counts the starts, and runs a random sample (every start equally likely per walk of 7 squares) with a plain simulator until the highway.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <thread>
#include <atomic>
#include <random>
using namespace std; static const int dx[4]={0,1,0,-1},dy[4]={1,0,-1,0};
static int WRAP=0; // 1: the 64x64 board is a torus, as in the program on the graphics card
struct St{ uint8_t b[64][64],v[64][64]; int x,y,h,t; bool in()const{return x>=-32&&x<32&&y>=-32&&y<32;} };
static inline void step(St&s){ uint8_t&c=s.b[s.y+32][s.x+32]; s.v[s.y+32][s.x+32]=1; s.h=(s.h+(c?3:1))&3; c^=1; s.x+=dx[s.h]; s.y+=dy[s.h]; if(WRAP){ s.x=((s.x+32)&63)-32; s.y=((s.y+32)&63)-32; } s.t++; }
int main(int ac,char**av){ int TM=atoi(av[1]),nt=ac>2?atoi(av[2]):24; long want=ac>3?atol(av[3]):200000; WRAP=ac>4?atoi(av[4]):0; int B[4][2]={{-1,1},{-2,-2},{-1,3},{6,0}}; St s; memset(&s,0,sizeof s); for(auto&q:B) s.b[q[1]+32][q[0]+32]=1; int m=0; { bool seen[4]={0}; while(m<4){ for(int i=0;i<4;i++) if(!seen[i]&&s.x==B[i][0]&&s.y==B[i][1]){ seen[i]=1; m++; } step(s); } }
  // s: just after the 4th square was read. Children: every step where the ant stands on a square never read and white
  auto kids=[&](St s,auto&&f){ while(s.t<=TM&&s.in()){ if(!s.v[s.y+32][s.x+32]&&!s.b[s.y+32][s.x+32]){ St q=s; q.b[s.y+32][s.x+32]=1; step(q); f(q,s.x,s.y); } step(s); } };
  struct N{St s;int c[4][2];}; vector<N> L; kids(s,[&](const St&q,int x,int y){ kids(q,[&](const St&r,int u,int w){ N n; n.s=r; n.c[0][0]=x;n.c[0][1]=y;n.c[1][0]=u;n.c[1][1]=w; L.push_back(n); }); });
  atomic<size_t> ni{0}; atomic<long> tot{0},hw{0},no{0},worst{0}; vector<thread> th; size_t M=L.size(); for(int k=0;k<nt;k++) th.emplace_back([&,k]{ mt19937_64 R(k*7919+12345); vector<uint8_t> G((size_t)2048*2048); vector<uint8_t> tr(400000); for(;;){ size_t i=ni++; if(i>=M) break; long c=0; vector<array<int,4>> pick; kids(L[i].s,[&](const St&q,int a,int b){ St z=q; long m=0; while(z.t<=TM&&z.in()){ if(!z.v[z.y+32][z.x+32]&&!z.b[z.y+32][z.x+32]){ m++; if(R()%1000000<(uint64_t)want) pick.push_back({a,b,z.x,z.y}); } step(z); } c+=m; }); tot+=c;
      for(auto&p:pick){ if(p[2]==p[0]&&p[3]==p[1]) continue; fill(G.begin(),G.end(),0); auto at=[&](int x,int y)->uint8_t&{return G[(size_t)(y+1024)*2048+x+1024];}; for(auto&q:B) at(q[0],q[1])=1; at(L[i].c[0][0],L[i].c[0][1])=1; at(L[i].c[1][0],L[i].c[1][1])=1; at(p[0],p[1])=1; at(p[2],p[3])=1; int x=0,y=0,h=0; long t=0; int run=0; bool ok=false; for(;t<400000;t++){ if(abs(x)>1000||abs(y)>1000) break; uint8_t&e=at(x,y); tr[t]=e; run=(t>=104&&tr[t]==tr[t-104])?run+1:0; if(run>=104*20){ ok=true; break; } h=(h+(e?3:1))&3; e^=1; x+=dx[h]; y+=dy[h]; } if(ok){ hw++; if(t>worst) worst=t; } else no++; } } }); for(auto&x:th) x.join();
  printf("TM %d: %zu beginnings with 6 squares, %ld starts with 8; sample %ld on the highway (20 periods seen, latest at step %ld), %ld not within 400,000 steps\n",TM,M,(long)tot,(long)hw,(long)worst,(long)no); }
