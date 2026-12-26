#include "../engine/core.h"
#include "gant.h"
int main(int ac,char**av){ std::vector<GPar> P; { FILE*f=fopen("D:/LangtonsAnt/runs/g5.all","r"); char b[512]; int n=0; while(fgets(b,512,f)&&P.size()<1100){ if(n++%53) continue; int cb,nr,tA,tB,t,k,o; sscanf(b,"%d %d %d %d %d %d%n",&cb,&nr,&tA,&tB,&t,&k,&o); GPar p; p.k=k; for(int i=0;i<k;i++){ int x,y,m; sscanf(b+o," %d,%d%n",&x,&y,&m); o+=m; p.xy[i][0]=x;p.xy[i][1]=y; } p.lo=tA-3;p.hi=tB+1000; P.push_back(p);} fclose(f); }
    GAnt G; if(!G.init("D:/LangtonsAnt",0,64,1536,300000)) return 1; std::vector<GOut> out; int nch=0; auto now=[]{return std::chrono::steady_clock::now();}; auto ms=[](auto a,auto b){return std::chrono::duration<double>(b-a).count()*1e3;}; G.run(P.data(),1100,out,nch);
    auto t=[&](const char*nm){ auto a=now(); for(int i=0;i<10;i++){ out.clear(); G.run(P.data(),1100,out,nch);} auto b=now(); printf("%s: %.2f ms (%d children)\n",nm,ms(a,b)/10,nch); };
    G.maxc=0; t("base walk only, no snapshots written"); G.maxc=300000; G.TE=1; G.GF=1; t("base + snapshots + load + 64 steps"); auto Q=P; for(auto&p:P) p.lo=100000; t("base walk without any child"); P=Q; }
