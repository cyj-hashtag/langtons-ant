// patches of spirals in a 64x64 window that moves by (2,2) per cycle: random middle, ideal walls at the ports, pass after pass (problem files from patch.py)
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
__kernel void patch(uint seed,uint seed2,int N,__global volatile int*hist,__global volatile int*nrec,__global int*rec,int RMIN,int RMAX,int ML,__global const int*HD,__global const int*PO,__global const int*EX,__global const ulong*F,__global const ulong*C,__global const ulong*I,__global const ulong*J,__global const ulong*B0,__local ulong*G,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg);
    const uint NV=(uint)HD[1]; const int NS=HD[2],TL=HD[3],bx=HD[4],by=HD[5],R0=HD[6],R1=HD[7]; int st=0,id=0,c=0,s=0,v=0,T=0,ya=0,zero=0,x=0,y=0; uint X1=0,n2=0; __global const int*e=EX;
    for(;;){
        if(st==0){ id=rs+atomic_inc(lc); if(id>=re) break; c=0; s=0; uint z=mix(seed+(uint)id*0x9E3779B9u); v=(int)(z%NV); z=mix(z^seed2); int R=R0+(int)((z>>4)%(uint)(R1-R0+1)),q=(int)(z&3u),ox=(int)((z>>12)&7u)-4,oy=(int)((z>>16)&7u)-4; __global const ulong*b=B0+(size_t)v*64; for(int i=0;i<64;i++) g[i]=b[i]; uint m=(1u<<(2*R+1))-1u;
            for(int j=-R;j<=R;j++){ z=mix(z+(uint)(j+40)); uint r2=mix(z^0x5bd1e995u),r3=mix(z+0x1234567u); uint bits=q==0?(z&r2&r3):q==1?(z&r2):q==2?(z&(r2|r3)):z; g[(by+oy+j)&63]^=((ulong)(bits&m))<<(bx+ox-R); } st=1; }
        if(st==1){ __global const ulong*f=F+(size_t)s*64,*ii=I+((size_t)v*NS+s)*64; for(int i=0;i<64;i++) g[i]=(g[i]&~f[i])|(ii[i]&f[i]); __global const int*po=PO+((size_t)v*NS+s)*4; x=po[0]; y=po[1]; X1=(uint)x-1u; ya=y*8; n2=po[2]==0?2u:0u; e=EX+s*8; T=0; st=2; }
        for(int k=0;k<8&&st==2;k++){ ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 T+=8; x=(int)(X1+1u); y=(ya>>3)&63; if(x<e[0]||x>e[1]||y<e[2]||y>e[3]) st=3; else if(T>TL) st=4; }
        if(st==3){ int o=(e[4]==0?y:x)-PO[((size_t)v*NS+s)*4+3]; bool ok=(e[4]==0?x<e[0]:y>e[3])&&o>=e[5]-4&&o<=e[6]+4; if(ok){ __global const ulong*cm=C+(size_t)s*64,*jj=J+((size_t)v*NS+s)*64; for(int i=0;i<64;i++) if((g[i]^jj[i])&cm[i]){ ok=false; break; } }
            if(ok){ c++; if(c>=ML) st=4; else { if(e[7]){ for(int i=0;i<62;i++) g[i]=g[i+2]>>2; g[62]=0; g[63]=0; } s=s+1==NS?0:s+1; st=1; } } else st=4; }
        if(st==4){ if(c==0) zero++; else atomic_inc(hist+c); if(c>=RMIN){ int w=atomic_inc(nrec); if(w<RMAX){ rec[2*w]=id; rec[2*w+1]=c; } } st=0; }
    }
    atomic_add(hist,zero); }
