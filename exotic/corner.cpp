// corner THICK K seconds threads B : self-rebuilding outward corners for the 20-step wall. Sides are THICK solid black lines; the wall moves out by K rows per lap.
// East side (ant goes north) meets top side (ant goes west) at the tip C. The tip has a random decoration in a box; after a successful pass the new tip, moved by (K,K), is fed back.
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
#include <map>
#include <set>
#include <algorithm>
typedef uint64_t u64; const int S=256,C0=150; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct Box{ std::vector<uint8_t> c; bool operator<(const Box&o)const{return c<o.c;} bool operator==(const Box&o)const{return c==o.c;} };
int main(int ac,char**av){ const int TH=atoi(av[1]),K=atoi(av[2]); double sec=atof(av[3]); int nt=atoi(av[4]),B=atoi(av[5]); const int b=2,W=B+b+1; std::mutex mu; std::atomic<long> passes{0},oks{0}; long H[260]={0}; std::map<int,long> why; std::vector<std::pair<int,std::string>> best; std::set<std::string> cyc; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); };
    // entry poses on the east side: positions next to the line from which the ant settles into the 20-step wall going north and leaves TH black lines K further out
    struct P{int dx,h;}; std::vector<P> entry; { std::vector<uint8_t> g((size_t)S*S); for(int dx=0;dx<=4;dx++) for(int h=0;h<4;h++) for(int dy=0;dy<2;dy++){ std::fill(g.begin(),g.end(),0); for(int y=0;y<S;y++) for(int j=0;j<TH;j++) g[(size_t)y*S+C0-j]=1; int x=C0+dx,y=20+dy,d=h; std::vector<uint8_t> t; int n=0; for(;n<1600;n++){ size_t a=(size_t)y*S+x; int c=g[a]; g[a]^=1; t.push_back(c); d=(d+(c?3:1))&3; x+=DX[d]; y+=DY[d]; if(x<4||x>S-5||y<4||y>S-5) break; } if(n<1600) continue; int q=1; for(int i=n-200;i<n;i++) if(t[i]!=t[i-20]){q=0;break;} if(!q||y<100) continue; int good=1; for(int yy=70;yy<y-14;yy++) for(int j=0;j<TH;j++) if(!g[(size_t)yy*S+C0+K-j]) good=0; if(dy==0||1){ if(good){ bool dup=false; for(auto&e:entry) if(e.dx==dx&&e.h==h) dup=true; if(!dup) entry.push_back({dx,h}); } } } }
    printf("lines %d, shift %d per lap: %zu entry poses\n",TH,K,entry.size()); if(entry.empty()) return 0; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ std::vector<uint8_t> g((size_t)S*S,0); std::vector<uint8_t> t(8000); u64 r=0x9E3779B97F4A7C15ull*(w+1); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; long h1[260]={0},np=0,no=0; long wy[8]={0};
        auto pass=[&](const Box&D,const P&e,int ph,Box&Dn)->int{ // 0 ok
            for(int y=C0-90;y<C0+60;y++) memset(&g[(size_t)y*S+C0-90],0,150); for(int j=0;j<TH;j++){ for(int y=C0-90;y<=C0-j;y++) g[(size_t)y*S+C0-j]=1; for(int x=C0-90;x<=C0-j;x++) g[(size_t)(C0-j)*S+x]=1; }
            for(int i=0;i<W;i++) for(int j=0;j<W;j++) g[(size_t)(C0-B+i)*S+C0-B+j]=D.c[i*W+j]; int x=C0+e.dx,y=C0-70+ph,d=e.h,n=0,run=0; np++; for(;n<5200;n++){ size_t a=(size_t)y*S+x; int c=g[a]; g[a]^=1; t[n]=(uint8_t)c; d=(d+(c?3:1))&3; x+=DX[d]; y+=DY[d]; if(n>=20&&t[n]==t[n-20]) run++; else run=0; if(x<C0-60) break; if(x>C0+45||y>C0+45||y<C0-85) return 1; }
            if(n>=5200) return 2; if(run<60||y<C0||y>C0+K+4) return 3; for(int j=0;j<TH;j++){ for(int xx=C0-46;xx<C0+K-B;xx++) if(!g[(size_t)(C0+K-j)*S+xx]) return 4; for(int yy=C0-40;yy<C0+K-B;yy++) if(!g[(size_t)yy*S+C0+K-j]) return 5; }
            Dn.c.resize(W*W); for(int i=0;i<W;i++) for(int j=0;j<W;j++) Dn.c[i*W+j]=g[(size_t)(C0+K-B+i)*S+C0+K-B+j]; no++; return 0; };
        while(el()<sec){ Box D; D.c.assign(W*W,0); for(int j=0;j<TH;j++){ for(int i=0;i<=B-j;i++){ D.c[i*W+B-j]=1; D.c[(B-j)*W+i]=1; } } int q=1+rnd()%5,R=2+rnd()%5; for(int i=0;i<W;i++) for(int j=0;j<W;j++) if(i>=B-R&&j>=B-R&&(int)(rnd()%10)<q) D.c[i*W+j]^=1; P e=entry[rnd()%entry.size()]; int ph=rnd()%4,inc=rnd()%4,c=0; std::map<Box,int> seen; Box N; bool cy=false; for(;c<250;c++){ int f=pass(D,e,ph,N); if(f){ if(c==0) wy[f]++; break; } auto it=seen.find(N); if(it!=seen.end()&&c-it->second>=4&&c>8){ cy=true; } seen[N]=c; D=N; ph=(ph+inc)&3; if(cy&&c>60) break; }
            h1[std::min(c,255)]++; if(c>=12){ std::string s; for(int i=W-1;i>=0;i--){ for(int j=0;j<W;j++) s+=D.c[i*W+j]?'#':'.'; s+='/'; } std::lock_guard<std::mutex> l(mu); if(best.size()<4000) best.push_back({c,s+" inc"+std::to_string(inc)+" pose"+std::to_string(e.dx)+","+std::to_string(e.h)}); } }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<256;i++) H[i]+=h1[i]; passes+=np; oks+=no; for(int i=0;i<8;i++) why[i]+=wy[i]; });
    for(auto&x:th) x.join(); printf("passes %.3g, successful %.3g (%.3f%%)\nlaps in a row that the corner worked:",(double)passes,(double)oks,100.0*oks/passes); for(int i=0;i<256;i++) if(H[i]) printf(" %d:%ld",i,H[i]); printf("\nfirst-pass failures: left the area %ld, lost %ld, wrong exit %ld, top line broken %ld, side line broken %ld\n",why[1],why[2],why[3],why[4],why[5]); std::sort(best.begin(),best.end(),[](auto&a,auto&b){return a.first>b.first;}); for(size_t i=0;i<best.size()&&i<6;i++) printf("%d laps %s\n",best[i].first,best[i].second.c_str()); }
