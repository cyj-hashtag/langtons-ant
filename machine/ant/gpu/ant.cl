// Langton's ant, 64x64 helical bit torus in local memory. Build options: -DWG=.. -DGA=.. -DGR=.. -DTE=.. -DSTR=160
// snapshot layout (uints): 0..127 board, 128..143 last 512 turns (word 143 = newest 32), 144 p, 145 D, 146 el, 147 ex, 148 dir|open<<8|lreg<<9, 149 cc, 150 parent, 151 cell, 152 t0
#define HM 0x4f193f01u
__constant uint HT0[32]={HTVALS};
__constant uchar HO[32]={HOVALS};
__constant uchar HPH[32]={HPVALS};
#define PH_L ((1u<<5)|(1u<<6)|(1u<<15))
#define PH_E ((1u<<2)|(1u<<8)|(1u<<17)|(1u<<18)|(1u<<24)|(1u<<27)|(1u<<29))
#define STEP { uint w=atomic_xor_local(p,g); }
inline uint getb(__local const uint*r,int pos){ int a=pos>>5; uint s=(uint)pos&31u; uint w0=r[a&31],w1=r[(a+1)&31]; return s? (w0<<s)|(w1>>(32u-s)) : w0; }
inline int headOf(uint D){ uint d=D&255u; return d==0x40u?0:d==1u?1:d==0xC0u?2:3; }
inline int libHas(__global const uint*lib,uint key){ uint q=(key*0x9E3779B1u)>>21; for(int i=0;i<64;i++){ uint v=lib[q]; if(v==key) return 1; if(!v) return 0; q=(q+1u)&2047u; } return 0; }
inline uint wordHash(__local const uint*r,int e,int len,int turn){ uint h=0x811C9DC5u^(uint)len; int k=0; for(;k+32<=len;k+=32){ h=(h^getb(r,e+k))*0x9E3779B1u; h^=h>>15; } if(k<len){ uint w=getb(r,e+k)&(0xFFFFFFFFu<<(32-(len-k))); h=(h^w)*0x9E3779B1u; h^=h>>15; } h=h*4u+(uint)turn; return h?h:1u; }
typedef struct { int el,ex,dir,open,lreg,cc,ccb,cn,cA,cB,pf,fe,cl,clb; } RV;   // pf: phase at el, fe: phase at the exact end ex
// a wall window matched: first at time t1 (heading/slot known), last at time t2; ring valid up to T
inline void rvEvent(RV*v,__local const uint*r,__global const uint*lib,int t1,int t2,int ndir,int ph,int dmin){   // ph: phase at t1
    if(v->dir>=0 && t1-v->el<=6 && ndir==v->dir){ v->pf=(v->pf+t2-v->el)&31; v->el=t2; v->open=1; return; }
    if(v->open){ uint X=getb(r,v->el)^getb(r,v->el-32); int j=X?(int)clz(X):0; j=min(j,3); v->ex=v->el+j; v->fe=(v->pf+j)&31; v->open=0; }
    int s=t1-32; { uint X=getb(r,s-32)^getb(r,s); uint low=X&(0u-X); int ext=X?31-(int)clz(low):0; s-=min(ext,31); }
    int gap=s-v->ex,turn=(ndir-v->dir)&3,reg=0; if(v->dir>=0&&gap>=0&&gap<=448) reg=libHas(lib,wordHash(r,v->ex,gap,turn));
    int sreg=reg; // strict: the exact word occurs in a proved spiral
    if(!reg&&v->dir>=0&&gap>=0&&gap<=460&&(turn==3||turn==0)){ int fs=(ph-(t1-32-s))&31; if(((PH_L>>v->fe)&1u)&&((PH_E>>fs)&1u)) reg=1; else if(turn==3&&v->fe==22&&fs==29) reg=1; }
    if(!sreg) v->cl=0; else if(turn==3){ v->cl++; if(t1>dmin&&v->cl>v->clb) v->clb=v->cl; }
    if(!reg) v->cc=0; else if(turn==3){ v->cc++; if(t1>dmin){ if(v->cc>v->ccb) v->ccb=v->cc; if(!v->cn) v->cA=t1; v->cB=t1; v->cn++; } }
    v->lreg=reg; v->dir=ndir; v->el=t2; v->pf=(ph+t2-t1)&31; v->open=1; }
