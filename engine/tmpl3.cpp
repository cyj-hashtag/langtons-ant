// tmpl: template-guided search from a list of boards (or from all K-square boards that show a wall)
// tmpl in KT TE threads seconds prefix maxWordLen [fromTime:0=after last square,1=after first regular corner]
#include "tmpl.h"
struct Bd{ int k; int8_t xy[20][2]; };
static int KT=8,TE=9000,gA=345,gR=950,FROM=0; static std::mutex mu; static FILE*fs,*fb; static std::atomic<bool> gStop{false};
struct St{ u64 nodes=0,ends=0,match[6]={0},surv=0,cc[40]={0},best[40]={0},work=0; };
struct Ex{ St S; std::vector<TS*> pool; Bd cur; Matcher M; std::vector<std::vector<Match>> ms; 
    Ex(){ for(int i=0;i<40;i++) pool.push_back((TS*)_mm_malloc(sizeof(TS),64)); ms.resize(40); }
    void out(FILE*f,const TS&n,int kk){ fprintf(f,"%d %d %d %d %d %d",n.v.ccb,n.v.cn,n.v.cA,n.v.cB,n.t,kk); for(int a=0;a<kk;a++) fprintf(f," %d,%d",cur.xy[a][0],cur.xy[a][1]); fputc('\n',f); fflush(f); }
    // walk pool[d] naturally until it dies; branch at every wall end
    void explore(int d,int tl){ TS&n=*pool[d]; S.nodes++; int bud=std::min(6,KT-cur.k); int gap0=1000; int prevRun=-1;
        for(;;){ if(n.run>=0&&bud>0&&n.t>tl&&d<38){ int r=TROOT[n.run]; if(r>=0){ // only at cells where the word can leave the wall
                    S.ends++; M.go(n,bud); S.work+=M.work; M.work=0; if(!M.out.empty()){ ms[d]=M.out; for(auto&m:ms[d]){ S.match[m.cost]++; TS&c=*pool[d+1]; memcpy(&c,&n,sizeof(TS)); int k0=cur.k; for(int i=0;i<m.cost;i++){ tsPut(c,m.dx[i],m.dy[i]); cur.xy[k0+i][0]=m.dx[i]; cur.xy[k0+i][1]=m.dy[i]; } cur.k=k0+m.cost; int t1=n.t+m.len; while(c.t<t1) tsStep(c); explore(d+1,t1-1); cur.k=k0; if(gStop) return; } } } }
            tsStep(n); int ref=n.v.e>tl?n.v.e:tl; int lim=n.v.e>tl||d>0?(n.v.lreg?gR:gA):gap0; if(n.t-ref>lim) break; if(n.t>TE){ S.surv++; if(n.v.ccb>=7){ std::lock_guard<std::mutex> l(mu); out(fs,n,cur.k);} break; } }
        int b=n.v.ccb>39?39:n.v.ccb; S.cc[b]++; if(b>=7){ std::lock_guard<std::mutex> l(mu); out(fb,n,cur.k); } }
    void board(const Bd&b){ cur=b; TS&n=*pool[0]; tsInit(n); for(int a=0;a<b.k;a++) tsPut(n,b.xy[a][0],b.xy[a][1]); int left=b.k,tl=0; while(left&&n.t<20000){ u8 c=n.c[tsP(n)]; bool nw=(c&3)==1; tsStep(n); if(nw){left--;tl=n.t;} } if(left) return; n.v.ccb=0; if(FROM==1){ n.v.cn=0; int t0=n.t; while(!n.v.cn&&n.t<t0+3000) tsStep(n); if(!n.v.cn) return; tl=n.t-1; } explore(0,tl); }
};
int main(int ac,char**av){ KT=atoi(av[2]);TE=atoi(av[3]); int nt=atoi(av[4]); double tlim=atof(av[5]); std::string pre=av[6]; int ml=atoi(av[7]); if(ac>8)FROM=atoi(av[8]); loadTemplates(getenv("TMPL")?getenv("TMPL"):"engine/templates.txt",ml,1); fprintf(stderr,"trie nodes %zu\n",TR.size()); fs=fopen((pre+".surv").c_str(),"a"); fb=fopen((pre+".good").c_str(),"a");
    std::vector<Bd> P; { FILE*fi=fopen(av[1],"r"); char b[1024]; while(fgets(b,1024,fi)){ Bd z; z.k=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')&&z.k<18){ int x,y; sscanf(p,"%d,%d",&x,&y); z.xy[z.k][0]=(int8_t)x;z.xy[z.k][1]=(int8_t)y;z.k++; } if(z.k&&z.k<=KT) P.push_back(z);} fclose(fi); }
    std::atomic<size_t> nx{0}; auto t0=std::chrono::steady_clock::now(); std::vector<Ex*> E(nt); std::vector<std::thread> th; for(int w=0;w<nt;w++) th.emplace_back([&,w]{ E[w]=new Ex; for(;;){ size_t id=nx++; if(id>=P.size()||gStop) break; if((id&63)==0&&std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>tlim){gStop=true;break;} E[w]->board(P[id]); } });
    for(auto&x:th)x.join(); St T; for(auto*e:E){ auto&s=e->S; T.nodes+=s.nodes;T.ends+=s.ends;T.surv+=s.surv;T.work+=s.work; for(int i=0;i<6;i++)T.match[i]+=s.match[i]; for(int i=0;i<40;i++)T.cc[i]+=s.cc[i]; } double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
    printf("boards %zu/%zu walks %llu wall ends %llu matches c1 %llu c2 %llu c3 %llu c4 %llu trie steps %.3g SURV %llu %.1fs\n  consecutive corners:",std::min((size_t)nx,P.size()),P.size(),T.nodes,T.ends,T.match[1],T.match[2],T.match[3],T.match[4],(double)T.work,T.surv,e); for(int i=0;i<40;i++) if(T.cc[i]) printf(" %d:%llu",i,T.cc[i]); printf("\n"); }
