// evolution of closed rings on the GPU. parent record: 128 uints board (64 rows of 64 bits), 128 x0, 129 y0, 130 x1, 131 y1 (outer rectangle), 132 ant x, 133 ant y, 134 n2 (2 north, 0 south)
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
#define SHB(p) ((p)<32 ? ((acc>>(p))|(p1<<(32-(p)))) : (p)==32 ? p1 : ((p1>>((p)&31))|(p2<<(32-((p)&31)))))
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
__kernel void ringk(__global const uint*P,int I,int M,uint seed,__global int*fit,int TMAX,int GAP,__local ulong*G,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); long N=(long)I*M; int rs=(int)((N*wgi)/nwg),re=(int)((N*(wgi+1))/nwg); int act=0,run=0,id=0,T=0,Tw=0,W=0,Wm=0,q=-1,cx=0,cy=0,bd=0,ya=0; uint X1=0,n2=0,off=0,p1=0,p2=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&!run){ fit[id]=min(Wm+(bd?128:0),255)|((T>>5)<<8); act=0; }
            if(!act){ id=rs+atomic_inc(lc); if(id>=re) break; int isl=id/M,mu=id%M; __global const uint*S=P+(size_t)isl*136; for(int i=0;i<64;i+=4){ uint8 z=vload8(0,S+2*i); g[i]=as_ulong(z.s01); g[i+1]=as_ulong(z.s23); g[i+2]=as_ulong(z.s45); g[i+3]=as_ulong(z.s67); } int x0=(int)S[128],y0=(int)S[129],x1=(int)S[130],y1=(int)S[131],ax=(int)S[132],ay=(int)S[133]; n2=S[134];
                if(mu){ uint z=mix(seed+(uint)id*0x9E3779B9u); int m=1+(int)((z>>4)&3u)+(int)((z>>7)&1u)*(int)((z>>8)&3u); if(((z>>12)&15u)==0){ ax=x1+(int)((z>>16)&3u); ay=y0-2+(int)((z>>18)%11u); n2=((z>>28)&1u)*2u; } for(int k=0;k<m;k++){ z=mix(z+(uint)k+1u); int c=(int)(z&3u),u=(int)((z>>2)%12u)-2,v=(int)((z>>14)%12u)-2; int xx=(c==0||c==3)?x1-u:x0+u,yy=(c<2)?y1-v:y0+v; g[yy&63]^=((ulong)1)<<(xx&63); } }
                X1=(uint)ax-1u; ya=ay*8; off=0; cx=x0+x1; cy=y0+y1; T=Tw=W=Wm=0; q=-1; bd=0; p1=p2=0x5A5A1234u; act=1; run=1; } }
        if(run){ for(int hf=0;hf<2;hf++){ uint acc=0; for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; off^=32u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 }
            T+=32; if((acc==SHB(20))|(acc==SHB(24))|(acc==SHB(30))|(acc==SHB(32))|(acc==SHB(44))|(acc==SHB(48))) Tw=T; p2=p1; p1=acc; int x=(int)((X1+1u)^off)&63,y=ya>>3; int qq=2*y>cy?(2*x>cx?0:1):(2*x>cx?3:2); if(q>=0){ int d=(qq-q)&3; if(d==1) W++; else if(d==3) W--; } q=qq; Wm=max(Wm,W); if(x<4||x>59||y<4||y>59){ bd=1; run=0; break; } if(T-Tw>GAP||W<Wm-1||T>TMAX){ run=0; break; } } }
    } }
