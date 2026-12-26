// corner5 A B seconds threads maxlaps [show] : one left corner between an incoming wall of type A (east side, ant going north) and an outgoing wall of type B (top side, ant going west), on the real grid.
// Corner content random. Each lap the ant is put back on the ideal wall far below the corner; the wall phases follow from the walls themselves. How many laps in a row does the corner keep working?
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
#include <algorithm>
typedef uint64_t u64; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct W{ const char*name; std::vector<std::string> r; }; static std::vector<W> T={ {"32",{"XX..","XXXX","XX.."}},{"24",{"XX..","....","..XX"}},{"20 one line",{"XX"}},{"20 three lines",{"XX","XX","XX"}},{"16",{".XX.","..XX",".XX.","..XX"}},{"48b",{".XXXX...","........","X....XXX"}} };
static inline int md(int a,int m){ a%=m; return a<0?a+m:a; }
struct Mo{ int dy,h,xm,s,dphi,c; };
// all ways to run along an ideal top wall (going west) that leave the same ideal wall further out
static std::vector<Mo> motions(const W&w){ const int SX=1200,SY=120; int D=(int)w.r.size(),wd=(int)w.r[0].size(); std::vector<uint8_t> g(SX*SY); std::vector<Mo> out; const int Y0=50; auto id=[&](int x,int y,int Y,int ph){ int d=Y-y; return d>=0&&d<D&&w.r[d][md(x+ph,wd)]=='X'; };
    for(int x0=900;x0<900+std::max(wd,4);x0++) for(int dy=-D;dy<=5;dy++) for(int h=0;h<4;h++){ for(int y=0;y<SY;y++) for(int x=0;x<SX;x++) g[y*SX+x]=id(x,y,Y0,0); int x=x0,y=Y0+dy,d=h,n=0; for(;n<12000;n++){ if(x<300||y<4||y>SY-5||x>SX-5) break; int a=y*SX+x,c=g[a]; g[a]^=1; d=(d+(c?3:1))&3; x+=DX[d]; y+=DY[d]; } if(x>=300) continue; bool f=false; for(int s=1;s<=8&&!f;s++) for(int ph=0;ph<wd&&!f;ph++){ bool ok=true; for(int yy=5;yy<SY-5&&ok;yy++) for(int xx=340;xx<x0-14&&ok;xx++) if(g[yy*SX+xx]!=(uint8_t)id(xx,yy,Y0+s,ph)) ok=false; if(ok){ f=true; out.push_back({dy,h,md(x0,wd),s,ph,x0-900}); } } }
    return out; }
