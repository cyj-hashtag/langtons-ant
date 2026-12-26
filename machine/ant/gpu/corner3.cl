// single corners between two walls, lap after lap, in a 64x64 window that moves with the corner (columns X-46..X+17, rows Y-46..Y+17)
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#ifdef MIR
#define FL1 ^2u
#define FL2
#else
#define FL1
#define FL2 ^2u
#endif
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2 FL1)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2 FL2)&2u; *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
#define RT(v,s) rotate((ulong)(v),(ulong)((s)&63))
__kernel void cornk(uint seed,uint seed2,int N,__global volatile int*hist,__global volatile int*nrec,__global int*rec,int RMIN,int RMAX,__constant ulong*PB,__constant uint*PA,int DA,int wA,int DB,int wB,int sA,int sB,int dA,int dB,int NM,__constant int*MO,int ML,int TL,int LEN,int OA,int OB,__local ulong*G,volatile __local int*lc
#ifdef EV
    ,__global const uint*P,int M,__global uchar*fit
#endif
    ){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int st=0,id=0,c=0,T=0,X=0,Y=0,pa=0,pb=0,mi=0,o=0,inc=0,ya=0,zero=0; uint X1=0,n2=0,off=0; const int NC=LEN-26;
    for(;;){
        if(st==0){ id=rs+atomic_inc(lc); if(id>=re) break; X=Y=32; off=0; c=0;
#ifdef EV
            __global const uint*S=P+(size_t)(id/M)*17; uint z=S[0]; pa=(int)(z&15u); pb=(int)((z>>4)&15u); o=(z>>8)&3; inc=(z>>10)&3; mi=(int)(z>>16);
#else
            uint z=mix(seed+(uint)id*0x9E3779B9u); pa=(int)(z&7u)&(wA-1); pb=(int)((z>>3)&7u)&(wB-1); o=(z>>6)&3; inc=(z>>8)&3; mi=(int)((z>>10)%(uint)NM); z=mix(z+1u); int Rz=2+(int)((z>>4)%9u),q=(int)(z&3u);
#endif
            for(int i=0;i<64;i++) g[i]=0; ulong mL=~RT((((ulong)1)<<17)-1,X+1); for(int d=0;d<DB;d++) g[(Y-d)&63]|=PB[d*8+pb]&mL; for(int y=Y-46;y<=Y;y++) g[y&63]|=RT(PA[(pa-y)&(wA-1)],X-15);
#ifdef EV
            for(int i=0;i<16;i++) g[(Y-13+i)&63]^=RT(S[1+i]&65535u,X-13); if(id%M){ z=mix(seed+(uint)id*0x9E3779B9u); int nm=1+(int)((z>>4)&3u); for(int i=0;i<nm;i++){ z=mix(z+(uint)i+1u); g[(Y-13+(int)(z&15u))&63]^=RT(1,X-13+(int)((z>>4)&15u)); } }
#else
            uint m=(1u<<(Rz+3))-1u; for(int i=-Rz;i<=2;i++){ uint zz; z=mix(z+(uint)(i+20)); uint r2=mix(z^0x5bd1e995u),r3=mix(z+0x1234567u); { uint w=mix((uint)id*0x85ebca6bu+seed2+(uint)(i+20)*0x165667b1u); r2^=mix(w+7u); r3^=mix(w+13u); zz=z^w; } uint bits=q==0?(zz&r2&r3):q==1?(zz&r2):q==2?(zz&(r2|r3)):zz; g[(Y+i)&63]^=RT(bits&m,X-Rz); }
#endif
            st=1; }
        if(st==1){ int ye=Y-LEN+((o+c*inc)&3); ye+=(pa-MO[mi*3+2]-ye)&(wA-1); ulong cl=~RT((((ulong)1)<<(DA+13))-1,X-DA-3+(int)off); for(int y=Y-46;y<=ye+6;y++) g[y&63]=(g[y&63]&cl)|RT(PA[(pa-y)&(wA-1)],X-15+(int)off); int xr=((X+MO[mi*3])^(int)off)&63; n2=(uint)MO[mi*3+1]; if((uint)(xr-9)>45u){ for(int i=0;i<64;i++) g[i]=RT(g[i],32); off^=32u; xr^=32; } X1=(uint)xr-1u; ya=(ye&63)*8; T=0; st=2; }
        for(int k=0;k<4&&st==2;k++){ for(int h=0;h<2;h++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=RT(g[i],32); X1=((X1+1u)^32u)-1u; off^=32u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 }
            T+=32; int x=(int)((X1+1u)^off)&63,y=(ya>>3)&63; int rx=((x-X+46)&63)-46,ry=((y-Y+46)&63)-46; if(rx<-LEN){ st=3; } else if(rx>14||ry>14||ry<-LEN-8||T>TL) st=4; }
        if(st==3){ bool ok=true;
            int np=(pb+dB)&(wB-1),na=(pa+dA)&(wA-1),O=(int)off;
#ifndef FREE
            ulong cm=RT((((ulong)1)<<6)-1,X-26+O); for(int yy=OB?Y+sB-DB+1:Y-DB-2;yy<=Y+sB+5;yy++){ int d=Y+sB-yy; ulong want=(d>=0&&d<DB)?RT(PB[d*8+np],O):0; if((g[yy&63]^want)&cm){ ok=false; break; } }
#endif
           
            
#ifndef FREE
            if(ok){ ulong am=OA?RT((((ulong)1)<<(DA+5))-1,X+sA-DA+1+O):RT((((ulong)1)<<(DA+sA+8))-1,X-DA-2+O); for(int yy=Y-LEN+20;yy<=Y-21;yy++){ ulong want=RT(PA[(na-yy)&(wA-1)],X+sA-15+O); if((g[yy&63]^want)&am){ ok=false; break; } } }
#endif
            
            if(ok){ c++; pa=na; pb=np; if(c>=ML) st=4; else {
#ifndef FREE
             ulong sm=RT((((ulong)1)<<21)-1,X-46+O); for(int yy=Y-DB-5;yy<=Y+sB+12;yy++){ int d=Y+sB-yy; ulong want=(d>=0&&d<DB)?RT(PB[d*8+pb],O):0; g[yy&63]=(g[yy&63]&~sm)|(want&sm); }
#endif
              X+=sA; Y+=sB; ulong nc=~RT((((ulong)1)<<sA)-1,X+18-sA+O); for(int i=0;i<64;i++) g[i]&=nc; for(int i=0;i<sB;i++) g[(Y+17-i)&63]=0; st=1; } } else st=4; }
        if(st==4){
#ifdef EV
            fit[id]=(uchar)min(c,255);
#endif
            if(c==0) zero++; else atomic_inc(hist+c); if(c>=RMIN){ int w=atomic_inc(nrec); if(w<RMAX){ rec[2*w]=id; rec[2*w+1]=c; } } st=0; }
    }
    atomic_add(hist,zero); }
