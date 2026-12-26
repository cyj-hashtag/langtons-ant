// regular-chain scoring: transitions between wall runs whose exact turn word occurs in a proved spiral
#pragma once
#include "core.h"
#include "lib.h"
#include "libset.h"
// ring of turns: bit i of time t stored in chunk words of 32 (oldest = msb)
struct Ring{ u32 w[128]; };        // 4096 turns
static FI int tb(const Ring&r,int i){ return (r.w[(i>>5)&127]>>(31-(i&31)))&1; }
struct RV{ int s,e,dir;            // current/last run, exact start, last matched end (exact end computed when the next begins)
           int creg,cbest,cT0,bT0,bT1; int wall,nr; int cval,cvb; int lastIrr; int cn,cA,cB; bool lreg; int cc,ccb,ccT; int pf,pt; int cl,clb; };
static FI void rvInit(RV&v){ v.s=v.e=-100000; v.dir=-1; v.creg=0; v.cbest=0; v.cT0=0; v.bT0=v.bT1=0; v.wall=0; v.nr=0; v.cval=v.cvb=0; v.lastIrr=0; v.cn=v.cA=v.cB=0; v.lreg=false; v.cc=v.ccb=v.ccT=0; v.pf=0; v.pt=-100000; v.cl=v.clb=0; }
// event: V window [t-32,t) matched, all turns < tmaxAvail are in ring
// spiral-like wall phases: walls are left at 5,6,15 and entered at 2,8,17,18,24,27,29 (chaotic walls enter at 19)
constexpr u32 PH_L=(1u<<5)|(1u<<6)|(1u<<15), PH_E=(1u<<2)|(1u<<8)|(1u<<17)|(1u<<18)|(1u<<24)|(1u<<27)|(1u<<29);
static NI void rvEvent(RV&v,const Ring&r,int t,int dir,int avail,int ph){
    if(dir==v.dir && t-v.e<=6){ v.wall+=t-v.e; v.e=t; v.pf=ph; v.pt=t; if(v.creg==v.cbest) v.bT1=t; return; }
    int s=t-32; while(s>0 && t-s<2000 && tb(r,s-1)==tb(r,s+31)) s--;
    int gap=s-v.e;
    bool reg=false,sreg=false; int turn=(dir-v.dir)&3;
    if(v.dir>=0 && gap<460){ int e=v.e; while(e<avail && tb(r,e)==tb(r,e-32)) e++; 
        u64 h=1469598103934665603ull; for(int i=e;i<s;i++) h=(h^(tb(r,i)?2:1))*1099511628211ull;
        reg=LS.has(h,turn); sreg=reg;
        if(!reg&&(turn==3||turn==0)&&s>=e){ int fe=(v.pf+(e-v.pt))&31,fs=(ph-(t-32-s))&31; if(((PH_L>>fe)&1)&&((PH_E>>fs)&1)) reg=true; else if(turn==3&&fe==22&&fs==29) reg=true; } }
    v.nr++; v.wall+=t-s;
    if(!sreg) v.cl=0; else if(turn==3){ v.cl++; if(v.cl>v.clb) v.clb=v.cl; }
    if(!reg) v.cc=0; else if(turn==3){ v.cc++; if(v.cc>v.ccb){ v.ccb=v.cc; v.ccT=t; } }
    v.lreg=reg; if(reg&&turn==3){ if(!v.cn) v.cA=t; v.cB=t; v.cn++; }
    if(reg) v.creg++; else { v.creg=0; v.cT0=s; }
    if(v.dir>=0 && gap<460 && (turn==0||turn==3)) { v.cval++; } else v.cval=1;
    if(v.cval>v.cvb) v.cvb=v.cval;
    v.s=s; v.e=t; v.dir=dir; v.pf=ph; v.pt=t;
    if(v.creg>v.cbest||(v.creg==v.cbest&&v.creg==0)){ v.cbest=v.creg; v.bT0=v.cT0; v.bT1=t; }
}
struct alignas(64) RNode{ u8 g[4096]; Ring r; u64 D,hist; u32 p; int t,x,y; RV v; };
static void rnInit(RNode&n){ memset(n.g,16,4096); memset(&n.r,0x55,sizeof n.r); n.D=DN; n.hist=0x5555555555555555ull; n.p=P0; n.t=n.x=n.y=0; rvInit(n.v); }
static FI void rnStep(RNode&n){
    u8 c=n.g[n.p]; n.g[n.p]=(u8)((c^32)|128); n.D=ror64(n.D,c&63); n.hist=n.hist*2+((c>>5)&1); n.p=(n.p+(u32)n.D)&GM;
    { int i=n.t; u32&w=n.r.w[(i>>5)&127]; u32 b=1u<<(31-(i&31)); if(c&32) w|=b; else w&=~b; }
    n.t++; int16_t d=(int16_t)n.D; if(d==64)n.y++; else if(d==-64)n.y--; else n.x+=d;
    if((n.t&3)==0){ u32 w=(u32)n.hist; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) rvEvent(n.v,n.r,n.t,(headOf(n.D)+HO[i])&3,n.t,HP[i]); }
}
static FI void rnCopy(RNode&d,const RNode&s){ const __m512i*a=(const __m512i*)&s; __m512i*b=(__m512i*)&d; for(size_t i=0;i<sizeof(RNode)/64;i++) _mm512_store_si512(b+i,_mm512_load_si512(a+i)); }
// ---- lanes ----
constexpr int L=3;
struct Lanes{ alignas(64) u8 g[L][4096]; Ring r[L]; u64 D[L],h[L]; u32 p[L]; int t[L],tl[L]; RV v[L]; bool on[L]; int ne[L]; struct E{int t;u8 d;} e[L][8]; };
static FI void ldLane(Lanes&q,int i,const RNode&n,int tsq){ // n.t must be multiple of 32
    const __m512i m=_mm512_set1_epi8(0x3f);
    for(int a=0;a<4096;a+=64) _mm512_store_si512((void*)(q.g[i]+a),_mm512_and_si512(m,_mm512_load_si512((const void*)(n.g+a))));
    memcpy(&q.r[i],&n.r,sizeof(Ring)); q.D[i]=n.D; q.h[i]=n.hist; q.p[i]=n.p; q.t[i]=n.t; q.tl[i]=tsq; q.v[i]=n.v; q.on[i]=true; q.ne[i]=0;
}
static FI void run32(Lanes&q){
    u64 D0=q.D[0],D1=q.D[1],D2=q.D[2],h0=q.h[0],h1=q.h[1],h2=q.h[2]; u32 p0=q.p[0],p1=q.p[1],p2=q.p[2]; u8*g=q.g[0];
#define ST(j) { u32 c=g[j*4096+p##j]; g[j*4096+p##j]=(u8)(c^32); D##j=ror64(D##j,c); h##j=h##j*2+(c>>5); p##j=(p##j+(u32)D##j)&GM; }
#define CK(j) { u32 w=(u32)h##j; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) { auto&x=q.e[j][q.ne[j]++]; x.t=q.t[j]+s; x.d=(u8)((headOf(D##j)+HO[i])&3); } }
    for(int s=4;s<=32;s+=4){ ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) ST(0)ST(1)ST(2) CK(0)CK(1)CK(2) }
