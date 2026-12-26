// graze: random walks through the end states of the curtain. The ground ahead is blank; when the end breaks, the walk goes back to the start of that cycle and tries again with ONE extra black square somewhere ahead (up to RT tries).
// Kept: states that have gone on for NF cycles without any new square. Board 64x64, tip at x=6, window follows downwards.
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
#define RT64(v,s) rotate((ulong)(v),(ulong)((s)&63))
#define TIP 6
inline uint nxt(uint*s){ uint x=*s; x^=x<<13; x^=x>>17; x^=x<<5; *s=x; return x*0x9E3779B1u; }
__kernel void grz(uint seed,int POLLS,int L0,int NF,int RT,int TL,__global volatile uint*hist,__global volatile int*nrec,__global ulong*rec,int RMAX,__global ulong*SV,__global volatile uint*cnt,__local ulong*G){
    int l=(int)get_local_id(0),gid=(int)get_global_id(0); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; __global ulong*sv=SV+(size_t)gid*66; uint rs=(seed^((uint)gid*0x9E3779B9u))|1u; for(int i=0;i<8;i++) nxt(&rs); int st=0,T=0,Y=0,ya=0,nf=0,tries=0,cyc=0; uint X1=0,n2=0,off=0; uint cc=0,dd=0; bool dot=false;
    for(int it=0;it<POLLS;it++){
        if(st==0){ // new walk: plain tip or the end "##.#", a few squares ahead
            Y=40; off=0; T=0; nf=0; tries=0; cyc=0; dot=false; for(int i=0;i<64;i++) g[i]=0; uint z=nxt(&rs); int L=L0+(int)((z>>8)&7u); g[Y]=((((ulong)1)<<(L+1))-1)<<TIP; if(z&0x10000u) g[Y]^=((ulong)1)<<(TIP+L-1); g[Y-1]=((ulong)3)<<TIP; for(int i=1;i<22;i++) g[(Y+i)&63]=((ulong)1)<<(TIP+(((i-1)>>1)&1?0:1)); int nd=(int)((z>>20)&7u); for(int j=0;j<nd;j++){ z=nxt(&rs); g[(Y+3-(int)((z>>8)%16u))&63]^=((ulong)1)<<(TIP+L-3+(int)((z>>16)%14u)); } X1=TIP; ya=(Y-1)*8; n2=0; sv[64]=~(ulong)0; st=1; }
        if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=RT64(g[i],32); X1=((X1+1u)^32u)-1u; off^=32u; }
        { ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 }
        T+=16; int x=(int)((X1+1u)^off)&63,y=(ya>>3)&63; int ry=((y-Y+32)&63)-32; bool bad=false;
        if(((RT64(g[(Y-7)&63],(int)off)>>(TIP+6))&15)==15){ // a cycle is complete, the next long run is under way
            Y-=4; T=0; cyc++; cc++; for(int i=0;i<4;i++) g[(Y-24-i)&63]=0; if(dot){ atomic_inc(hist+min(nf,63)); nf=0; } else nf++; dot=false; tries=0; for(int i=0;i<64;i++) sv[i]=RT64(g[i],(int)off); sv[64]=((ulong)(((X1+1u)^off)&63u))|((ulong)(uint)((ya>>3)&63)<<8)|((ulong)n2<<16)|((ulong)(uint)(Y&63)<<24);
            if(nf>=NF){ int w=atomic_inc(nrec); if(w<RMAX) for(int i=0;i<65;i++) rec[(size_t)w*65+i]=sv[i]; st=0; continue; }
            if(cyc>3000) st=0; }
        else if(x<3||x>60||ry<-22||ry>28||T>TL) bad=true;
        if(bad){ if(sv[64]==~(ulong)0||tries>=RT){ st=0; continue; } tries++; // back to the start of this cycle, with one square ahead
            for(int i=0;i<64;i++) g[i]=sv[i]; ulong m=sv[64]; uint xx=(uint)(m&63u); ya=(int)((m>>8)&63u)*8; n2=(uint)((m>>16)&3u); int Y6=(int)((m>>24)&63u); Y=Y6; off=0; X1=xx-1u; if((uint)(xx-9u)>45u){ for(int i=0;i<64;i++) g[i]=RT64(g[i],32); off=32u; X1=(xx^32u)-1u; } T=0;
            ulong ln=RT64(g[Y&63],(int)off)>>(TIP+14); int tp=TIP+14+(int)popcount(ln&~(ln+1ul))-1; uint z=nxt(&rs); int dx=(int)((z>>8)%17u)-2,dy=1+(int)((z>>16)%9u); int px=tp+dx; if(px<58&&px>TIP+10){ ulong b=RT64(((ulong)1)<<px,(int)off); if(!(g[(Y-dy)&63]&b)){ g[(Y-dy)&63]^=b; dot=true; dd++; } } }
    }
    atomic_add(cnt,cc>>4); atomic_add(cnt+1,dd>>4); }
