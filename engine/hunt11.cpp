// hunt: enumerate K-square nuclei (all squares met by TM), then grow by clusters to exactly KT squares.
// hunt K TM KT W1 S2 S3 S4 TE threads seconds prefix [mod rem] [q3 q4]
#include "flane.h"
#include "tmpl.h"
#include <array>
struct Bd{ int8_t k,nr,cb; int16_t tA,tB; int8_t xy[10][2]; };
static int K=5,TM=1200,KT=8,W1=1000,SP[5]={0,0,200,100,100},TE=9000,GFN=640,GF=460,GFL=256; static double Q3=2,Q4=30;
static std::mutex mu; static FILE*fs,*f7,*fn,*fa,*f8; static std::atomic<bool> gStop{false};
struct Stats{ u64 en=0,nuc=0,bd=0,st=0,surv=0,c7[12]={0},c8[12]={0},m3=0,m4=0; };
static void prB(FILE*f,const Bd&b,int t){ fprintf(f,"%d %d %d %d %d %d",b.cb,b.nr,b.tA,b.tB,t,b.k); for(int a=0;a<b.k;a++) fprintf(f," %d,%d",b.xy[a][0],b.xy[a][1]); fputc('\n',f); }
static int MINL=getenv("MINL")?atoi(getenv("MINL")):0;
struct Gen{ FNode*st; int depth,base,K,lo,hi,span; int8_t xy[12][2]; int ts[12]; int GFx; bool flat=false;
    FI bool adv(int i){ FNode&n=st[i]; int lim=(i==base||flat)?hi:std::min(hi+span,ts[base]+span); for(;;){ if(n.t>lim) return false; if(n.t>=((flat&&i==K-1)?MINL:lo)&&fnNew(n)) return true; fnStep(n); } }
    bool next(FL&q,int ln,Bd*rr){ while(depth>=base){ if(adv(depth)){ FNode&n=st[depth]; xy[depth][0]=(int8_t)n.x; xy[depth][1]=(int8_t)n.y;
                if(depth==K-1){ flLoad(q,ln,n,GFx); rr[ln].k=(int8_t)K; memcpy(rr[ln].xy,xy,20); fnStep(n); return true; }
                ts[depth]=n.t; fnCopy(st[depth+1],n); fnBlack(st[depth+1]); fnStep(n); fnStep(st[depth+1]); depth++; } else depth--; } return false; }
};

