// verify: independent large-grid simulation (no shared stepping code with core.h). For every board: run up to N steps; report highway onset or "alive"
// highway test: last 104*10 turns are 104-periodic. walls: longest wait without a V window is reported.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <cstdint>
#include <string>
static const char*V="RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR";
int main(int ac,char**av){ // verify file N [skipFields]
    FILE*f=fopen(av[1],"r"); long N=atol(av[2]); int skip=ac>3?atoi(av[3]):6; const int S=4096; std::vector<uint8_t> g((size_t)S*S,0); std::vector<uint8_t> tr(N+1);
    static const int dx[4]={0,1,0,-1},dy[4]={1,0,-1,0}; char b[4096]; long alive=0,hw=0;
    uint32_t rot[32]; for(int i=0;i<32;i++){ uint32_t w=0; for(int j=0;j<32;j++) w=w*2+(V[(i+j)%32]=='L'); rot[i]=w; }
    while(fgets(b,4096,f)){ std::vector<std::pair<int,int>> c; char*p=b; for(int i=0;i<skip;i++){ while(*p==' ')p++; while(*p&&*p!=' ')p++; }
        int x,y,n; while(sscanf(p," %d,%d%n",&x,&y,&n)==2){ c.push_back({x,y}); p+=n; } if(c.empty()) continue;
        std::vector<size_t> touched; for(auto&q:c){ size_t a=(size_t)(q.second+S/2)*S+q.first+S/2; g[a]=1; touched.push_back(a);} 
        int X=S/2,Y=S/2,h=0; long t=0,per=0,lastV=0,maxw=0,onset=-1; uint32_t hist=0; bool edge=false; int cnt=(int)c.size(),mincnt=cnt; long minat=0;
        for(;t<N;t++){ size_t a=(size_t)Y*S+X; uint8_t v=g[a]; g[a]=v^1; touched.push_back(a); tr[t]=v; h=(h+(v?3:1))&3; X+=dx[h];Y+=dy[h]; cnt+=v?-1:1; if(cnt<=mincnt){mincnt=cnt;minat=t+1;}
            hist=hist*2+v; if(t>=31) for(int i=0;i<32;i++) if(hist==rot[i]){ if(t-lastV>maxw&&lastV)maxw=t-lastV; lastV=t; break; }
            if(t>=104&&tr[t]==tr[t-104]) per++; else per=0; if(per>=1040){ onset=t+1-per-104; break; }
            if(X<4||Y<4||X>=S-4||Y>=S-4){edge=true;break;} }
        if(onset>=0){hw++; printf("HIGHWAY from %ld :",onset);} else {alive++; printf("ALIVE after %ld steps%s, last wall %ld, longest wait %ld :",t,edge?" (edge)":"",lastV,maxw);} 
        printf(" k=%zu min %d@%ld",c.size(),mincnt,minat); for(auto&q:c) printf(" %d,%d",q.first,q.second); printf("\n"); for(size_t a:touched) g[a]=0; }
    fprintf(stderr,"alive %ld highway %ld\n",alive,hw);
}
