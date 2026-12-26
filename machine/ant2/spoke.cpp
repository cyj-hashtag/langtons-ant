// spoke known.txt threads extra : attach a half-infinite highway trail to a running spiral and see whether the spiral goes on forever crossing it
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <thread>
#include <mutex>
#include <atomic>
#include <map>
#include <set>
#include <algorithm>
const int S=4096; static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0};
struct Ant{ std::vector<uint8_t> g,v; std::vector<uint32_t> tch; int x,y,h; long t; Ant():g((size_t)S*S,0),v((size_t)S*S,0){ reset(); } void reset(){ for(uint32_t a:tch){g[a]=0;v[a]=0;} tch.clear(); x=y=S/2; h=0; t=0; } size_t at(int X,int Y)const{ return (size_t)Y*S+X; }
    inline int step(){ size_t a=at(x,y); int c=g[a]; g[a]=c^1; if(!v[a]){ v[a]=1; tch.push_back((uint32_t)a);} h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; t++; return c; } };
// runs until a highway (104-periodic for 1040 steps), the edge, or n steps; returns 1 highway, 2 edge, 0 still going
static int runOn(Ant&a,long n,std::vector<uint8_t>&ring){ long per=0; ring.assign(128,2); long k=0; for(long i=0;i<n;i++){ int c=a.step(); per=(ring[(k-104)&127]==c)?per+1:0; ring[k&127]=(uint8_t)c; k++; if(per>=1040) return 1; if(a.x<8||a.y<8||a.x>=S-8||a.y>=S-8) return 2; } return 0; }
int main(int ac,char**av){ int nt=atoi(av[2]); long extra=atol(av[3]); std::vector<std::pair<std::string,std::vector<std::pair<int,int>>>> K; { FILE*f=fopen(av[1],"r"); char b[8192]; while(fgets(b,8192,f)){ std::pair<std::string,std::vector<std::pair<int,int>>> z; char*p=strtok(b," \n"); if(!p) continue; z.first=p; while((p=strtok(0," \n"))){ int x,y; if(sscanf(p,"%d,%d",&x,&y)==2) z.second.push_back({x,y}); } if(!z.second.empty()) K.push_back(z); } fclose(f); }
    // the trail: run the empty board onto its highway and read the pattern far from the blob
    std::set<std::pair<int,int>> pat; int sx,sy; { Ant a; for(long i=0;i<14000;i++) a.step(); int x0=a.x,y0=a.y; for(int i=0;i<104;i++) a.step(); sx=a.x-x0; sy=a.y-y0; int mx=a.x-sx*8,my=a.y-sy*8; printf("highway moves (%d,%d) per 104 steps\n",sx,sy); int s=(sx>0)==(sy>0)?1:-1; for(int x=mx;x<mx+2;x++) for(int y=my-60;y<my+60;y++) if(a.g[a.at(x,y)]) pat.insert({((x-S/2)%2+2)%2,(y-S/2)-s*(x-S/2)}); int lo=999,hi=-999; for(auto&q:pat){lo=std::min(lo,q.second);hi=std::max(hi,q.second);} printf("trail: %zu black squares per period, width %d\n",pat.size(),hi-lo+1); std::set<std::pair<int,int>> p2; int mid=(lo+hi)/2; for(auto&q:pat) p2.insert({q.first,q.second-mid}); pat=p2; }
    int diag=(sx>0)==(sy>0)?1:-1; auto base=[&](int x,int y){ int m=((x%2)+2)%2; return pat.count({m,y-diag*x})>0; };   // base pattern around the origin, laid by an ant moving (sx,sy)
    auto rot=[&](int r,int x,int y){ for(int i=0;i<r;i++){ int t=x; x=-y; y=t; } return base(x,y); }; auto rdir=[&](int r,int&x,int&y){ x=sx/2;y=sy/2; for(int i=0;i<r;i++){ int t=x; x=y; y=-t; } }; // pattern rotated clockwise r times
    struct Job{ int k,tm,r,sense,off; }; std::vector<Job> J; for(int k=0;k<(int)K.size();k++) for(int tm=0;tm<3;tm++) for(int r=0;r<4;r++) for(int se=0;se<2;se++) for(int o=-9;o<=9;o++) J.push_back({k,tm,r,se,o}); std::atomic<size_t> nx{0}; std::mutex mu; std::map<std::string,int> surv; long cnt[3]={0,0,0}; long laps[8]={0}; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&]{ Ant a; std::vector<uint8_t> ring; for(;;){ size_t j=nx++; if(j>=J.size()) break; Job&q=J[j]; a.reset(); for(auto&c:K[q.k].second){ size_t p=a.at(S/2+c.first,S/2+c.second); a.g[p]=1; a.tch.push_back((uint32_t)p); } long T0=16000+q.tm*7013; int e=runOn(a,T0,ring); if(e){ continue; }
            int x0=S,x1=0,y0=S,y1=0; for(uint32_t p:a.tch) if(a.v[p]){ int x=p%S,y=p/S; x0=std::min(x0,x);x1=std::max(x1,x);y0=std::min(y0,y);y1=std::max(y1,y);} int cx=(x0+x1)/2,cy=(y0+y1)/2,dx,dy; rdir(q.r,dx,dy); int ox=q.sense?-dx:dx,oy=q.sense?-dy:dy; // the trail runs outward in direction (ox,oy); sense 0: laid by an ant leaving, 1: by an ant arriving
            for(int l=0;l<900;l++) for(int k=-9;k<=9;k++) for(int m=0;m<2;m++){ int X=ox*l+k+(m?0:0),Y=oy*l+(m?1:0)+0; int px=cx+X,py=cy+Y+q.off; if(px<8||py<8||px>=S-8||py>=S-8) continue; size_t p=a.at(px,py); if(a.v[p]) continue; if(rot(q.r,X,Y)&&!a.g[p]){ a.g[p]=1; a.tch.push_back((uint32_t)p);} }
            long t1=a.t; e=runOn(a,extra,ring); std::lock_guard<std::mutex> l(mu); cnt[e]++; if(e==0||(e==2)){ char b[64]; sprintf(b,"%s t%d dir(%d,%d) %s off %d",K[q.k].first.c_str(),q.tm,ox,oy,q.sense?"arriving":"leaving",q.off); surv[b]=e; } long d=(a.t-t1)/20000; laps[std::min(d,7l)]++; } });
    for(auto&x:th) x.join(); printf("runs %ld: highway %ld, still going after %ld more steps %ld, edge %ld\n",cnt[0]+cnt[1]+cnt[2],cnt[1],extra,cnt[0],cnt[2]); printf("steps until the highway (per 20000):"); for(int i=0;i<8;i++) printf(" %ld",laps[i]); printf("\n"); int n=0; for(auto&s:surv) if(n++<25) printf("  survivor: %s (%s)\n",s.first.c_str(),s.second?"edge":"alive"); }
