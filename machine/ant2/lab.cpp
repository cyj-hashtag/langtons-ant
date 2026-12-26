// lab i j seconds threads maxlaps : self-rebuilding outward corners from wall type i (east side, ant going north) to wall type j (top side, going west), same ant (parity law) every lap.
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
typedef uint64_t u64; const int S=1400; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct W{ const char*name; int P,K; std::vector<std::string> r; int e=-1; struct Q{int x,y,h;}; std::vector<Q> pose; int w()const{return (int)r[0].size();} };
static std::vector<W> T={ {"32",32,2,{"XX..","XXXX","XX.."}},{"24",24,1,{"XX..","....","..XX"}},{"20 one line",20,3,{"XX"}},{"20 three lines",20,1,{"XX","XX","XX"}},{"16",16,1,{".XX.","..XX",".XX.","..XX"}},{"48",48,4,{"XX..","..XX","X..X","XX..","XX..","X..X",".XX.","..XX","..XX",".XX.","X..X","XX..","XX..","...X"}},{"48b",48,1,{".XXXX...","........","X....XXX"}} };
static inline bool pat(const W&t,int depth,int x,int ph){ if(depth<0||depth>=(int)t.r.size()) return false; int w=t.w(); return t.r[depth][(((x-ph)%w)+w)%w]=='X'; }  // top wall, outermost row depth 0, phase ph
// straight test: finds entry poses (relative to the pattern phase) and the displacement e of the pattern per lap
static bool prep(W&t){ int w=t.w(); std::vector<uint8_t> g((size_t)400*120); auto at=[&](int x,int y)->uint8_t&{ return g[(size_t)(y+60)*400+x]; }; for(int y0=0;y0<=3;y0++) for(int x0=0;x0<w;x0++) for(int h0=0;h0<4;h0++){ std::fill(g.begin(),g.end(),0); for(int x=0;x<400;x++) for(int d=0;d<(int)t.r.size();d++) at(x,-d)=pat(t,d,x,0); int x=360-(360%w)+x0,y=y0,h=h0,n=0; std::vector<uint8_t> s; for(;n<200/2*t.P/(t.P==20?1:1)&&n<2600;n++){ if(x<8||x>395||y<-55||y>55) break; uint8_t&c=at(x,y); s.push_back(c); h=(h+(c?3:1))&3; c^=1; x+=DX[h]; y+=DY[h]; } if((int)s.size()<8*t.P||x>250) continue; bool per=true; for(int i=(int)s.size()-5*t.P;i<(int)s.size();i++) if(s[i]!=s[i-t.P]) per=false; if(!per) continue; int xe=x+24,xs=320; if(xs-xe<4*w) continue; for(int e=0;e<w;e++){ bool ok=true; for(int xx=xe;xx<xs&&ok;xx++) for(int d=0;d<(int)t.r.size();d++) if(at(xx,t.K-d)!=pat(t,d,xx,e)) { ok=false; break; } if(ok){ if(t.e<0) t.e=e; if(t.e==e){ t.pose.push_back({x0,y0,h0}); } break; } } }
    return t.e>=0; }