static FILE*fg;
struct Ex{ int K0x=5; std::vector<TS*> pool; int k; int8_t xy[12][2]; Matcher M; std::vector<std::vector<Match>> ms; std::vector<Bd> found; u64 nodes=0,surv=0,c4[12]={0};
    Ex(){ for(int i=0;i<40;i++) pool.push_back((TS*)_mm_malloc(sizeof(TS),64)); ms.resize(40); }
    void out(FILE*f,const TS&n){ fprintf(f,"%d %d %d %d %d %d",n.v.ccb,n.v.cn,n.v.cA,n.v.cB,n.t,k); for(int a=0;a<k;a++) fprintf(f," %d,%d",xy[a][0],xy[a][1]); fputc('\n',f); fflush(f); }
    void explore(int d,int tl){ TS&n=*pool[d]; nodes++; int bud=KT-k;
        for(;;){ if(n.run>=0&&bud>0&&n.t>tl&&d<38){ int r=TROOT[n.run]; if(r>=0){ M.go(n,bud); if(!M.out.empty()){ ms[d]=M.out; for(auto&m:ms[d]){ TS&c=*pool[d+1]; memcpy(&c,&n,sizeof(TS)); int k0=k; for(int i=0;i<m.cost;i++){ tsPut(c,m.dx[i],m.dy[i]); xy[k0+i][0]=m.dx[i]; xy[k0+i][1]=m.dy[i]; } k=k0+m.cost; int t1=n.t+m.len; while(c.t<t1) tsStep(c); explore(d+1,t1-1); k=k0; if(gStop) return; } } } }
            tsStep(n); int ref=n.v.e>tl?n.v.e:tl; if(n.t-ref>(n.v.lreg?gGR:gGA)) break; if(n.t>TE){ surv++; if(n.v.ccb>=4){ std::lock_guard<std::mutex> l(mu); out(fs,n);} break; } }
        if(d>0&&k<KT&&n.v.ccb>=1+(k-K0x)&&n.v.ccb<4&&found.size()<4000){ Bd b; memset(&b,0,sizeof b); b.k=(int8_t)k; b.nr=(int8_t)std::min(n.v.cn,120); b.cb=(int8_t)n.v.ccb; b.tA=(int16_t)n.v.cA; b.tB=(int16_t)n.v.cB; memcpy(b.xy,xy,2*k); found.push_back(b);} if(n.v.ccb>=4&&d>0){ c4[k]++; if(n.v.ccb>=7) { std::lock_guard<std::mutex> l(mu); out(fg,n); } if(k<KT&&found.size()<4000){ Bd b; memset(&b,0,sizeof b); b.k=(int8_t)k; b.nr=(int8_t)std::min(n.v.cn,120); b.cb=(int8_t)std::min(n.v.ccb,120); b.tA=(int16_t)n.v.cA; b.tB=(int16_t)n.v.cB; memcpy(b.xy,xy,2*k); found.push_back(b);} } }
    void run(const Bd&p){ found.clear(); k=p.k; memcpy(xy,p.xy,2*k); TS&n=*pool[0]; tsInit(n); for(int a=0;a<k;a++) tsPut(n,xy[a][0],xy[a][1]); while(n.t<p.tA-3) tsStep(n); explore(0,n.t); } };
