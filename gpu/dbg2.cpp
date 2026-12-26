#include "../engine/tmpl.h"
#include "gant.h"
int main(){ GAnt G; if(!G.init("D:/LangtonsAnt",0,64,3072,2000000)) return 1; int8_t s[5][2]={{-2,1},{3,4},{4,4},{5,5},{4,7}}; GPar p; p.k=5; memcpy(p.xy,s,10); p.lo=1497;p.hi=2500; std::vector<GPar> P(1,p),Q; std::vector<GOut> out; int n=0; G.run(P.data(),1,out,n); int best=0; for(auto&o:out) best=std::max(best,o.ccb); printf("single: children %d flagged %zu best %d\n",n,out.size(),best);
  TS&w=*(TS*)_mm_malloc(sizeof(TS),64); tsInit(w); for(int j=0;j<5;j++) tsPut(w,s[j][0],s[j][1]); while(w.t<p.lo) tsStep(w); while(w.t<=p.hi){ if(!(w.c[tsP(w)]&2)){ GPar q=p; q.xy[q.k][0]=(int8_t)w.x;q.xy[q.k][1]=(int8_t)w.y;q.k++; q.lo=w.t+1;q.hi=w.t+200; Q.push_back(q);} tsStep(w);} 
  for(int rep=0;rep<3;rep++){ out.clear(); bool ok=G.run(Q.data(),(int)Q.size(),out,n); int b=0,c3=0; for(auto&o:out){ b=std::max(b,o.ccb); c3+=o.ccb>=3; } printf("pairs: parents %zu children %d ok %d flagged %zu best %d with>=3 %d checkpoints %d\n",Q.size(),n,ok,out.size(),b,c3,G.nck); }
  for(auto&o:out) if(o.ccb>=3) printf("   parent sq (%d,%d) + (%d,%d) ccb %d\n",Q[o.par].xy[5][0],Q[o.par].xy[5][1],o.x(),o.y(),o.ccb); }
