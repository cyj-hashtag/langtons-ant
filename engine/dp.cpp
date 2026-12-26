// dp: grow boards by tight clusters of 1..4 squares; a cluster is kept only if it buys at least one new regular corner.
// dp seeds.txt KT W1 S2 S3 S4 GF GFlast GA GR TE threads secondsPerStage outPrefix [maxPerStage]
#include "reg.h"
#include <array>
struct Bd{ int8_t k,nr; int16_t tA,tB; int8_t xy[10][2]; };
static int KT=8,W1=1000,SP[5]={0,0,200,100,100},GF=460,GFL=256,GA=345,GR=950,TE=9000; static size_t CAP=20000000;
struct LS2{ int nreg,tA,tB,last; bool lreg; };          // per lane: regular corners after the last new square
struct Stats{ u64 leaves=0,steps=0,kept=0,surv=0; u64 far[12]={0}; };
static std::mutex mu;
// corner-aware event: wraps rvEvent, detects new regular transitions
struct Lane2{ int nreg,tA,tB; bool lreg; int crOld; };
struct Gen{ std::vector<RNode> st; int depth,base,K,lo,hi,span; int8_t xy[12][2]; int ts[12]; RNode tmp; Bd rr[L]; int tsq[L];
    bool advance(int i){ RNode&n=st[i]; for(;;){ int lim=i==base?hi:std::min(hi+span,ts[base]+span); if(n.t>lim) return false; if(!(n.g[n.p]&128)&&n.t>=lo) return true; rnStep(n); } }
    bool next(Lanes&q,int lane){
        while(depth>=base){ if(advance(depth)){ RNode&n=st[depth]; xy[depth][0]=(int8_t)n.x; xy[depth][1]=(int8_t)n.y;
                if(depth==K-1){ int t0=n.t; rnCopy(tmp,n); tmp.g[n.p]=48; do rnStep(tmp); while(tmp.t&31); ldLane(q,lane,tmp,t0); rr[lane].k=(int8_t)K; memcpy(rr[lane].xy,xy,20); tsq[lane]=t0; rnStep(n); return true; }
                ts[depth]=n.t; rnCopy(st[depth+1],n); st[depth+1].g[n.p]=48; rnStep(n); rnStep(st[depth+1]); depth++;
            } else depth--; } return false; }
};
static void prB(FILE*f,const Bd&b,int t){ fprintf(f,"%d %d %d %d %d",b.nr,b.tA,b.tB,t,b.k); for(int a=0;a<b.k;a++) fprintf(f," %d,%d",b.xy[a][0],b.xy[a][1]); fputc('\n',f); }
// corner events are recorded by the hook in reg.h through RV.cnr/cA/cB
int main(int ac,char**av){
    FILE*fi=fopen(av[1],"r"); KT=atoi(av[2]);W1=atoi(av[3]);SP[2]=atoi(av[4]);SP[3]=atoi(av[5]);SP[4]=atoi(av[6]);GF=atoi(av[7]);GFL=atoi(av[8]);GA=atoi(av[9]);GR=atoi(av[10]);TE=atoi(av[11]); int nt=atoi(av[12]); double tl=atof(av[13]); std::string pre=av[14]; if(ac>15) CAP=strtoull(av[15],0,10);
    std::vector<std::vector<Bd>> S(KT+1);
    // seeds: lines whose tokens with a comma are squares
    { char b[1024]; while(fgets(b,1024,fi)){ Bd z; memset(&z,0,sizeof z); int k=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')&&k<10){ int x,y; sscanf(p,"%d,%d",&x,&y); z.xy[k][0]=(int8_t)x;z.xy[k][1]=(int8_t)y;k++; } if(!k||k>=KT) continue; z.k=(int8_t)k;
        RNode*n=(RNode*)_mm_malloc(sizeof(RNode),64); rnInit(*n); for(int a=0;a<k;a++) n->g[(((z.xy[a][1]+32)&63)<<6)|((z.xy[a][0]+32)&63)]=48; int left=k,tlast=0; // find time of last square
        while(left&&n->t<20000){ bool nw=!(n->g[n->p]&128)&&(n->g[n->p]&32); rnStep(*n); if(nw){left--;tlast=n->t;} } n->v.cn=0; int c=0; while(n->t<20000){ rnStep(*n); int ref=n->v.e>tlast?n->v.e:tlast; int g=n->v.e>tlast?(n->v.lreg?GR:GA):1700; if(n->t-ref>g) break; } if(n->v.cn>0){ z.nr=(int8_t)n->v.cn; z.tA=(int16_t)n->v.cA; z.tB=(int16_t)n->v.cB; S[k].push_back(z);} _mm_free(n); } }
    for(int k=1;k<KT;k++) printf("seeds k=%d: %zu\n",k,S[k].size()); fflush(stdout);
    FILE*fs=fopen((pre+".surv").c_str(),"a");
    for(int k=1;k<KT;k++){ if(S[k].empty()) continue;
        // dedupe
        if(k>1){ auto key=[](const Bd&a){ std::array<int8_t,20> r; r.fill(0); memcpy(r.data(),a.xy,2*a.k); return r; }; std::sort(S[k].begin(),S[k].end(),[&](const Bd&a,const Bd&b){return key(a)<key(b);}); S[k].erase(std::unique(S[k].begin(),S[k].end(),[&](const Bd&a,const Bd&b){return key(a)==key(b);}),S[k].end()); }
        { u64 s=88172645463325252ull; for(size_t i=S[k].size();i>1;i--){ s^=s<<13;s^=s>>7;s^=s<<17; std::swap(S[k][i-1],S[k][s%i]); } }
        for(int m=1;m<=4&&k+m<=KT;m++){ if(m>1&&SP[m]<=0) continue; int K2=k+m; bool fin=K2==KT; if(!fin&&S[K2].size()>=CAP) continue; std::atomic<size_t> nx{0}; std::atomic<bool> stop{false}; std::vector<Stats> SS(nt); std::vector<std::thread> th; auto t0=std::chrono::steady_clock::now();
            for(int w=0;w<nt;w++) th.emplace_back([&,w]{ Stats&T=SS[w]; std::vector<Bd> out; Lanes*q=(Lanes*)_mm_malloc(sizeof(Lanes),64); Gen*gp=(Gen*)_mm_malloc(sizeof(Gen),64); new(gp)Gen; Gen&g=*gp; g.st.resize(11); int gf=fin?GFL:GF;
                for(;;){ size_t id=nx++; if(id>=S[k].size()||stop) break; if((id&15)==0&&std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>tl){stop=true;break;} const Bd&p=S[k][id];
                    RNode&n=g.st[k]; rnInit(n); for(int a=0;a<k;a++){ n.g[(((p.xy[a][1]+32)&63)<<6)|((p.xy[a][0]+32)&63)]=48; g.xy[a][0]=p.xy[a][0]; g.xy[a][1]=p.xy[a][1]; }
                    g.base=g.depth=k; g.K=K2; g.lo=p.tA-3; g.hi=p.tB+W1; g.span=SP[m]; while(n.t<g.lo) rnStep(n);
                    int act=0; for(int i=0;i<L;i++) if(g.next(*q,i)){ act++; q->v[i].cn=0; } else idleLane(*q,i);
                    while(act){ run32(*q); for(int i=0;i<L;i++) if(q->on[i]){ RV&v=q->v[i]; bool wl=v.e>q->tl[i]; int gp2=wl?q->t[i]-v.e:q->t[i]-q->tl[i]; int lim=wl?(v.lreg?GR:GA):gf; bool lg=q->t[i]>TE;
                        if(gp2>lim||lg){ T.leaves++; T.steps+=q->t[i]-q->tl[i];
                            if(lg){ T.surv++; std::lock_guard<std::mutex> l(mu); Bd r=g.rr[i]; r.nr=(int8_t)(v.cn>120?120:v.cn); r.tA=(int16_t)v.cA; r.tB=(int16_t)v.cB; prB(fs,r,q->t[i]); fflush(fs); }
                            int f=v.cn>11?11:v.cn; T.far[f]++;
                            if(!fin&&v.cn>0){ Bd r=g.rr[i]; r.nr=(int8_t)(v.cn>120?120:v.cn); r.tA=(int16_t)v.cA; r.tB=(int16_t)v.cB; out.push_back(r); T.kept++; }
                            q->on[i]=false; if(g.next(*q,i)) q->v[i].cn=0; else { act--; idleLane(*q,i);} } } }
                    if(out.size()>5000){ std::lock_guard<std::mutex> l(mu); if(S[K2].size()<CAP) S[K2].insert(S[K2].end(),out.begin(),out.end()); out.clear(); } }
                { std::lock_guard<std::mutex> l(mu); S[K2].insert(S[K2].end(),out.begin(),out.end()); } _mm_free(q); });
            for(auto&x:th) x.join(); Stats T; for(auto&s:SS){T.leaves+=s.leaves;T.steps+=s.steps;T.kept+=s.kept;T.surv+=s.surv;for(int i=0;i<12;i++)T.far[i]+=s.far[i];} double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
            printf("%d+%d->%d parents %zu/%zu boards %.3g (%.0f st/bd) %.1fs %.3g st/s kept %llu SURV %llu | new regular corners:",k,m,K2,std::min((size_t)nx,S[k].size()),S[k].size(),(double)T.leaves,(double)T.steps/(T.leaves?T.leaves:1),e,T.steps/e,T.kept,T.surv); for(int i=0;i<12;i++) if(T.far[i]) printf(" %d:%llu",i,T.far[i]); printf("\n"); fflush(stdout); }
        if(k<KT){ FILE*f=fopen((pre+".s"+std::to_string(k)).c_str(),"w"); size_t c=0; for(auto&b:S[k]){ prB(f,b,0); if(++c>300000) break; } fclose(f);} }
    fclose(fs);
}