int main(int ac,char**av){ const W&A=T[atoi(av[1])],&B=T[atoi(av[2])]; double sec=atof(av[3]); int nt=atoi(av[4]),ML=atoi(av[5]),show=ac>6?atoi(av[6]):3; auto MA=motions(A),MB=motions(B); if(MA.empty()||MB.empty()){ printf("%s -> %s: no clean motion (%zu,%zu)\n",A.name,B.name,MA.size(),MB.size()); return 0; }
    int sA=MA[0].s,sB=MB[0].s; { std::string t; for(auto&m:MA) if(m.s!=sA) t="mixed shifts A"; for(auto&m:MB) if(m.s!=sB) t+=" mixed shifts B"; if(show>8) for(auto&m:MA) printf("  motion: height %d heading %d phase %d shift %d newphase %d\n",m.dy,m.h,m.xm,m.s,m.dphi); if(t.size()) printf("%s\n",t.c_str()); }
    const int DA=(int)A.r.size(),wA=(int)A.r[0].size(),DB=(int)B.r.size(),wB=(int)B.r[0].size(); const int LEN=44,C0=140,S=C0+std::max(sA,sB)*ML+80; int phB=MB[0].dphi; for(auto&m:MB) if(m.dphi!=phB){ printf("several phase shifts on B\n"); break; }
    std::mutex mu; std::atomic<long> tries{0}; std::vector<long> H(ML+1,0); long why[8]={0}; struct R{ int c; std::string s; }; std::vector<R> best; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> g((size_t)S*S,0); u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(atoi(av[1])*7+atoi(av[2])+77); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; std::vector<long> h1(ML+1,0); long w1[8]={0},n1=0; int hiy=S,lo=C0-LEN-40;
        while(el()<sec) for(int rep=0;rep<64;rep++){ n1++; for(int y=lo;y<hiy;y++) memset(&g[(size_t)y*S+lo],0,S-lo); int pa=rnd()%wA,pb=rnd()%wB; auto idA=[&](int x,int y,int X,int p){ int d=X-x; return d>=0&&d<DA&&A.r[d][md(-y+p,wA)]=='X'; }; auto idB=[&](int x,int y,int Y,int p){ int d=Y-y; return d>=0&&d<DB&&B.r[d][md(x+p,wB)]=='X'; };
            for(int y=lo;y<=C0;y++) for(int d=0;d<DA;d++) if(idA(C0-d,y,C0,pa)) g[(size_t)y*S+C0-d]=1; for(int x=lo;x<=C0;x++) for(int d=0;d<DB;d++) if(idB(x,C0-d,C0,pb)) g[(size_t)(C0-d)*S+x]=1;
            int q=1+rnd()%5,Rz=2+rnd()%9; for(int i=-Rz;i<=2;i++) for(int j=-Rz;j<=2;j++) if((int)(rnd()%10)<q) g[(size_t)(C0+i)*S+C0+j]^=1; std::string deco; if(show){ for(int i=2;i>=-Rz;i--){ for(int j=-Rz;j<=2;j++) deco+=g[(size_t)(C0+i)*S+C0+j]?'#':'.'; deco+='/'; } }
            const Mo m=MA[rnd()%MA.size()]; int inc=rnd()%4,o=rnd()%4,c=0,f=0,p0a=pa,p0b=pb; hiy=C0+4; for(;c<ML;c++){ int X=C0+sA*c,Y=C0+sB*c; int ye=Y-LEN+md(o+c*inc,4); while(md(-ye+pa,wA)!=m.xm) ye++; for(int y=std::max(4,Y-LEN-30);y<=ye+6;y++) for(int x=X-DA-3;x<X+10;x++) g[(size_t)y*S+x]=idA(x,y,X,pa); int x=X+m.dy,y=ye,d=(m.h+1)&3,n=0; f=0; int xe=X-LEN,ylim=Y-LEN-24; for(;n<3000;n++){ size_t a=(size_t)y*S+x; int cc=g[a]; g[a]^=1; d=(d+(cc?3:1))&3; x+=DX[d]; y+=DY[d]; if(x<xe) break; if(x>X+40||y>Y+40||y<ylim){ f=1; break; } } hiy=std::max(hiy,std::min(S,Y+45)); if(!f&&n>=3000) f=2; int np=md(pb+phB,wB); if(!f) for(int xx=xe+12;xx<X-26&&!f;xx++) for(int yy=Y-DB-2;yy<Y+sB+6;yy++) if(g[(size_t)yy*S+xx]!=(uint8_t)idB(xx,yy,Y+sB,np)){ f=3; break; }
                int na=md(pa+m.dphi,wA); if(!f) for(int yy=ye+16;yy<Y-26&&!f;yy++) for(int xx=X-DA-2;xx<X+sA+6;xx++) if(g[(size_t)yy*S+xx]!=(uint8_t)idA(xx,yy,X+sA,na)){ f=4; break; } if(f) break; pa=na; pb=np; for(int xx=std::max(4,X-LEN-30);xx<xe+12;xx++) for(int yy=Y-DB-6;yy<Y+sB+14;yy++) g[(size_t)yy*S+xx]=idB(xx,yy,Y+sB,pb); }
            h1[c]++; if(!c) w1[f]++; if(show&&c>=8){ std::lock_guard<std::mutex> l(mu); if(best.size()<3000||c>best.back().c){ best.push_back({c,deco+" phases "+std::to_string(p0a)+","+std::to_string(p0b)+" inc "+std::to_string(inc)}); } } }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<=ML;i++) H[i]+=h1[i]; for(int i=0;i<8;i++) why[i]+=w1[i]; tries+=n1; });
    for(auto&x:th) x.join(); printf("%s -> %s (shifts %d,%d; %zu ways to run): %.3g corners; laps worked:",A.name,B.name,sA,sB,MA.size(),(double)tries); for(int i=0;i<=ML;i++) if(H[i]) printf(" %d:%ld",i,H[i]); printf("  | full %d laps: %ld (1 in %.2g)\n",ML,H[ML],H[ML]?(double)tries/H[ML]:0.0); std::sort(best.begin(),best.end(),[](auto&a,auto&b){return a.c>b.c;}); for(int i=0;i<(int)best.size()&&i<show;i++) printf("   %d laps: %s\n",best[i].c,best[i].s.c_str()); }