#undef ST
#undef CK
    q.D[0]=D0;q.D[1]=D1;q.D[2]=D2;q.h[0]=h0;q.h[1]=h1;q.h[2]=h2;q.p[0]=p0;q.p[1]=p1;q.p[2]=p2;
    for(int j=0;j<L;j++){ q.r[j].w[(q.t[j]>>5)&127]=(u32)q.h[j]; q.t[j]+=32; if(q.ne[j]){ for(int k=0;k<q.ne[j];k++) rvEvent(q.v[j],q.r[j],q.e[j][k].t,q.e[j][k].d,q.t[j],0); q.ne[j]=0; } }
}
static void idleLane(Lanes&q,int i){ memset(q.g[i],16,4096); q.p[i]=P0; q.D[i]=DN; q.h[i]=0x5555555555555555ull; q.t[i]=0; q.on[i]=false; q.ne[i]=0; rvInit(q.v[i]); }
struct Res{ int k,cbest,bT0,bT1,cvb,wall,nr,t; int8_t xy[12][2]; };
static void prRes(FILE*f,const Res&r){ fprintf(f,"%d %d %d %d %d %d %d %d",r.cbest,r.bT0,r.bT1,r.cvb,r.wall,r.nr,r.t,r.k); for(int a=0;a<r.k;a++) fprintf(f," %d,%d",r.xy[a][0],r.xy[a][1]); fputc('\n',f); }
