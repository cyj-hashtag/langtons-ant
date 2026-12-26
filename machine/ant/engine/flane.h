// lanes and tree nodes on top of the block engine
#pragma once
#include "fast.h"
#include "reg.h"
#include <array>
constexpr int NL=4;
static u8 PY3[96],PYB[96]; static u16 PYR[96]; static const bool _pi=[]{ for(int i=0;i<96;i++){PY3[i]=(u8)(i%3);PYB[i]=(u8)(i%3*4);PYR[i]=(u16)(i/3*16);} return true; }();
struct alignas(64) FNode{ u16 g[512]; u64 vis[96]; Ring r; RV v; u64 hist; int t,x,y,px,py,h; };
static void fnInit(FNode&n){ memset(&n,0,sizeof n); memset(&n.r,0x55,sizeof n.r); rvInit(n.v); n.hist=0x5555555555555555ull; n.px=32; n.py=48; }
static FI void fnCopy(FNode&d,const FNode&s){ const __m512i*a=(const __m512i*)&s; __m512i*b=(__m512i*)&d; for(size_t i=0;i<sizeof(FNode)/64;i++) _mm512_store_si512(b+i,_mm512_load_si512(a+i)); }
static FI bool fnNew(const FNode&n){ return !((n.vis[n.py]>>n.px)&1); }
static FI void fnBlack(FNode&n){ n.g[PYR[n.py]+(n.px>>2)]|=(u16)(1u<<(PYB[n.py]+(n.px&3))); }
static void fnPut(FNode&n,int X,int Y){ int px=(X+32)&63,py=((Y+48)%96+96)%96; n.g[PYR[py]+(px>>2)]|=(u16)(1u<<(PYB[py]+(px&3))); }
static FI void fnStep(FNode&n){
    int b=PYR[n.py]+(n.px>>2),bt=PYB[n.py]+(n.px&3); int c=(n.g[b]>>bt)&1; n.g[b]^=(u16)(1u<<bt); n.vis[n.py]|=1ull<<n.px; n.h=(n.h+(c?3:1))&3; n.hist=n.hist*2+c;
    { int i=n.t; u32&w=n.r.w[(i>>5)&127]; u32 m=1u<<(31-(i&31)); if(c) w|=m; else w&=~m; }
    n.t++; switch(n.h){case 0:n.y++;if(++n.py==96)n.py=0;break;case 1:n.x++;n.px=(n.px+1)&63;break;case 2:n.y--;if(--n.py<0)n.py=95;break;default:n.x--;n.px=(n.px-1)&63;}
    if((n.t&3)==0){ u32 w=(u32)n.hist; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) rvEvent(n.v,n.r,n.t,(n.h+HO[i])&3,n.t,HP[i]); }
}
struct alignas(64) FL{ u16 G[NL][512]; Ring r[NL]; RV v[NL]; u64 W[NL],H[NL]; int tl[NL],dead[NL],ts[NL]; bool on[NL]; int nlog[NL]; u64 lh[NL][64]; int lt[NL][64]; };
static FI void flIdle(FL&q,int i){ memset(q.G[i],0,1024); q.W[i]=(16*16+8)|(5<<12); q.H[i]=0x5555555555555555ull; q.dead[i]=1<<30; q.on[i]=false; q.nlog[i]=0; q.ts[i]=0; }
static FI void flLoad(FL&q,int i,const FNode&n,int GF){ // n stands on a new cell which becomes black
    for(int a=0;a<16;a++) _mm512_store_si512((__m512i*)q.G[i]+a,_mm512_load_si512((const __m512i*)n.g+a)); for(int a=0;a<8;a++) _mm512_storeu_si512((__m512i*)&q.r[i]+a,_mm512_loadu_si512((const __m512i*)&n.r+a));
    int b=PYR[n.py]+(n.px>>2),cell=PYB[n.py]+(n.px&3); q.G[i][b]|=(u16)(1u<<cell); q.W[i]=(u64)b|((u64)(n.h*16+cell)<<12)|((u64)n.t<<32); q.H[i]=n.hist; q.v[i]=n.v; q.v[i].cn=0; q.v[i].cA=q.v[i].cB=0; q.v[i].ccb=0; q.v[i].clb=0; /* cc carries over: a chain may continue across the new square */ q.tl[i]=n.t; q.ts[i]=n.t; q.dead[i]=n.t+GF; q.on[i]=true; q.nlog[i]=0; }
