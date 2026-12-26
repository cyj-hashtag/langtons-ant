// hard runs threads depth dx : how hard is it to FIND a self-rebuilding right end? Random right ends (fair coins above, blank below) are run through one full cycle. For every completed cycle:
//  n = unknown squares read (cost 2^n for plain search), b = largest value along the way of log2(number of ways to have <= M mismatches among m squares read), M = squares whose colour does not yet agree with the square one cycle below.
//  A search that drops branches with too many mismatches needs about 2^b steps. Printed: expected number of solutions (coin model) reachable with n <= N and with b <= B.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <cmath>
#include <thread>
#include <mutex>
#include <algorithm>
static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; const int W=128,H=160,CX=50,CY=80; typedef uint64_t u64;
int main(int ac,char**av){ long N=atol(av[1]); int nt=atoi(av[2]),D=atoi(av[3]),dx=atoi(av[4]); std::vector<std::vector<double>> lc(400,std::vector<double>(400,0)); { std::vector<std::vector<double>> c(400,std::vector<double>(400,0)); for(int m=0;m<400;m++){ c[m][0]=1; for(int k=1;k<=m;k++) c[m][k]=c[m-1][k-1]+(k<m?c[m-1][k]:0); double s=0; for(int k=0;k<400;k++){ s+=k<=m?c[m][k]:0; lc[m][k]=std::log2(s); } } }
    std::mutex mu; std::vector<double> Fn(400,0),Fb(400,0); long done=0,tot=0; double sn=0,sM=0; std::vector<std::thread> th; for(int k=0;k<nt;k++) th.emplace_back([&,k]{ std::vector<uint8_t> cur(W*H),kn(W*H); std::vector<double> fn(400,0),fb(400,0); long dn=0,tt=0; double a1=0,a2=0; u64 r=0x9E3779B97F4A7C15ull*(k+1)^(u64)(D*100+dx+50); auto rnd=[&]{ r^=r<<13;r^=r>>7;r^=r<<17; return r>>9; }; auto id=[](int x,int y){ return (CY+y)*W+CX+x; }; std::vector<int> P,rd; const int d=-4*W+dx;
        for(long it=0;it<N/nt;it++){ tt++; for(int y=-CY;y<H-CY;y++) for(int x=-CX;x<W-CX;x++) cur[id(x,y)]=x<0?(y==0):0; { u64 z=0; int nb=0; for(int y=4-D;y<=40;y++) for(int x=0;x<=40;x++){ if(!nb){ z=rnd(); nb=50; } cur[id(x,y)]=z&1; z>>=1; nb--; } } std::fill(kn.begin(),kn.end(),0); P.clear(); rd.clear(); int row=0; bool ok=true; int par=rnd()&1; int nun=0,ymin=0; for(int st=0;st<2&&ok;st++){ int x=-13,y,h; if(!st){ y=row-2; h=2; } else { y=row; h=1; } if(((x+y+h)&1)!=par) x--; int t=0; for(;;t++){ int c=id(x,y); if(x>=0){ if(!kn[c]){ kn[c]=1; rd.push_back((int)P.size()); if(y>=4-D) nun++; } P.push_back(c); ymin=std::min(ymin,y); } int v=cur[c]; cur[c]^=1; h=(h+(v?3:1))&3; x+=DX[h]; y+=DY[h]; if(x>38||y>38||y<-D||t>1500||(int)P.size()>900){ ok=false; break; } if(x<-12&&t>30) break; } if(!ok) break; int rr=row+(st?1:-3)-1; for(int xx=-10;xx<=-6&&ok;xx++) for(int yy=-30;yy<=30;yy++) if(cur[id(xx,yy)]!=(yy==rr)){ ok=false; break; } row=rr; if(!st) for(int xx=-CX+2;xx<-9;xx++) for(int yy=-30;yy<=30;yy++) cur[id(xx,yy)]=(yy==row); }
            if(!ok||ymin!=-D) continue; dn++;
            // replay: predicted colour of a square read = current colour of the nearest known square one or more cycles below, blank if none
            std::vector<int8_t> c2(W*H,-1); std::vector<int> cells; { std::vector<uint8_t> s(W*H,0); for(int c:P) if(!s[c]){ s[c]=1; cells.push_back(c); } } int m=(int)cells.size(); std::vector<int> fin(W*H,0); for(int c:cells) fin[c]=cur[c]; auto below=[&](int c,auto&&known){ int x=c%W,y=c/W; for(int j=1;;j++){ int X=x+j*dx,Y=y-4*j; if(Y<1||X<1||X>=W-1) return -1; int q=Y*W+X; if(known(q)) return q; } }; std::vector<int> want(W*H,0); for(int c:cells){ int q=below(c,[&](int z){return kn[z]!=0;}); want[c]=q<0?0:fin[q]; }
            // colours during the replay, starting from the colours that would be consistent
            std::vector<uint8_t> now(W*H,0),k2(W*H,0); std::vector<int> vis(W*H,0); for(int c:P) vis[c]++; double b=0; int M=0,mm=0; std::vector<int> ord; // recompute mismatches from scratch every few steps (slow but simple)
            size_t step=std::max<size_t>(1,P.size()/60); for(int c:cells) now[c]=(uint8_t)((fin[c]+vis[c])&1); for(size_t i=0;i<P.size();i++){ int c=P[i]; if(!k2[c]){ k2[c]=1; ord.push_back(c); } now[c]^=1; if(i%step==0||i+1==P.size()){ M=0; for(int q:ord){ int z=below(q,[&](int e){return k2[e]!=0;}); int pr=z<0?0:now[z]; if(pr!=want[q]) M++; } mm=(int)ord.size(); b=std::max(b,lc[std::min(mm,399)][std::min(M,399)]); } }
            fn[std::min(nun,399)]+=1; fb[std::min((int)std::ceil(b),399)]+=1; a1+=m; a2+=b; }
        std::lock_guard<std::mutex> l(mu); for(int i=0;i<400;i++){ Fn[i]+=fn[i]; Fb[i]+=fb[i]; } done+=dn; tot+=tt; sn+=a1; sM+=a2; });
    for(auto&t:th) t.join(); printf("reach %2d dx %+d: %.4f of random ends complete a cycle; squares read on average %.0f, average b %.0f |",D,dx,(double)done/tot,sn/std::max(1L,done),sM/std::max(1L,done)); double a=0,bb=0; for(int i=0;i<=60;i++){ a+=Fn[i]; bb+=Fb[i]; if(i>=20&&i%5==0) printf(" %d: n %.5f b %.5f;",i,a/tot,bb/tot); } printf("\n"); }