#define TURNSTEP(BOARDW,BIT,C) 
// ---------------------------------------------------------------- base walk
// parent record (10 ints): 0 k, 1..8 cells, 9 lo (or -1: after the last square); hi in a separate buffer
// a checkpoint is written at the first child and then at the first child at least CKD steps after the previous checkpoint;
// child record (2 uints): checkpoint, cell | d<<12 (d = steps from the checkpoint to the new square)
__kernel void base(__global const int*par,__global const int*hiB,__global const uint*lib,__global uint*snap,volatile __global int*cnt,int maxc,int maxs,__global uint*chd,__local uint*G,__local uint*V,__local uint*R,__local uint*HTl){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; barrier(CLK_LOCAL_MEM_FENCE); int id=(int)get_global_id(0); __global const int*q=par+id*10; int k=q[0]; if(k<=0) return; __local uint*g=G+l*128,*vis=V+l*128,*r=R+l*32;
    for(int i=0;i<128;i++){g[i]=0;vis[i]=0;} for(int i=0;i<32;i++) r[i]=0x55555555u; for(int i=0;i<k;i++){ uint c=(uint)q[1+i]; g[c>>5]|=1u<<(c&31u); }
    uint p=2080u,D=0xFFC00140u,lo=0x55555555u; int left=k,t=0,lo0=q[9],hi=hiB[id],ck=-1,tck=-100000,sb=0,su=16; RV v; v.el=v.ex=-100000; v.dir=-1; v.open=0;v.lreg=0;v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(;;){ if(t>hi){ for(;su<16;su++) if(sb+su<maxc) chd[2*(sb+su)]=0xFFFFFFFFu; break; } uint a=(p>>5)&127u,b=1u<<(p&31u); uint w=g[a],vs=vis[a]; uint col=(w&b)!=0u;
        if(!left&&t-tck>=(ck<0?0:CKD)&&t>=lo0-3&&((t&3)==0||(ck<0&&t>=lo0))){ ck=atomic_inc(cnt+1); tck=t; if(ck<maxs){ __global uint*S=snap+(size_t)ck*STR; for(int i=0;i<128;i+=8) vstore8(vload8(0,g+i),0,S+i); for(int i=0;i<31;i++) S[129+i]=getb(r,t-992+32*i); S[128]=0u; S[160]=p; S[161]=D; S[162]=(uint)(v.el-t); S[163]=(uint)(v.ex-t); S[164]=(uint)((v.dir&255)|(v.open<<8)|(v.lreg<<9)); S[165]=(uint)(v.cc|(v.cl<<8)|(v.pf<<16)|(v.fe<<24)); S[166]=(uint)id; S[168]=(uint)t; } }
                if(!(vs&b)){ vis[a]=vs|b; if(col){ left--; if(!left&&lo0<0) lo0=t+1; }
            else if(!left&&t>=lo0){ if(su==16){ sb=atomic_add(cnt,16); su=0; } int s=sb+su; su++; if(s<maxc){ chd[2*s]=(uint)ck; chd[2*s+1]=(p&4095u)|((uint)(t-tck)<<12); } } }
        g[a]=w^b; uint sh=8u+16u*col; D=rotate(D,32u-sh); lo=(lo<<1)|col; p+=(uint)((int)(char)(D&255u)); t++; if((t&31)==0) r[((t-1)>>5)&31]=lo; else if((t&3)==0||t>=lo0-4) r[(t>>5)&31]=lo<<(32u-((uint)t&31u));
        if((t&3)==0){ uint i=(lo*HM)>>27; if(HTl[i]==lo) rvEvent(&v,r,lib,t,t,(headOf(D)+HO[i])&3,(int)HPH[i],-1000000); }
    } }
// ---------------------------------------------------------------- leaves
__kernel void leaf(__global const uint*snap,__global const uint*chd,__global const uint*lib,volatile __global int*next,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,__local uint*G,__local uint*R,__local uint*HTl,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); __local uint*g=G+l*128,*r=R+l*32; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0; uint p=0,D=0,lo=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if(!act&&((it&3)==0||it<4)){ int id; uint ck=0xFFFFFFFFu; for(;;){ id=rs+atomic_inc(lc); if(id>=re) break; ck=chd[2*id]; if(ck!=0xFFFFFFFFu) break; } if(id>=re) break; uint cw=chd[2*id+1]; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*STR; for(int i=0;i<128;i+=8) vstore8(vload8(0,S+i),0,g+i); g[cell>>5]|=1u<<(cell&31); for(int i=0;i<32;i+=8) vstore8(vload8(0,S+128+i),0,r+i); uint8 z=vload8(0,S+160); p=z.s0;D=z.s1; lo=r[31]; v.el=(int)z.s2; v.ex=(int)z.s3; { uint f=z.s4; int dd=(int)(f&255u); v.dir=dd>3?-1:dd; v.open=(f>>8)&1u; v.lreg=(f>>9)&1u; } v.cc=(int)(z.s5&0xFFu); v.cl=(int)((z.s5>>8)&0xFFu); v.clb=0; v.pf=(int)((z.s5>>16)&31u); v.fe=(int)((z.s5>>24)&31u); par=(int)z.s6; tc=(int)S[168]; v.ccb=0;v.cn=0;v.cA=v.cB=0; T=0; dl=d+GF; act=1; }
        if(act){ for(int hf=0;hf<2;hf++){ uint m=0,sD=0,si=0;
            for(int c=0;c<8;c++){
#define ST1 { uint a=(p>>5)&127u,b=1u<<(p&31u); uint w=g[a]; g[a]=w^b; uint col=(w>>(p&31u))&1u; uint sh=8u+(col<<4); D=rotate(D,32u-sh); lo=(lo<<1)|col; p+=(uint)((int)(char)(D&255u)); }
                ST1 ST1 ST1 ST1
                uint i=(lo*HM)>>27; if(HTl[i]==lo){ if(!m){ sD=D; si=i; } m|=1u<<c; } }
            r[(T>>5)&31]=lo; T+=32;
            if(m){ int i0=31-(int)clz(m&(0u-m)),i1=31-(int)clz(m); int t1=T-32+4*(i0+1),t2=T-32+4*(i1+1); rvEvent(&v,r,lib,t1,t2,(headOf(sD)+HO[si])&3,(int)HPH[si],d); if(v.el>d) dl=v.el+(v.lreg?GR_:GA_); }
            else if(v.open){ uint X=getb(r,v.el)^getb(r,v.el-32); int j=X?(int)clz(X):0; j=min(j,3); v.ex=v.el+j; v.fe=(v.pf+j)&31; v.open=0; } }
            if(T>dl||T+tc>TE_){ int lng=(T+tc>TE_); if(v.cn>0||lng){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=v.cn|(v.clb<<16); O[4]=v.ccb; O[5]=v.cA+tc; O[6]=v.cB+tc; O[7]=lng?-(T+tc):(T+tc); } } act=0; } }
    } }