int main(int ac,char**av){ for(auto&t:T) prep(t); if(ac<3){ for(auto&t:T) printf("%-15s period %d shift %d: displacement %d, %zu entry poses\n",t.name,t.P,t.K,t.e,t.pose.size()); return 0; } const W&A=T[atoi(av[1])],&Bw=T[atoi(av[2])]; double sec=atof(av[3]); int nt=atoi(av[4]),ML=atoi(av[5]); if(A.e<0||Bw.e<0){ printf("wall not usable\n"); return 0; }
    const int LEN=std::max(130,0),C0=330; std::mutex mu; long H[400]={0}; std::atomic<long> tries{0}; struct R{int c;std::string s;}; std::vector<R> best; auto T0=std::chrono::steady_clock::now(); auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); }; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ std::vector<uint8_t> g((size_t)S*S,0); auto at=[&](int x,int y)->uint8_t&{ return g[(size_t)y*S+x]; }; std::vector<uint8_t> t(24000); u64 r=0x9E3779B97F4A7C15ull*(w+1)^777; auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r; }; std::vector<long> h1(400,0); long n1=0; int dA=(int)A.r.size(),dB=(int)Bw.r.size();
        // east wall = top wall turned clockwise: top cell (x,-d) -> (X-d, Y-x). column X-d, height v: char index x=-(v-Y)
        auto east=[&](int X,int d,int v,int ph){ return pat(A,d,-(v-C0),ph); };
        while(el()<sec){ int hi=std::min(S,C0+ML*4+80); for(int y=C0-LEN-110;y<hi;y++) memset(&at(C0-LEN-110,y),0,hi-(C0-LEN-110)); int pA=rnd()%A.w(),pB=rnd()%Bw.w(); for(int v=C0-LEN-100;v<=C0;v++) for(int d=0;d<dA;d++) if(east(C0,d,v,pA)) at(C0-d,v)=1; for(int x=C0-LEN-100;x<=C0;x++) for(int d=0;d<dB;d++) if(pat(Bw,d,x-C0,pB)) at(x,C0-d)=1;
            int q=1+rnd()%5,Rz=2+rnd()%8; for(int i=0;i<Rz+1;i++) for(int j=0;j<Rz+1;j++) if((int)(rnd()%10)<q) at(C0-Rz+1+j,C0-Rz+1+i)^=1; std::string deco; if(ML>0) for(int i=Rz;i>=0;i--){ for(int j=0;j<Rz+1;j++) deco+=at(C0-Rz+1+j,C0-Rz+1+i)?'#':'.'; deco+='/'; }
            n1++; int I=-1,c=0; for(;c<ML;c++){ int X=C0+A.K*c,Y=C0+Bw.K*c,phA=pA+A.e*c,phB=pB+Bw.e*c,ys=Y-LEN; // perfect side below the starting height, nothing outside it
                for(int v=C0-LEN-100;v<=ys+40;v++){ for(int d=0;d<dA;d++) at(X-d,v)=east(X,d,v,phA); for(int x=X+1;x<X+12;x++) at(x,v)=0; }
                // entry pose: a top pose (x0,y0,h) relative to the phase, turned clockwise: position (X+y0, C0-(x0+ph+k*w)), heading h+1
                bool found=false; int x=0,y=0,h=0; int st=rnd()%A.pose.size(); for(size_t k=0;k<A.pose.size()&&!found;k++){ auto&Q=A.pose[(st+k)%A.pose.size()]; for(int m=0;m<2&&!found;m++){ int al=Q.x+phA+(A.w()==2?m:0); int base=C0-al; int v=base-((base-ys)/A.w())*A.w(); int xx=X+Q.y,hh=(Q.h+1)&3; int par=(xx+v+hh)&1; if(I<0||par==I){ x=xx;y=v;h=hh; if(I<0) I=par; found=true; } } } if(!found) break;
                int n=0,run=0,f=0; for(;n<22000;n++){ uint8_t&cc=at(x,y); int k=cc; cc^=1; t[n]=(uint8_t)k; h=(h+(k?3:1))&3; x+=DX[h]; y+=DY[h]; if(n>=Bw.P&&t[n]==t[n-Bw.P]) run++; else run=0; if(x<X-LEN) break; if(x>X+70||y>Y+70||y<C0-LEN-90||x<C0-LEN-90){ f=1; break; } } if(f||n>=22000||run<3*Bw.P||y<=Y) break;
                // both new sides must be perfect away from the corner
                bool ok=true; for(int xx=X-LEN+50;xx<X-LEN+50+4*Bw.w()&&ok;xx++) for(int d=0;d<dB;d++) if(at(xx,Y+Bw.K-d)!=pat(Bw,d,xx-C0,phB+Bw.e)){ ok=false; break; } for(int v=ys+44;v<ys+44+4*A.w()&&ok;v++) for(int d=0;d<dA;d++) if(at(X+A.K-d,v)!=east(X,d,v,phA+A.e)){ ok=false; break; } if(!ok) break;
                for(int xx=C0-LEN-100;xx<X-LEN+46;xx++){ for(int d=0;d<dB;d++) at(xx,Y+Bw.K-d)=pat(Bw,d,xx-C0,phB+Bw.e); for(int yy=Y+Bw.K+1;yy<Y+Bw.K+12;yy++) at(xx,yy)=0; } }
            h1[std::min(c,399)]++; if(c>=10){ std::lock_guard<std::mutex> l(mu); if(best.size()<3000) best.push_back({c,deco+" phases "+std::to_string(pA)+","+std::to_string(pB)}); } }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<400;i++) H[i]+=h1[i]; tries+=n1; });
    for(auto&x:th) x.join(); printf("%s -> %s: %ld corners, laps worked:",A.name,Bw.name,(long)tries); for(int i=0;i<400;i++) if(H[i]) printf(" %d:%ld",i,H[i]); printf("\n"); std::sort(best.begin(),best.end(),[](auto&a,auto&b){return a.c>b.c;}); for(size_t i=0;i<best.size()&&i<(ac>6?atoi(av[6]):1);i++) printf("   %d laps: %s\n",best[i].c,best[i].s.c_str()); }
