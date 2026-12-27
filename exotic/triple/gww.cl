// population search for lasting patches: every trial takes a stored picture (or a fresh random one), flips a few squares near the middle and runs pass after pass.
// After its first good pass the picture is remembered; it joins the next population if at least E more passes follow. Lasting ones (ML passes) go to a list of their own.
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
inline uint mix(uint x){ x^=x>>16; x*=0x7feb352du; x^=x>>15; x*=0x846ca68bu; x^=x>>16; return x; }
__kernel void gww(uint seed,uint seed2,int N,__global volatile int*hist,int ML,int E,int BR,int KM,__global const ulong*PI,__global const int*MI,int NP,__global ulong*PO_,__global int*MO,__global volatile int*nout,int CAP,__global ulong*LB,__global int*LM,__global volatile int*nl,int LCAP,__global ulong*SCR,__global const int*HD,__global const int*PO,__global const int*EX,__global const ulong*F,__global const ulong*C,__global const ulong*I,__global const ulong*J,__global const ulong*B0,__local ulong*G,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); __global ulong*sc=SCR+(size_t)get_global_id(0)*64;
    const uint NV=(uint)HD[1]; const int NS=HD[2],TL=HD[3],bx=HD[4],by=HD[5],R0=HD[6],R1=HD[7]; int st=0,id=0,c=0,s=0,s1=0,v=0,T=0,ya=0,x=0,y=0; uint X1=0,n2=0; __global const int*e=EX;
    for(;;){
        if(st==0){ id=rs+atomic_inc(lc); if(id>=re) break; c=0; uint z=mix(seed+(uint)id*0x9E3779B9u); 
            if(NP==0||(z>>28)==0u){ z=mix(z^seed2); s=0; v=(int)(z%NV); z=mix(z+77u); int R=R0+(int)((z>>4)%(uint)(R1-R0+1)),q=(int)(z&3u),ox=(int)((z>>12)&7u)-4,oy=(int)((z>>16)&7u)-4; __global const ulong*b=B0+(size_t)v*64; for(int i=0;i<64;i++) g[i]=b[i]; uint m=(1u<<(2*R+1))-1u;
                for(int j=-R;j<=R;j++){ z=mix(z+(uint)(j+40)); uint r2=mix(z^0x5bd1e995u),r3=mix(z+0x1234567u); uint bits=q==0?(z&r2&r3):q==1?(z&r2):q==2?(z&(r2|r3)):z; g[(by+oy+j)&63]^=((ulong)(bits&m))<<(bx+ox-R); } }
            else { z=mix(z^seed2); int p=(int)(z%(uint)NP); __global const ulong*b=PI+(size_t)p*64; for(int i=0;i<64;i++) g[i]=b[i]; v=MI[p]&0xffff; s=MI[p]>>16; z=mix(z+99u); int k=1+(int)((z>>3)%(uint)KM); if((z&7u)==0u) k=0; for(int i=0;i<k;i++){ z=mix(z+(uint)i+1u); g[(by-BR+(int)((z&0xffffu)%(uint)(2*BR+1)))&63]^=((ulong)1)<<(bx-BR+(int)((z>>16)%(uint)(2*BR+1))); } }
            st=1; }
        if(st==1){ __global const ulong*f=F+(size_t)s*64,*ii=I+((size_t)v*NS+s)*64; for(int i=0;i<64;i++) g[i]=(g[i]&~f[i])|(ii[i]&f[i]); __global const int*po=PO+((size_t)v*NS+s)*4; x=po[0]; y=po[1]; X1=(uint)x-1u; ya=y*8; n2=po[2]==0?2u:0u; e=EX+s*8; T=0; st=2; }
        for(int k=0;k<8&&st==2;k++){ ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 T+=8; x=(int)(X1+1u); y=(ya>>3)&63; if(x<e[0]||x>e[1]||y<e[2]||y>e[3]) st=3; else if(T>TL) st=4; }
        if(st==3){ int o=(e[4]==0?y:x)-PO[((size_t)v*NS+s)*4+3]; bool ok=(e[4]==0?x<e[0]:y>e[3])&&o>=e[5]-4&&o<=e[6]+4; if(ok){ __global const ulong*cm=C+(size_t)s*64,*jj=J+((size_t)v*NS+s)*64; for(int i=0;i<64;i++) if((g[i]^jj[i])&cm[i]){ ok=false; break; } }
            if(ok){ c++; if(e[7]){ for(int i=0;i<62;i++) g[i]=g[i+2]>>2; g[62]=0; g[63]=0; } s=s+1==NS?0:s+1; if(c==1){ s1=s; for(int i=0;i<64;i++) sc[i]=g[i]; } st=c>=ML?4:1; } else st=4; }
        if(st==4){ if(c>0) atomic_inc(hist+c); if(c>=ML){ int w=atomic_inc(nl); if(w<LCAP){ for(int i=0;i<64;i++) LB[(size_t)w*64+i]=sc[i]; LM[w]=v|(s1<<16); } } else if(c>=1+E){ int w=atomic_inc(nout); if(w<CAP){ for(int i=0;i<64;i++) PO_[(size_t)w*64+i]=sc[i]; MO[w]=v|(s1<<16); } } st=0; }
    } }
