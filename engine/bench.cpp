#include "reg.h"
int one(){ Lanes*q=(Lanes*)_mm_malloc(sizeof(Lanes),64); memset(q,0,sizeof(Lanes)); 
  for(int rep=0;rep<2;rep++){ auto t0=std::chrono::steady_clock::now(); u64 st=0; unsigned x=0;
    for(int it=0;it<6000;it++){ for(int i=0;i<L;i++){ idleLane(*q,i); q->on[i]=true; q->g[i][(2080+i*7+it*13)&GM]=48; } for(int c=0;c<60;c++) run32(*q); st+=60*32*L; x+=q->p[0]; }
    double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); if(rep) return (int)(st/e/1e6)+(x==1); } return 0; }
int main(int ac,char**av){ int nt=atoi(av[1]); std::vector<int> r(nt); std::vector<std::thread> th; for(int i=0;i<nt;i++) th.emplace_back([&,i]{r[i]=one();}); for(auto&t:th)t.join(); double s=0; for(int v:r)s+=v; printf("old engine threads=%d total %.3g steps/s\n",nt,s*1e6); }