static FI void ringApp(Ring&r,int t0,int t1,u64 h){ int n=t1-t0; if(n<=0) return; int k=(t0>>5)&127,a=t0&31; u64 m=(n>=64?~0ull:((1ull<<n)-1)); u64 val=(h&m)<<(64-a-n),mk=m<<(64-a-n); r.w[k]=(r.w[k]&~(u32)(mk>>32))|(u32)(val>>32); if(a+n>32){ int k2=(k+1)&127; r.w[k2]=(r.w[k2]&~(u32)mk)|(u32)val; } }
static NI void flSync(FL&q,int i){ int t0=q.ts[i]; for(int a=0;a<q.nlog[i];a++){ ringApp(q.r[i],t0,q.lt[i][a],q.lh[i][a]); t0=q.lt[i][a]; } q.ts[i]=t0; q.nlog[i]=0; }
static const __m512i OFFS=_mm512_setr_epi64(0,4,8,12,16,20,24,28); static const __m512i HMV=_mm512_set1_epi64(HM);
static int gGA=345,gGR=950;
static NI void flEvents(FL&q,int i,unsigned m,int tc){ flSync(q,i); u64 h=q.H[i]; int hd=(int)((q.W[i]>>16)&3); RV&v=q.v[i];
    for(int j=7;j>=0;j--) if((m>>(2*j))&1){ int o=4*j,te=tc-o; if(te<=v.e||te<=q.tl[i]) continue; int nl=(int)_mm_popcnt_u64(h&((1ull<<o)-1)); int hh=(hd-o+2*nl)&3; u32 w=(u32)(h>>o); u32 s=(w*HM)>>(32-HB); rvEvent(v,q.r[i],te,(hh+HO[s])&3,tc,HP[s]); }
    if(v.e>q.tl[i]) q.dead[i]=v.e+(v.lreg?gGR:gGA); }
// run until at least one active lane is past its deadline (or TE); returns bitmask of such lanes
static NI u32 flRun(FL&q,int TE){
    const u64*T=TB.T; u16*G=q.G[0]; const __m512i T0=_mm512_load_si512(HT),T1=_mm512_load_si512(HT+16);
    for(;;){ u64 w0=q.W[0],w1=q.W[1],w2=q.W[2],w3=q.W[3],h0=q.H[0],h1=q.H[1],h2=q.H[2],h3=q.H[3];
        for(int k=0;k<4;k++){ LOOK(0) LOOK(1) LOOK(2) LOOK(3) }
        q.W[0]=w0;q.W[1]=w1;q.W[2]=w2;q.W[3]=w3;q.H[0]=h0;q.H[1]=h1;q.H[2]=h2;q.H[3]=h3; u32 done=0;
        for(int i=0;i<NL;i++){ int tc=(int)((q.W[i]>>32)&0xFFFF); int nl=q.nlog[i]; q.lh[i][nl]=q.H[i]; q.lt[i][nl]=tc; q.nlog[i]=nl+1;
            __m512i x=_mm512_srlv_epi64(_mm512_set1_epi64(q.H[i]),OFFS); __m512i id=_mm512_srli_epi32(_mm512_mullo_epi32(x,HMV),27); __m512i y=_mm512_permutex2var_epi32(T0,id,T1); unsigned m=_mm512_mask_cmpeq_epi32_mask(0x5555,x,y);
            if(m&&q.on[i]) flEvents(q,i,m,tc); else if(nl>=62) flSync(q,i);
            if(tc>q.dead[i]||(tc>TE&&q.on[i])) done|=1u<<i; }
        for(int i=0;i<NL;i++) if(!q.on[i]&&((q.W[i]>>32)&0xFFFF)>60000){ done&=~(1u<<i); flIdle(q,i);} else if(!q.on[i]) done&=~(1u<<i);
        if(done) return done; }
}