struct Worker{ Ex X; Stats S; FNode*pool; FL*lanes; 
    Worker(){ pool=(FNode*)_mm_malloc(sizeof(FNode)*64,64); lanes=(FL*)_mm_malloc(sizeof(FL)*6,64); memset(lanes,0,sizeof(FL)*6); }
    template<class F> void sweep(Gen&g,FL&q,F onDone){ Bd rr[NL]; int act=0; for(int i=0;i<NL;i++) if(g.next(q,i,rr)) act++; else flIdle(q,i);
        while(act){ u32 d=flRun(q,TE); for(int i=0;i<NL;i++) if((d>>i)&1){ int tc=(int)((q.W[i]>>32)&0xFFFF); RV&v=q.v[i]; S.bd++; S.st+=tc-q.tl[i]; Bd&r=rr[i]; r.nr=(int8_t)std::min(v.cn,120); r.cb=(int8_t)std::min(v.ccb,120); r.tA=(int16_t)v.cA; r.tB=(int16_t)v.cB; onDone(r,tc); if(!g.next(q,i,rr)){ flIdle(q,i); act--; } } } }
    // grow board p (k squares) ; lvl = recursion level for buffers
    int K0=5; void grow(const Bd&p,int lvl){ if(lvl==0) K0=p.k; double best1=0; int k=p.k,left=KT-k; if(left<=0||gStop) return; X.K0x=K0; X.run(p); std::vector<Bd> kids0; for(auto&b:X.found) kids0.push_back(b); FNode*st=pool+lvl*12; FNode&root=st[0]; // st[k..] used
        FNode&n=st[k]; (void)root; fnInit(n); for(int a=0;a<k;a++) fnPut(n,p.xy[a][0],p.xy[a][1]); int lo=p.tA-3; while(n.t<lo) fnStep(n); static thread_local FNode*sv=nullptr; if(!sv) sv=(FNode*)_mm_malloc(sizeof(FNode)*8,64); fnCopy(sv[lvl],n);
        std::vector<Bd> kids=kids0; double q2=0,qn=0; Gen g; g.st=st; memcpy(g.xy,p.xy,20);
        static const bool skip=getenv("TSKIP")!=nullptr; for(int m=1;m<=4&&m<=left;m++){ if(skip&&lvl==0) break; if(m>=2&&SP[m]<=0) continue; bool fin=(k+m==KT);
            if(m==2&&left>=2&&best1<2&&k==K0) break; if(m==2&&best1<p.cb) break; if(m==3&&q2<Q3) break; if(m==4&&q2<Q4) break; if(m==3)S.m3++; if(m==4)S.m4++;
            fnCopy(st[k],sv[lvl]); g.base=g.depth=k; g.K=k+m; g.lo=lo; g.hi=p.tB+W1; g.span=SP[m]; g.GFx=fin?GFL:GF;
            sweep(g,lanes[lvl],[&](Bd&r,int tc){ if(tc>TE){ S.surv++; if(r.cb>=4){ std::lock_guard<std::mutex> l(mu); prB(fs,r,tc); fflush(fs);} } if(r.k==KT&&r.cb>=6){ std::lock_guard<std::mutex> l(mu); prB(f8,r,tc); }
                if(fin) S.c8[std::min<int>(r.cb,11)]++; else if(r.nr>0){ if(r.k==KT-1) S.c7[std::min<int>(r.cb,11)]++; if(r.cb>=1+(r.k-K0)) kids.push_back(r); if(r.k==KT-1&&r.cb>=5){ std::lock_guard<std::mutex> l(mu); prB(f7,r,tc);} }
                if(m==1&&r.cb>best1) best1=r.cb; if(r.cb>=2) q2+= r.cb>=5?100: r.cb==4?30: r.cb==3?6:1; if(r.nr>=1) qn++; });
        }
        if(lvl==0&&q2>=Q3){ std::lock_guard<std::mutex> l(mu); fprintf(fn,"%.0f %.0f ",q2,qn); prB(fn,p,0); }
        for(auto&c:kids) if(lvl<4) grow(c,lvl+1); }
};
int main(int ac,char**av){ K=atoi(av[1]);TM=atoi(av[2]);KT=atoi(av[3]);W1=atoi(av[4]);SP[2]=atoi(av[5]);SP[3]=atoi(av[6]);SP[4]=atoi(av[7]);TE=atoi(av[8]); int nt=atoi(av[9]); double tl=atof(av[10]); std::string pre=av[11]; int md=ac>12?atoi(av[12]):1,rm=ac>13?atoi(av[13]):0; if(ac>14)Q3=atof(av[14]); if(ac>15)Q4=atof(av[15]);
    fs=fopen((pre+".surv").c_str(),"a"); f8=fopen((pre+".k8").c_str(),"a"); fg=fopen((pre+".good").c_str(),"a"); loadTemplates(getenv("TMPL")?getenv("TMPL"):"engine/templates.txt",1000,1); f7=fopen((pre+".k7").c_str(),"a"); fn=fopen((pre+".nuc").c_str(),"a"); fa=K>0?fopen((pre+".all").c_str(),"a"):nullptr;
    struct Task{int t1,t2;}; std::vector<Task> tasks; std::vector<Bd> seeds; const char*hp=getenv("HPRE"); FILE*fst=nullptr;
    if(hp){ FILE*fi=fopen(hp,"r"); char b[1024]; while(fgets(b,1024,fi)){ Bd z; memset(&z,0,sizeof z); int kk=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')&&kk<9){ int x,y; sscanf(p,"%d,%d",&x,&y); z.xy[kk][0]=(int8_t)x;z.xy[kk][1]=(int8_t)y;kk++; } if(kk&&kk<K){ z.k=(int8_t)kk; seeds.push_back(z);} } fclose(fi); fst=fopen((pre+".stat").c_str(),"a"); }
    if(K<=0){ // seeds from file given as prefix.in
        FILE*fi=fopen((pre+".in").c_str(),"r"); char b[1024]; while(fgets(b,1024,fi)){ Bd z; memset(&z,0,sizeof z); int kk=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')&&kk<9){ int x,y; sscanf(p,"%d,%d",&x,&y); z.xy[kk][0]=(int8_t)x;z.xy[kk][1]=(int8_t)y;kk++; } if(!kk||kk>=KT) continue; z.k=(int8_t)kk; FNode*n=(FNode*)_mm_malloc(sizeof(FNode),64); fnInit(*n); for(int a=0;a<kk;a++) fnPut(*n,z.xy[a][0],z.xy[a][1]);
            int left=kk,tlast=0; while(left&&n->t<20000){ bool nw=fnNew(*n)&&((n->g[PYR[n->py]+(n->px>>2)]>>(PYB[n->py]+(n->px&3)))&1); fnStep(*n); if(nw){left--;tlast=n->t;} } n->v.cn=0; while(n->t<20000){ fnStep(*n); int ref=n->v.e>tlast?n->v.e:tlast; int g=n->v.e>tlast?(n->v.lreg?gGR:gGA):1700; if(n->t-ref>g) break; } if(n->v.cn>0){ z.nr=(int8_t)n->v.cn; z.tA=(int16_t)n->v.cA; z.tB=(int16_t)n->v.cB; seeds.push_back(z);} _mm_free(n); } printf("seeds %zu\n",seeds.size()); }
    else { FNode*v=(FNode*)_mm_malloc(sizeof(FNode)*2,64); fnInit(v[0]); while(v[0].t<=TM){ if(fnNew(v[0])){ int t1=v[0].t; fnCopy(v[1],v[0]); fnBlack(v[1]); fnStep(v[1]); while(v[1].t<=TM){ if(fnNew(v[1])) tasks.push_back({t1,v[1].t}); fnStep(v[1]); } } fnStep(v[0]); }
        u64 s=88172645463325252ull; for(size_t i=tasks.size();i>1;i--){ s^=s<<13;s^=s>>7;s^=s<<17; std::swap(tasks[i-1],tasks[s%i]); } }
    size_t NT=(K<=0||hp)?seeds.size():tasks.size(); std::atomic<size_t> nx{(size_t)rm}; auto t0=std::chrono::steady_clock::now(); std::atomic<bool> stop{false}; std::vector<Worker*> W(nt); std::vector<std::thread> th; std::atomic<size_t> dn{0};
    auto el=[&]{ return std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); };
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ W[w]=new Worker; Worker&k=*W[w]; std::vector<Bd> nu; FNode*st=(FNode*)_mm_malloc(sizeof(FNode)*12,64); FL*q=(FL*)_mm_malloc(sizeof(FL),64); memset(q,0,sizeof(FL));
        for(;;){ size_t id=nx.fetch_add(md); if(id>=NT||stop) break; if(el()>tl){stop=true;gStop=true;break;}
            if(K<=0){ k.S.nuc++; k.grow(seeds[id],0); dn++; continue; }
            u64 s70[3]={k.S.c7[3]+k.S.c7[4]+k.S.c7[5],k.S.c8[3],k.S.c8[4]+k.S.c8[5]+k.S.c8[6]+k.S.c8[7]+k.S.c8[8]+k.S.c8[9]+k.S.c8[10]+k.S.c8[11]}; Gen g; g.st=st; g.GFx=GFN; g.lo=0; g.hi=TM; g.span=0; g.flat=true; g.K=K;
            if(hp){ const Bd&z=seeds[id]; FNode&n=st[z.k]; fnInit(n); for(int a=0;a<z.k;a++){ fnPut(n,z.xy[a][0],z.xy[a][1]); g.xy[a][0]=z.xy[a][0]; g.xy[a][1]=z.xy[a][1]; } int left=z.k; while(left&&n.t<TM){ bool nw=fnNew(n)&&((n.g[PYR[n.py]+(n.px>>2)]>>(PYB[n.py]+(n.px&3)))&1); fnStep(n); if(nw) left--; } if(left){dn++;continue;} g.base=g.depth=z.k; } else {
            fnInit(st[0]); FNode&a=st[0]; while(a.t<tasks[id].t1) fnStep(a); g.xy[0][0]=(int8_t)a.x;g.xy[0][1]=(int8_t)a.y;g.ts[0]=a.t; fnCopy(st[1],a); fnBlack(st[1]); fnStep(st[1]); FNode&b=st[1]; while(b.t<tasks[id].t2) fnStep(b); g.xy[1][0]=(int8_t)b.x;g.xy[1][1]=(int8_t)b.y;g.ts[1]=b.t; fnCopy(st[2],b); fnBlack(st[2]); fnStep(st[2]); g.base=g.depth=2; }
            // all squares limited by TM
            nu.clear(); u64 b0=k.S.bd; k.sweep(g,*q,[&](Bd&r,int tc){ if(r.nr>0) nu.push_back(r); }); k.S.en+=k.S.bd-b0; k.S.nuc+=nu.size(); if(nu.size()){ std::lock_guard<std::mutex> l(mu); for(auto&z:nu) prB(fa,z,0); } for(auto&z:nu) k.grow(z,0); dn++; if(hp){ std::lock_guard<std::mutex> l(mu); u64 a=k.S.c7[3]+k.S.c7[4]+k.S.c7[5]-s70[0],b=k.S.c8[3]-s70[1],c=k.S.c8[4]+k.S.c8[5]+k.S.c8[6]+k.S.c8[7]+k.S.c8[8]+k.S.c8[9]+k.S.c8[10]+k.S.c8[11]-s70[2]; fprintf(fst,"%llu %llu %llu %zu",c,b,a,nu.size()); for(int j=0;j<seeds[id].k;j++) fprintf(fst," %d,%d",seeds[id].xy[j][0],seeds[id].xy[j][1]); fprintf(fst,"\n"); fflush(fst);}  if(w==0){ static double lp=0; double e=el(); if(e-lp>60){ lp=e; fflush(fn); fflush(f7); fflush(fa); printf("  %.0fs tasks %zu/%zu\n",e,(size_t)dn,NT); fflush(stdout);} } } });
    for(auto&x:th) x.join(); if(fa) fclose(fa); Stats T; for(auto*w:W){ auto&s=w->S; T.en+=s.en;T.nuc+=s.nuc;T.bd+=s.bd;T.st+=s.st;T.surv+=s.surv;T.m3+=s.m3;T.m4+=s.m4; for(int i=0;i<12;i++){T.c7[i]+=s.c7[i];T.c8[i]+=s.c8[i];} }
    double e=el(); printf("K=%d TM=%d KT=%d tasks done %zu of %zu | enumerated %.4g nuclei %llu (q3 %llu q4 %llu) boards %.4g steps %.4g (%.0f/bd) %.1fs %.3g st/s SURV %llu\n",K,TM,KT,(size_t)dn,NT,(double)T.en,T.nuc,T.m3,T.m4,(double)T.bd,(double)T.st,(double)T.st/(T.bd?T.bd:1),e,T.st/e,T.surv);
    { u64 nn=0,c[12]={0}; for(auto*w:W){ nn+=w->X.nodes; T.surv+=w->X.surv; for(int i=0;i<12;i++) c[i]+=w->X.c4[i]; } printf("  template walks %llu, boards with >=4 corners:",nn); for(int i=0;i<12;i++) if(c[i]) printf(" k%d:%llu",i,c[i]); printf("\n"); }
    printf("  consecutive corners at KT-1:"); for(int i=1;i<12;i++) printf(" %d:%llu",i,T.c7[i]); printf("\n  consecutive corners at KT  :"); for(int i=1;i<12;i++) printf(" %d:%llu",i,T.c8[i]); printf("\n"); }
