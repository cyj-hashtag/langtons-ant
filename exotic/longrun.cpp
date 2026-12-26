// longrun maxsteps x,y x,y ... : run one start on a growing grid; report when the 104-step highway begins, and the size of the picture along the way
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <cstring>
int main(int ac,char**av){ long N=atol(av[1]); const int S=16384,O=S/2; std::vector<uint8_t> g((size_t)S*S,0); for(int i=2;i<ac;i++){ int x,y; if(sscanf(av[i],"%d,%d",&x,&y)==2) g[(size_t)(O+y)*S+O+x]=1; } static const int DX[4]={0,1,0,-1},DY[4]={1,0,-1,0}; int x=O,y=O,h=0,x0=O,x1=O,y0=O,y1=O; uint8_t r[128]; memset(r,2,128); long per=0,n=0,next=10000; for(;n<N;n++){ if(x<4||y<4||x>S-5||y>S-5){ printf("edge of the grid at step %ld\n",n); break; } uint8_t&a=g[(size_t)y*S+x]; int c=a; a^=1; h=(h+(c?3:1))&3; x+=DX[h]; y+=DY[h]; if(x<x0)x0=x; if(x>x1)x1=x; if(y<y0)y0=y; if(y>y1)y1=y; if(r[(n-104)&127]==c) per++; else per=0; r[n&127]=c; if(per>=2080){ printf("HIGHWAY from step %ld\n",n-per-104); break; } if(n+1==next){ printf("step %ld box x %d..%d y %d..%d ant (%d,%d)\n",n+1,x0-O,x1-O,y0-O,y1-O,x-O,y-O); next=next<100000?next+10000:next*2; } } printf("end at %ld\n",n); }
