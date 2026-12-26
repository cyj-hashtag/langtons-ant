// curtain: solid line with the perfect left end (tip at x=6) and a random right end; 64x64 window that moves down 4 rows per cycle
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
#define RT(v,s) rotate((ulong)(v),(ulong)((s)&63))
#define TIP 6
__kernel void curt(uint seed,uint seed2,int N,__global volatile int*hist,__global volatile int*nrec,__global int*rec,int RMIN,int RMAX,int MC,int TL,int L0,__local ulong*G,volatile __local int*lc
#ifdef EV
    ,__global const uint*P,int M,__global uchar*fit
#endif
    ){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int st=0,id=0,c=0,T=0,Y=0,ya=0,zero=0; uint X1=0,n2=0,off=0;
    for(;;){
        if(st==0){ id=rs+atomic_inc(lc); if(id>=re) break; Y=40; off=0; c=0; T=0; for(int i=0;i<64;i++) g[i]=0; uint z;
#ifdef EV
            __global const uint*S=P+(size_t)(id/M)*25; int L=(int)S[0];
#else
            z=mix(seed+(uint)id*0x9E3779B9u); int L=L0+(int)(z&7u);
#endif
            g[Y]=((((ulong)1)<<(L+1))-1)<<TIP; g[Y-1]=((ulong)3)<<TIP; for(int i=1;i<22;i++) g[(Y+i)&63]=((ulong)1)<<(TIP+(((i-1)>>1)&1?0:1));
#ifdef EV
            for(int i=0;i<24;i++) g[(Y-8+i)&63]^=((ulong)S[1+i])<<(TIP+L-12); if(id%M){ z=mix(seed+(uint)id*0x9E3779B9u); int nm=1+(int)((z>>4)&3u); for(int i=0;i<nm;i++){ z=mix(z+(uint)i+1u); g[(Y-8+(int)((z&255u)%24u))&63]^=((ulong)1)<<(TIP+L-12+(int)((z>>8)%24u)); } }
#else
            // sparse start: a plain tip and 1 to 10 single squares scattered from 4 rows above to 25 rows below the line
            { int nd=1+(int)((z>>3)%10u); int wd=8+(int)((z>>8)%12u),dp=6+(int)((z>>13)%20u); for(int j=0;j<nd;j++){ z=mix(z+(uint)(j+20)); uint w=mix((uint)id*0x85ebca6bu+seed2+(uint)(j+20)*0x165667b1u)^z; int xx=TIP+L-6+(int)(w%(uint)wd),yy=4-(int)((w>>8)%(uint)(dp+5)); g[(Y+yy)&63]^=((ulong)1)<<xx; } }
#endif
            X1=TIP; ya=(Y-1)*8; n2=0; st=1; }
        for(int k=0;k<4&&st==1;k++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=RT(g[i],32); X1=((X1+1u)^32u)-1u; off^=32u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7
            T+=16; int x=(int)((X1+1u)^off)&63,y=(ya>>3)&63; int ry=((y-Y+32)&63)-32; if(((RT(g[(Y-7)&63],(int)off)>>(TIP+6))&15)==15){ c++; Y-=4; T=0; for(int i=0;i<4;i++) g[(Y-24-i)&63]=0; if(c>=MC) st=2; } else if(x<3||x>60||ry<-22||ry>28||T>TL) st=2; }
        if(st==2){ if(c==0) zero++; else atomic_inc(hist+c);
#ifdef EV
            fit[id]=(uchar)min(c,255);
#endif
            if(c>=RMIN){ int w=atomic_inc(nrec); if(w<RMAX){ rec[2*w]=id; rec[2*w+1]=c; } } st=0; }
    }
    atomic_add(hist,zero); }
