// lift: only the lower turn-round is simulated. A line of 14 squares rides down eating the chain at its right tip (columns a, a+1) and laying one at its left tip; at the end of the chain it meets rubbish; if it comes back up at least
// 14 rows with a clean new chain below it, that is one turn-round, and it is sent down again from there (the upper end is replaced by a perfect one). 64x64 torus; window columns a-40..a+23, rows r-40..r+23.
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
#define RT(v,s) rotate((ulong)(v),(ulong)((s)&63))
#define LN 15
__kernel void liftk(uint seed,uint seed2,int N,__global volatile int*hist,__global volatile int*nrec,__global int*rec,int RMIN,int RMAX,int MC,int TL,__local ulong*G,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int st=0,id=0,c=0,T=0,a=0,r=0,ym=0,ya=0,zero=0; uint X1=0,n2=0,off=0;
    for(;;){
        if(st==0){ id=rs+atomic_inc(lc); if(id>=re) break; for(int i=0;i<64;i++) g[i]=0; off=0; c=0; a=40; r=40; uint z=mix(seed+(uint)id*0x9E3779B9u); int H=8+(int)(z&3u); for(int j=1;j<=H;j++) g[(r-j)&63]|=((ulong)1)<<(a+((j>>1)&1)); int b=1+(int)((z>>2)%7u),d=1+(int)((z>>8)%7u),u=(int)((z>>14)%5u),q=(int)((z>>20)&3u); uint m=(1u<<(2*b+1))-1u; for(int j=-u;j<=d;j++){ z=mix(z+(uint)(j+20)); uint w=mix((uint)id*0x85ebca6bu+seed2+(uint)(j+20)*0x165667b1u),z1=z^w,r2=mix(z^0x5bd1e995u)^mix(w+7u),r3=mix(z+0x1234567u)^mix(w+13u); uint bits=q==0?(z1&r2&r3):q==1?(z1&r2):q==2?(z1&(r2|r3)):z1; g[(r-H-1-j)&63]^=RT(bits&m,a-b); } st=1; }
        if(st==1){ // the line starts down from row r
            int xl=a-LN; g[r&63]|=RT((((ulong)1)<<(LN+1))-1,xl+(int)off); g[(r-1)&63]|=RT((ulong)3,xl+(int)off); int xr=((xl+1)^(int)off)&63; if((uint)(xr-9)>45u){ for(int i=0;i<64;i++) g[i]=RT(g[i],32); off^=32u; xr^=32; } X1=(uint)xr-1u; ya=((r-1)&63)*8; n2=0; T=0; ym=0; st=2; }
        for(int k=0;k<4&&st==2;k++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=RT(g[i],32); X1=((X1+1u)^32u)-1u; off^=32u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7
            T+=16; int x=(int)((X1+1u)^off)&63,y=(ya>>3)&63; int rx=((x-a+40)&63)-40,ry=((y-r+40)&63)-40; if(rx<-32||rx>19||ry<-36||ry>19||T>TL){ st=4; break; }
            if(rx<=-5&&rx>=-9){ ym=min(ym,ry); if(ry>=ym+14){ for(int s=5;s<=8;s++){ int R=r+ry-s; ulong w1=g[(R-1)&63]; if(popcount(w1)!=1) continue; ulong w2=RT(w1,1); if(g[(R-2)&63]==w2&&g[(R-3)&63]==w2&&g[(R-4)&63]==w1&&g[(R-5)&63]==w1&&g[(R-6)&63]==w2&&g[(R-7)&63]==w2&&g[(R-8)&63]==w1){ int na=(63-(int)clz(w1))^(int)off; int da=((na-a+32)&63)-32; int top=max(R,r)+23; for(int yy=R;yy<=top;yy++) g[yy&63]=0; if(da){ ulong cm=da>0?RT((((ulong)1)<<da)-1,a+24+(int)off):RT((((ulong)1)<<(-da))-1,a+da-40+(int)off); for(int i=0;i<64;i++) g[i]&=~cm; } a+=da; r=R; c++; st=c>=MC?4:1; break; } } } } }
        if(st==4){ if(c==0) zero++; else atomic_inc(hist+c); if(c>=RMIN){ int w=atomic_inc(nrec); if(w<RMAX){ rec[2*w]=id; rec[2*w+1]=c; } } st=0; }
    }
    atomic_add(hist,zero); }
