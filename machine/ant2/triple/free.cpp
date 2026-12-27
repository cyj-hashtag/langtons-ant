// free problem.bin seconds threads out.txt [maxcycles 24] [R0 3] [R1 16] [pass limit 12000] [bx -4] [by -2] : corners with n laps and a free way out. The window moves by (2,2) per cycle.
// A patch counts when the turns of whole cycles repeat (period 1..4 cycles, three times in a row). Output: variant, seed, period, cycles until then, turns and way out of every pass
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
typedef uint64_t u64; typedef uint8_t u8; typedef int32_t i32;
struct Rng{ u64 s; u64 next(){ s^=s<<13; s^=s>>7; s^=s<<17; return s*0x2545F4914F6CDD1Dull; } };
int main(int ac,char**av){ FILE*f=fopen(av[1],"rb"); if(!f){ printf("no file\n"); return 1; } i32 H[8]; if(fread(H,4,8,f)!=8||H[0]!=0x46524545) return 1; const int NV=H[1],n=H[2],W=H[3],cx=H[4],cy=H[5],rows=H[6],col=H[7]; std::vector<i32> P(4*n*NV); std::vector<u8> B((size_t)NV*W*W),I((size_t)NV*n*rows*W); for(int v=0;v<NV;v++){ size_t r=fread(&P[4*n*v],4,4*n,f); r+=fread(&B[(size_t)v*W*W],1,W*W,f); r+=fread(&I[(size_t)v*n*rows*W],1,(size_t)n*rows*W,f); if(!r) return 1; } fclose(f);
    double sec=atof(av[2]); int nt=atoi(av[3]); FILE*o=fopen(av[4],"w"); const int MC=ac>5?atoi(av[5]):24,R0=ac>6?atoi(av[6]):3,R1=ac>7?atoi(av[7]):16,TL=ac>8?atoi(av[8]):12000,bx=ac>9?atoi(av[9]):-4,by=ac>10?atoi(av[10]):-2; std::mutex mu; std::atomic<u64> tries{0},steps{0},hits{0}; std::vector<u64> surv(MC+1,0); auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th; u64 base=(u64)T0.time_since_epoch().count();
    const int M=4,xl=M,xh=W-1-M,yl=M,yh=W-1-M; const int dn[4]={W,1,-W,-1};
    for(int t=0;t<nt;t++) th.emplace_back([&,t]{ Rng r{(base^(0x9E3779B97F4A7C15ull*(t+1)))|1}; for(int i=0;i<9;i++) r.next(); std::vector<u8> g(W*W); std::vector<u64> sv(MC+1,0); u64 tr=0,st=0; std::vector<u64> h(MC*n); std::vector<int> len(MC*n),ex(MC*n),ey(MC*n);
        while(el()<sec) for(int rep=0;rep<16;rep++){ tr++; const u64 seed=r.next(); Rng q{seed|1}; q.next(); int v=(q.next()>>20)%NV; memcpy(g.data(),&B[(size_t)v*W*W],W*W); int R=R0+(q.next()>>20)%(R1-R0+1),dens=20+(q.next()>>20)%200,ox=bx+(int)((q.next()>>20)%9)-4,oy=by+(int)((q.next()>>20)%9)-4; for(int j=-R;j<=R;j++) for(int i=-R;i<=R;i++) if((int)((q.next()>>24)&511)<dens){ int X=cx+ox+i,Y=cy+oy+j; if(X>=M&&X<W-M&&Y>=rows&&Y<W-M) g[Y*W+X]^=1; }
            int c=0; bool good=true; int per=0; for(;c<MC&&good&&!per;c++){ for(int k=0;k<n&&good;k++){ const u8*ip=&I[((size_t)v*n+k)*rows*W]; for(int y=0;y<rows;y++) memcpy(&g[y*W+col],ip+y*W+col,W-col); const i32*p=&P[4*(v*n+k)]; int a=p[1]*W+p[0],d=p[2],s=0; u64 hs=0xcbf29ce484222325ull; u8*G=g.data(); bool out=false;
                        while(s<TL){ for(int z=0;z<4;z++){ int cc=G[a]; G[a]=cc^1; d=(d+(cc?3:1))&3; a+=dn[d]; hs=(hs^cc)*0x100000001b3ull; } s+=4; int x=a%W,y=a/W; if(x<xl||x>xh||y<yl||y>yh){ out=true; good=(x<xl)||(y<yl&&x<col-6); ex[c*n+k]=x; ey[c*n+k]=y; break; } }
                        st+=s; if(!out) good=false; h[c*n+k]=hs; len[c*n+k]=s; }
                if(!good) break; for(int y=0;y<W-2;y++) memcpy(&g[y*W],&g[(y+2)*W+2],W-2); for(int y=0;y<W-2;y++) g[y*W+W-2]=g[y*W+W-1]=0; memset(&g[(W-2)*W],0,2*W);
                for(int pp=1;pp<=4&&!per;pp++) if(c+1>=4*pp&&c>=5){ bool ok=true; for(int j=0;j<3*pp*n&&ok;j++) if(h[(c+1)*n-1-j]!=h[(c+1)*n-1-j-pp*n]) ok=false; if(ok) per=pp; } }
            sv[std::min(c,MC)]++; if(per||c>=MC){ hits++; std::lock_guard<std::mutex> l(mu); if(hits<200000){ fprintf(o,"%d %llu %d %d",v,(unsigned long long)seed,per,c); for(int j=(per?per:6)*n;j>0;j--) fprintf(o," %d:%d,%d",len[c*n-j],ex[c*n-j]-cx,ey[c*n-j]-cy); fprintf(o,"\n"); } } }
        tries+=tr; steps+=st; std::lock_guard<std::mutex> l(mu); for(int i=0;i<=MC;i++) surv[i]+=sv[i]; });
    for(auto&x:th) x.join(); fclose(o); printf("%.3g patches (%.3g/s), %.3g steps/s, periodic %llu; ended after cycles:",(double)tries,(double)tries/el(),(double)steps/el(),(unsigned long long)hits); for(int i=0;i<=MC;i++) if(surv[i]) printf(" %d:%llu",i,(unsigned long long)surv[i]); printf("\n"); }
