// late: big-grid (1024x1024) search. For every input board, try every single extra square first met after the first regular corner, over the whole life of the walk.
// late in out threads GF GA GR TE minCornersOut seconds [minT]   ; prints boards alive at TE
#include "reg.h"
constexpr int BS=1024;
struct Big{ u8*g; Ring r; u64 D,hist; u32 p; int t; RV v; std::vector<u32> log; };
static const u64 DB=(u64)BS|((u64)1<<16)|((u64)(uint16_t)-BS<<32)|((u64)(uint16_t)-1<<48);
static FI bool edge(u32 p){ u32 x=p&(BS-1),y=p/BS; return x<40||y<40||x>BS-40||y>BS-40; }
static FI int hb(u64 D){ int16_t d=(int16_t)D; return d==BS?0:d==1?1:d==-BS?2:3; }
static FI void bstep(Big&b,bool lg){ u8 c=b.g[b.p]; b.g[b.p]=c^32; if(lg) b.log.push_back(b.p); b.D=ror64(b.D,c&63); b.hist=b.hist*2+((c>>5)&1); b.p=(u32)((int)b.p+(int16_t)b.D);
    { int i=b.t; u32&w=b.r.w[(i>>5)&127]; u32 m=1u<<(31-(i&31)); if(c&32) w|=m; else w&=~m; } b.t++;
    if((b.t&3)==0){ u32 w=(u32)b.hist; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) rvEvent(b.v,b.r,b.t,(hb(b.D)+HO[i])&3,b.t,HP[i]); } }
struct Bd{ int k; int xy[12][2]; };
int main(int ac,char**av){
    FILE*fi=fopen(av[1],"r"),*fo=fopen(av[2],"w"); int nt=atoi(av[3]),GF=atoi(av[4]),GA=atoi(av[5]),GR=atoi(av[6]),TE=atoi(av[7]),MC=atoi(av[8]); double tl=atof(av[9]); int minT=ac>10?atoi(av[10]):0;
    std::vector<Bd> P; { char b[1024]; while(fgets(b,1024,fi)){ Bd z; z.k=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')&&z.k<12){ sscanf(p,"%d,%d",&z.xy[z.k][0],&z.xy[z.k][1]); z.k++; } if(z.k) P.push_back(z);} }
    std::atomic<size_t> nx{0}; std::mutex mu; std::atomic<bool> stop{false}; auto t0=std::chrono::steady_clock::now(); u64 kids=0,steps=0,alive=0,kept=0; std::vector<std::thread> th;
    for(int w=0;w<nt;w++) th.emplace_back([&]{ Big b; b.g=(u8*)_mm_malloc(BS*BS,64); memset(b.g,16,BS*BS); std::vector<u8> vis(BS*BS,0); std::vector<u32> vl; u64 kk=0,ss=0,al=0,kp=0; std::string out;
        for(;;){ size_t id=nx++; if(id>=P.size()||stop) break; if(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>tl){stop=true;break;} const Bd&z=P[id];
            const u32 O=(BS/2)*BS+BS/2; std::vector<u32> cells; for(int a=0;a<z.k;a++){ u32 c=O+z.xy[a][1]*BS+z.xy[a][0]; b.g[c]=48; cells.push_back(c); }
            b.p=O; b.D=DB; b.hist=0x5555555555555555ull; b.t=0; memset(&b.r,0x55,sizeof b.r); rvInit(b.v); b.log.clear(); vl.clear(); int left=z.k,tl2=0; bool alb=false;
            for(;;){ // base walk
                bool fv=!vis[b.p];
                if(fv){ vis[b.p]=1; vl.push_back(b.p); if(b.g[b.p]==48){ left--; tl2=b.t; b.v.cn=0; b.v.cA=0; }
                    else if(left==0&&b.v.cn>0&&b.t>=minT){ // branch
                        u32 p=b.p; u64 D=b.D,H=b.hist; int t=b.t; RV v=b.v; Ring r=b.r; size_t L0=b.log.size(); b.g[p]=48; int ts=t; b.v.cn=0; b.v.ccb=0; kk++;
                        for(;;){ bstep(b,true); if((b.t&31)==0){ bool wl=b.v.e>ts; int gp=wl?b.t-b.v.e:b.t-ts; if(gp>(wl?(b.v.lreg?GR:GA):GF)||b.t>TE||edge(b.p)) break; } }
                        ss+=b.t-ts; bool lv=b.t>TE; if(lv) al++;
                        if(lv||b.v.ccb>=MC){ kp++; char q[400]; int n=sprintf(q,"%d %d %d %d %d %d",b.v.ccb,b.v.cn,b.v.cA,b.v.cB,b.t,z.k+1); for(int a=0;a<z.k;a++) n+=sprintf(q+n," %d,%d",z.xy[a][0],z.xy[a][1]); int X=(int)(p&(BS-1))-BS/2,Y=(int)(p/BS)-BS/2; n+=sprintf(q+n," %d,%d\n",X,Y); out+=q;
                            if(lv){ std::lock_guard<std::mutex> l(mu); printf("ALIVE@%d %s",TE,q); fflush(stdout);} }
                        for(size_t i=b.log.size();i>L0;i--) b.g[b.log[i-1]]^=32; b.log.resize(L0); b.g[p]=16; b.p=p;b.D=D;b.hist=H;b.t=t;b.v=v;b.r=r; } }
                bstep(b,true);
                if((b.t&31)==0){ if(edge(b.p)) break; if(left==0){ bool wl=b.v.e>tl2; int gp=wl?b.t-b.v.e:b.t-tl2; if(gp>(wl?(b.v.lreg?GR:GA)+600:1500)) break; if(b.t>TE){alb=true;break;} } else if(b.t>30000) break; } }
            if(alb){ std::lock_guard<std::mutex> l(mu); printf("BASE ALIVE@%d k=%d",TE,z.k); for(int a=0;a<z.k;a++) printf(" %d,%d",z.xy[a][0],z.xy[a][1]); printf("\n"); fflush(stdout); }
            for(u32 c:b.log) b.g[c]=16; for(u32 c:cells) b.g[c]=16; for(u32 c:vl) vis[c]=0;
            if(out.size()>100000){ std::lock_guard<std::mutex> l(mu); fputs(out.c_str(),fo); out.clear(); } }
        std::lock_guard<std::mutex> l(mu); fputs(out.c_str(),fo); kids+=kk; steps+=ss; alive+=al; kept+=kp; });
    for(auto&x:th) x.join(); double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); fclose(fo);
    printf("parents %zu/%zu children %.4g steps %.3g kept %llu alive %llu  %.1fs %.3g st/s\n",std::min((size_t)nx,P.size()),P.size(),(double)kids,(double)steps,kept,alive,e,steps/e);
}
