// strip2: strips from a list (LIB: up to 12 rows of 64-bit patterns each), otherwise as strip.cl. strip: a horizontal strip (solid line or any pattern of period 4, up to 3 rows) with two random ends; the ant starts next to it. The 64 rows follow the ant (rows far away are forgotten), 64 fixed columns.
// Kept: runs that still spend a good part of their time in regular motion after TE steps.
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
#define SHB(p) ((p)<32 ? ((acc>>(p))|(p1<<(32-(p)))) : (p)==32 ? p1 : ((p1>>((p)&31))|(p2<<(32-((p)&31)))))
#define RT(v,s) rotate((ulong)(v),(ulong)((s)&63))
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
__kernel void stripk(uint seed,uint seed2,int N,__global volatile int*hist,__global volatile int*nrec,__global int*rec,int RMAX,__constant ulong*LIB,int NLIB,int TE,int THR,__local ulong*G,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int st=0,id=0,T=0,ya=0,dead0=0; uint X1=0,n2=0,off=0,p1=0,p2=0; ulong fl=0;
    for(;;){
        if(st==0){ id=rs+atomic_inc(lc); if(id>=re) break; for(int i=0;i<64;i++) g[i]=0; uint z=mix(seed+(uint)id*0x9E3779B9u); int L=14+(int)(z&15u),x0=32-L/2; int li=(int)((z>>4)%(uint)NLIB),sh=(int)((z>>17)&7u); ulong lm=((((ulong)1)<<L)-1)<<x0; for(int r=0;r<12;r++) g[26+r]=RT(LIB[li*12+r],sh)&lm;
            for(int e=0;e<2;e++){ z=mix(z+(uint)e+1u); if((z&3u)==0u) continue; int a=1+(int)((z>>3)%9u),b=1+(int)((z>>8)%6u),dn=1+(int)((z>>12)%8u),up=1+(int)((z>>16)%12u),q=(int)((z>>21)&3u); uint m=(1u<<(a+b))-1u; int xs=e?x0+L-a:x0-b; for(int j=-dn;j<=up;j++){ z=mix(z+(uint)(j+20)); uint w=mix((uint)id*0x85ebca6bu+seed2+(uint)(j+20+64*e)*0x165667b1u),z1=z^w,r2=mix(z^0x5bd1e995u)^mix(w+7u),r3=mix(z+0x1234567u)^mix(w+13u); uint bits=q==0?(z1&r2&r3):q==1?(z1&r2):q==2?(z1&(r2|r3)):z1; g[32+j]^=((ulong)(bits&m))<<xs; } }
            z=mix(z+99u); X1=(uint)(x0+L/2-3+(int)(z&7u))-1u; ya=(22+(int)((z>>3)%19u))*8; n2=((z>>8)&1u)*2u; off=0; T=0; p1=0x5A5A1234u; p2=0x3C3C0FF0u; fl=0xFFFFFFFFFFFFFFFFul; st=1; }
        uint acc=0; bool out=false; for(int k=0;k<2;k++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=RT(g[i],32); X1=((X1+1u)^32u)-1u; off^=32u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7
            int yy=(ya>>3); for(int i=24;i<40;i++) g[(yy+i)&63]=0; int x=(int)((X1+1u)^off)&63; if(x<4||x>59) out=true; }
        T+=32; bool rg=(acc==SHB(20))|(acc==SHB(24))|(acc==SHB(30))|(acc==SHB(32))|(acc==SHB(44))|(acc==SHB(48)); fl=(fl<<1)|(rg?1ul:0ul); p2=p1; p1=acc;
        if(out||(T>=1536&&(int)popcount(fl&0xFFFFFFFFFFFFul)<THR)){ if(T<2048) dead0++; else atomic_inc(hist+min(T>>9,63)); st=0; }
        else if(T>=TE){ atomic_inc(hist+63); int w=atomic_inc(nrec); if(w<RMAX) rec[w]=id; st=0; }
    }
    atomic_add(hist,dead0); }
