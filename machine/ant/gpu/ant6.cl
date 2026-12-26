#if !defined(HOSTABI) || HOSTABI!=10
#error "host program and kernel file have different versions: rebuild the host program"
#endif
#ifndef EXO
#define EXO 0
#endif
// EXO=1: inward corners (turn 1) count like outward ones for the waiting time and for the chain lk; every board alive at the end is reported
#define TOK(tn) ((tn)==3||(tn)==0||(EXO&&(tn)==1))
#define TCN(tn) ((tn)==3||(EXO&&(tn)==1))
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
typedef struct { int el,ex,dir,open,lreg,cc,ccb,cn,cA,cB,pf,fe,cl,clb,tc,tcb; } RV;   // pf: phase at el, fe: phase at the exact end ex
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
        if((t&63)==0&&t+64>lo0){ ck=atomic_inc(cnt+1); tck=t; if(ck<maxs){ __global uint*S=snap+(size_t)ck*STR; for(int i=0;i<128;i+=8) vstore8(vload8(0,g+i),0,S+i); for(int i=0;i<31;i++) S[129+i]=getb(r,t-992+32*i); S[128]=0u; S[160]=p; S[161]=D; S[162]=(uint)(v.el-t); S[163]=(uint)(v.ex-t); S[164]=(uint)((v.dir&255)|(v.open<<8)|(v.lreg<<9)); S[165]=(uint)(v.cc|(v.cl<<8)|(v.pf<<16)|(v.fe<<24)); S[166]=(uint)id; S[168]=(uint)t; } }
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

// ---------------------------------------------------------------- leaves, two steps per row access
// rows are 64-bit words (row y, bit x). At even times the ant has a vertical heading: n2 = 2 (north) or 0 (south).
// one macro step = turn on (x,y), move to (x+-1,y), turn, move to (x+-1,y+-1); both neighbour rows are fetched in advance.
inline uint getp(__private const uint*r,int pos){ int a=pos>>5; uint s=(uint)pos&31u; uint w0=r[a&31],w1=r[(a+1)&31]; return s? (w0<<s)|(w1>>(32u-s)) : w0; }
inline uint wordHashP(__private const uint*r,int e,int len,int turn){ uint h=0x811C9DC5u^(uint)len; int k=0; for(;k+32<=len;k+=32){ h=(h^getp(r,e+k))*0x9E3779B1u; h^=h>>15; } if(k<len){ uint w=getp(r,e+k)&(0xFFFFFFFFu<<(32-(len-k))); h=(h^w)*0x9E3779B1u; h^=h>>15; } h=h*4u+(uint)turn; return h?h:1u; }
inline void rvEventP(RV*v,__private const uint*r,__global const uint*lib,int t1,int t2,int ndir,int ph,int dmin){
    if(v->dir>=0 && t1-v->el<=6 && ndir==v->dir){ v->pf=(v->pf+t2-v->el)&31; v->el=t2; v->open=1; return; }
    if(v->open){ uint X=getp(r,v->el)^getp(r,v->el-32); int j=X?(int)clz(X):0; j=min(j,3); v->ex=v->el+j; v->fe=(v->pf+j)&31; v->open=0; }
    int s=t1-32; { uint X=getp(r,s-32)^getp(r,s); uint low=X&(0u-X); int ext=X?31-(int)clz(low):0; s-=min(ext,31); }
    int gap=s-v->ex,turn=(ndir-v->dir)&3,reg=0; if(v->dir>=0&&gap>=0&&gap<=448) reg=libHas(lib,wordHashP(r,v->ex,gap,turn));
    int sreg=reg;
    if(!reg&&v->dir>=0&&gap>=0&&gap<=460&&(turn==3||turn==0)){ int fs=(ph-(t1-32-s))&31; if(((PH_L>>v->fe)&1u)&&((PH_E>>fs)&1u)) reg=1; else if(turn==3&&v->fe==22&&fs==29) reg=1; }
    if(!sreg) v->cl=0; else if(turn==3){ v->cl++; if(t1>dmin&&v->cl>v->clb) v->clb=v->cl; }
    if(!reg) v->cc=0; else if(turn==3){ v->cc++; if(t1>dmin){ if(v->cc>v->ccb) v->ccb=v->cc; if(!v->cn) v->cA=t1; v->cB=t1; v->cn++; } }
    v->lreg=reg; v->dir=ndir; v->el=t2; v->pf=(ph+t2-t1)&31; v->open=1; }
#define MAC { ulong up=g[(y+1u)&63u],dn=g[(y-1u)&63u]; uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); row^=((ulong)3)<<(X1+(e2>>1)); g[y&63u]=row; X1+=e2-1u; y+=n2-1u; row=n2?up:dn; }
__kernel void leaf2(__global const uint*snap,__global const uint*chd,__global const uint*lib,volatile __global int*next,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,__local ulong*G,__local uint*HTl,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); __local ulong*g=G+l*64; uint r[32]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0; uint X1=0,y=0,n2=0,prev=0; int wel=0,wdir=-1,loose=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if(!act&&((it&3)==0||it<4)){ int id; uint ck=0xFFFFFFFFu; for(;;){ id=rs+atomic_inc(lc); if(id>=re) break; ck=chd[2*id]; if(ck!=0xFFFFFFFFu) break; } if(id>=re) break; uint cw=chd[2*id+1]; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*STR;
            for(int i=0;i<64;i+=4){ uint8 q=vload8(0,S+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[cell>>6]|=((ulong)1)<<(cell&63); for(int i=0;i<32;i+=8) vstore8(vload8(0,S+128+i),0,r+i); uint8 z=vload8(0,S+160); X1=(z.s0&63u)-1u; y=(z.s0>>6)&63u; n2=headOf(z.s1)==0?2u:0u; prev=r[31]; v.el=(int)z.s2; v.ex=(int)z.s3; { uint f=z.s4; int dd=(int)(f&255u); v.dir=dd>3?-1:dd; v.open=(f>>8)&1u; v.lreg=(f>>9)&1u; } v.cc=(int)(z.s5&0xFFu); v.cl=(int)((z.s5>>8)&0xFFu); v.clb=0; v.pf=(int)((z.s5>>16)&31u); v.fe=(int)((z.s5>>24)&31u); par=(int)z.s6; tc=(int)S[168]; v.ccb=0;v.cn=0;v.cA=v.cB=0; T=0; dl=d+GF; act=1; wel=v.el; wdir=v.dir; loose=v.lreg; }
        if(act){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=g[y&63u]; MAC MAC MAC MAC MAC MAC MAC MAC }
            r[(T>>5)&31]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc; int k1=-1; uint i1=0;
            while(h){ int k=31-(int)clz(h); uint W=(uint)(S>>k),i=(W*HM)>>27; if(HTl[i]==W){ k1=k; i1=i; break; } h^=1u<<k; }
            if(k1>=0){ int k2=k1; while(h){ uint lb=h&(0u-h); int k=31-(int)clz(lb); if(k==k1) break; uint W=(uint)(S>>k); if(HTl[(W*HM)>>27]==W){ k2=k; break; } h^=lb; }
                int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3; int dr=(hd+HO[i1])&3; if(!(wdir==dr&&T-k1-wel<=6)){ int tn=(dr-wdir)&3; loose=(wdir>=0&&T-k1-32-wel<=460&&(tn==3||tn==0)); } wel=T-k2; wdir=dr; rvEventP(&v,r,lib,T-k1,T-k2,dr,(int)HPH[i1],d); if(v.el>d) dl=v.el+(loose?GR_:GA_); }
            else if(v.open){ uint X=getp(r,v.el)^getp(r,v.el-32); int j=X?(int)clz(X):0; j=min(j,3); v.ex=v.el+j; v.fe=(v.pf+j)&31; v.open=0; } }
            if(T>dl||T+tc>TE_){ int lng=(T+tc>TE_); if(v.cn>0||lng){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=v.cn|(v.clb<<16); O[4]=v.ccb; O[5]=v.cA+tc; O[6]=v.cB+tc; O[7]=lng?-(T+tc):(T+tc); } } act=0; } }
    } }

// ================================================================ version 3
// base3: one reservation of snapshots and one of children per lane, two steps per row access.  leaf3: walls are only listed while walking; corners are analysed when the board ends.
#define RW 64
inline uint getq(__private const uint*r,int pos){ int a=pos>>5; uint s=(uint)pos&31u; uint w0=r[a&(RW-1)],w1=r[(a+1)&(RW-1)]; return s? (w0<<s)|(w1>>(32u-s)) : w0; }
inline uint wordHashQ(__private const uint*r,int e,int len,int turn){ uint h=0x811C9DC5u^(uint)len; int k=0; for(;k+32<=len;k+=32){ h=(h^getq(r,e+k))*0x9E3779B1u; h^=h>>15; } if(k<len){ uint w=getq(r,e+k)&(0xFFFFFFFFu<<(32-(len-k))); h=(h^w)*0x9E3779B1u; h^=h>>15; } h=h*4u+(uint)turn; return h?h:1u; }
void rvEventQ(RV*v,__private const uint*r,__global const uint*lib,int t1,int t2,int ndir,int ph,int dmin){
    if(v->dir>=0 && t1-v->el<=6 && ndir==v->dir){ v->pf=(v->pf+t2-v->el)&31; v->el=t2; v->open=1; return; }
    if(v->open){ uint X=getq(r,v->el)^getq(r,v->el-32); int j=X?(int)clz(X):0; j=min(j,3); v->ex=v->el+j; v->fe=(v->pf+j)&31; v->open=0; }
    int s=t1-32; { uint X=getq(r,s-32)^getq(r,s); uint low=X&(0u-X); int ext=X?31-(int)clz(low):0; s-=min(ext,31); }
    int gap=s-v->ex,turn=(ndir-v->dir)&3,reg=0; if(v->dir>=0&&gap>=0&&gap<=448) reg=libHas(lib,wordHashQ(r,v->ex,gap,turn));
    int sreg=reg;
    if(!reg&&v->dir>=0&&gap>=0&&gap<=460&&(turn==3||turn==0)){ int fs=(ph-(t1-32-s))&31; if(((PH_L>>v->fe)&1u)&&((PH_E>>fs)&1u)) reg=1; else if(turn==3&&v->fe==22&&fs==29) reg=1; }
    if(!sreg) v->cl=0; else if(turn==3){ v->cl++; if(t1>dmin&&v->cl>v->clb) v->clb=v->cl; }
    if(!reg) v->cc=0; else if(turn==3){ v->cc++; if(t1>dmin){ if(v->cc>v->ccb) v->ccb=v->cc; if(!v->cn) v->cA=t1; v->cB=t1; v->cn++; } }
    if(!(sreg||(reg&&gap<=200))) v->tc=0; else if(turn==3){ v->tc++; if(t1>dmin&&v->tc>v->tcb) v->tcb=v->tc; }
    v->lreg=reg; v->dir=ndir; v->el=t2; v->pf=(ph+t2-t1)&31; v->open=1; }
// wall windows inside the last 32 turns: k1 = age of the first match, k2 = age of the last match, i1 = table index; k1=-1 if none
#define FINDW(S,h,k1,k2,i1) { k1=-1; while(h){ int k=31-(int)clz(h); uint W=(uint)(S>>k),i=(W*HM)>>27; if(HTl[i]==W){ k1=k; i1=i; break; } h^=1u<<k; } k2=k1; if(k1>=0) while(h){ uint lb=h&(0u-h); int k=31-(int)clz(lb); if(k==k1) break; uint W=(uint)(S>>k); if(HTl[(W*HM)>>27]==W){ k2=k; break; } h^=lb; } }
#define BUFN 256
#define FLUSH { if(nb){ int ps=atomic_add(cnt,nb); for(int i=0;i<nb;i++) if(ps+i<maxc){ uint z=buf[i]; chd[2*(ps+i)]=(uint)sb+(z>>18); chd[2*(ps+i)+1]=(z&4095u)|(((z>>12)&63u)<<12); } nb=0; } }
#define REC(xx,tt_) { buf[nb++]=((y&63u)<<6)|(((xx)^off)&63u)|((uint)((tt_)-c0)<<12); if(nb==BUFN) FLUSH }
__kernel void base3(__global const int*par,__global const int*hiB,__global const uint*lib,__global uint*snap,volatile __global int*cnt,int maxc,int maxs,__global uint*chd,__local ulong*G,__local ulong*V,__local uint*HTl){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; barrier(CLK_LOCAL_MEM_FENCE); int id=(int)get_global_id(0); __global const int*q=par+id*16; int k=q[0]; if(k<=0) return; __local ulong*g=G+l*64,*vis=V+l*64; uint r[RW],buf[BUFN]; int nb=0,ylo=32,yhi=32;
    int lo0=max(q[15],0),hi=hiB[id],c0=lo0&~63,ns=(hi>>6)-(lo0>>6)+1; if(ns<=0) return; int sb=atomic_add(cnt+1,ns);
    for(int i=0;i<64;i++){g[i]=0;vis[i]=0;} for(int i=0;i<RW;i++) r[i]=0x55555555u; for(int i=0;i<k;i++){ uint c=(uint)q[1+i]; g[c>>6]|=((ulong)1)<<(c&63u); ylo=min(ylo,(int)(c>>6)); yhi=max(yhi,(int)(c>>6)); }
    uint X1=31u,y=32u,n2=2u,prev=0x55555555u,off=0; int left=k,t=0; RV v; v.el=v.ex=-100000; v.dir=-1; v.open=0;v.lreg=0;v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    while(t<=hi){
        if((t&63)==0&&t>=c0){ int ck=sb+((t-c0)>>6); if(ck<maxs){ __global uint*S=snap+(size_t)ck*STR; for(int i=0;i<64;i+=4){ ulong4 z=vload4(0,g+i); if(off) z=rotate(z,(ulong4)(32)); vstore8(as_uint8(z),0,S+2*i); } for(int i=0;i<31;i++) S[129+i]=getq(r,t-992+32*i); S[128]=0u; S[160]=((y&63u)<<6)|(((X1+1u)^off)&63u); S[161]=n2?0x40u:0xC0u; S[162]=(uint)(v.el-t); S[163]=(uint)(v.ex-t); S[164]=(uint)((v.dir&255)|(v.open<<8)|(v.lreg<<9)); S[165]=(uint)(v.cc|(v.cl<<8)|(v.pf<<16)|(v.fe<<24)); S[166]=(uint)id; S[167]=(uint)(ylo+4096)|((uint)(yhi+4096)<<16); S[168]=(uint)t; } }
        uint acc=0; int in=t+32>lo0;
        for(int c=0;c<16;c++){ if((c&7)==0&&X1-8u>45u){ for(int i=0;i<64;i++){ g[i]=rotate(g[i],(ulong)32); vis[i]=rotate(vis[i],(ulong)32); } X1=((X1+1u)^32u)-1u; off^=32u; }
            ulong row=g[y&63u],vr=vis[y&63u]; uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; ulong M=((ulong)3)<<(X1+(e2>>1)); ulong fr=M&~vr; acc=(acc<<2)|(n3&2u)|(tt&1u); g[y&63u]=row^M;
            if(fr){ vis[y&63u]=vr|M; if(left||in){ int ta=t+2*c; if((fr>>(X1+1u))&1u){ if(n3&2u) left--; else if(!left&&ta>=lo0&&ta<=hi) REC(X1+1u,ta) } if((fr>>(X1+e2))&1u){ if(tt&1u) left--; else if(!left&&ta+1>=lo0&&ta+1<=hi) REC(X1+e2,ta+1) } } }
            n2=((tt<<1)^e2^2u)&2u; ylo=min(ylo,(int)y); yhi=max(yhi,(int)y); X1+=e2-1u; y+=n2-1u; }
        r[(t>>5)&(RW-1)]=acc; t+=32; ulong S=((ulong)prev<<32)|acc; prev=acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3; rvEventQ(&v,r,lib,t-k1,t-k2,(hd+HO[i1])&3,(int)HPH[i1],-1000000); } }
    } FLUSH }
#define QN 12
#define EVALQ { for(int i=0;i<nq;i++) rvEventQ(&v,r,lib,qa[i],qb[i],qc[i]&3,qc[i]>>2,d); nq=0; }
__kernel void leaf3(__global const uint*snap,__global const uint*chd,__global const uint*lib,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,__local ulong*G,__local uint*HTl,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); __local ulong*g=G+l*64; uint r[RW]; int qa[QN],qb[QN],qc[QN]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0,nq=0,wel=0,wdir=-1,loose=0,cand=0,nd=0; uint X1=0,y=0,n2=0,prev=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&(T>dl||T+tc>TE_)){ int lng=(T+tc>TE_); if(cand||lng){ EVALQ if(v.cn>0||lng){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=v.cn|(v.clb<<16); O[4]=v.ccb; O[5]=v.cA+tc; O[6]=v.cB+tc; O[7]=lng?-(T+tc):(T+tc); } } } act=0; }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*STR;
                for(int i=0;i<64;i+=4){ uint8 q=vload8(0,S+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[cell>>6]|=((ulong)1)<<(cell&63); for(int i=0;i<32;i+=8) vstore8(vload8(0,S+128+i),0,r+(RW-32)+i); uint8 z=vload8(0,S+160); X1=(z.s0&63u)-1u; y=(z.s0>>6)&63u; n2=headOf(z.s1)==0?2u:0u; prev=r[RW-1]; v.el=(int)z.s2; v.ex=(int)z.s3; { uint f=z.s4; int dd=(int)(f&255u); v.dir=dd>3?-1:dd; v.open=(f>>8)&1u; v.lreg=(f>>9)&1u; } v.cc=(int)(z.s5&0xFFu); v.cl=(int)((z.s5>>8)&0xFFu); v.clb=0; v.pf=(int)((z.s5>>16)&31u); v.fe=(int)((z.s5>>24)&31u); par=(int)z.s6; tc=(int)S[168]; v.ccb=0;v.cn=0;v.cA=v.cB=0; T=0; dl=d+GF; act=1; nq=0; cand=0; wel=v.el; wdir=v.dir; loose=v.lreg; } }
        if(T<=dl&&T+tc<=TE_){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=g[y&63u]; MAC MAC MAC MAC MAC MAC MAC MAC }
            r[(T>>5)&(RW-1)]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc;
            if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=T-k1,t2=T-k2;
                if(wdir==dr&&t1-wel<=6&&nq>0) qb[nq-1]=t2;
                else { if(!(wdir==dr&&t1-wel<=6)){ int tn=(dr-wdir)&3,gp=t1-32-wel; loose=(wdir>=0&&gp<=460&&TOK(tn)); if(wdir>=0&&gp<=500&&tn==3&&t1>d) cand=1; } if(nq==0) nd=v.dir>=0?max(v.el-40,t1-640):t1-128; qa[nq]=t1; qb[nq]=t2; qc[nq]=dr|((int)HPH[i1]<<2); nq++; }
                wel=t2; wdir=dr; if(wel>d) dl=wel+(loose?GR_:GA_); } }
            if(nq&&(nq==QN||T-nd>32*RW-128)) EVALQ } }
    } }
__kernel void leaf4(__global const uint*snap,__global const uint*chd,__global const uint*lib,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,int MC,int LT,__local ulong*G,__local uint*HTl,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); __local ulong*g=G+l*64; uint r[RW]; int qa[QN],qb[QN],qc[QN]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0,nq=0,wel=0,wdir=-1,loose=0,cand=0,nd=0,lk=0,lkm=0,lA=0,lB=0,fk=0,fkm=0,tpc=-100000; uint X1=0,y=0,n2=0,prev=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&(T>dl||T+tc>TE_)){ int lng=(T+tc>TE_); if(cand||lng||lkm>=LT){ EVALQ if((v.cn>0&&v.ccb>=MC)||(lng&&(EXO||lkm>=4))||lkm>=LT){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=min(v.cn,255)|(min(lkm,255)<<8)|(min(v.clb,255)<<16)|(min(v.tcb,127)<<24); O[4]=v.ccb; O[5]=(v.cn?v.cA:lA)+tc; O[6]=(v.cn?v.cB:lB)+tc; O[7]=lng?-(T+tc):(T+tc); } } } act=0; }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*STR;
                for(int i=0;i<64;i+=4){ uint8 q=vload8(0,S+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[cell>>6]|=((ulong)1)<<(cell&63); for(int i=0;i<32;i+=8) vstore8(vload8(0,S+128+i),0,r+(RW-32)+i); uint8 z=vload8(0,S+160); X1=(z.s0&63u)-1u; y=(z.s0>>6)&63u; n2=headOf(z.s1)==0?2u:0u; prev=r[RW-1]; v.el=(int)z.s2; v.ex=(int)z.s3; { uint f=z.s4; int dd=(int)(f&255u); v.dir=dd>3?-1:dd; v.open=(f>>8)&1u; v.lreg=(f>>9)&1u; } v.cc=(int)(z.s5&0xFFu); v.cl=(int)((z.s5>>8)&0xFFu); v.clb=0; v.pf=(int)((z.s5>>16)&31u); v.fe=(int)((z.s5>>24)&31u); par=(int)z.s6; tc=(int)S[168]; v.ccb=0;v.cn=0;v.cA=v.cB=0; v.tc=v.tcb=0; T=0; dl=d+GF; act=1; nq=0; cand=0; lk=0; lkm=0; lA=lB=0; fk=fkm=0; tpc=-100000; wel=v.el; wdir=v.dir; loose=v.lreg; } }
        if(T<=dl&&T+tc<=TE_){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=g[y&63u]; MAC MAC MAC MAC MAC MAC MAC MAC }
            r[(T>>5)&(RW-1)]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc;
            if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=T-k1,t2=T-k2;
                if(wdir==dr&&t1-wel<=6&&nq>0) qb[nq-1]=t2;
                else { if(!(wdir==dr&&t1-wel<=6)){ int tn=(dr-wdir)&3,gp=t1-32-wel; loose=(wdir>=0&&gp<=460&&TOK(tn)); if(wdir>=0&&gp<=500&&tn==3&&t1>d) cand=1; lk=loose?lk+TCN(tn):0; if(loose){ if(tn==3){ fk=(t1-tpc<=300)?fk+1:1; tpc=t1; } } else fk=0; if(t1>d){ fkm=max(fkm,fk); lkm=max(lkm,lk); if(loose&&tn==3){ if(!lA) lA=t1; lB=t1; } } } if(nq==0) nd=v.dir>=0?max(v.el-40,t1-640):t1-128; qa[nq]=t1; qb[nq]=t2; qc[nq]=dr|((int)HPH[i1]<<2); nq++; }
                wel=t2; wdir=dr; if(wel>d) dl=wel+(loose?GR_:GA_); } }
            if(nq&&(nq==QN||T-nd>32*RW-128)) EVALQ } }
    } }

#define ADR(a) ((__local ulong*)(size_t)(lb|((uint)(a)&248u)))
// rows are taken modulo 32; ya = 8*row (not reduced); a board whose rows span 32 or more goes to the redo list and is run by leaf4
#ifndef SPEC5
#define SPEC5 0
#endif
#if SPEC5
#define MAC5 { ulong up=*ADR(ya+8),dn=*ADR(ya-8); uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); *ADR(ya)=row^(((ulong)3)<<(X1+(e2>>1))); ylo=min(ylo,ya); yhi=max(yhi,ya); X1+=e2-1u; ya+=8*(int)n2-8; row=n2?up:dn; }
#else
#define MAC5 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); *ADR(ya)=row^(((ulong)3)<<(X1+(e2>>1))); ylo=min(ylo,ya); yhi=max(yhi,ya); X1+=e2-1u; ya+=8*(int)n2-8; row=*ADR(ya); }
#endif
__kernel void leaf5(__global const uint*snap,__global const uint*chd,__global const uint*lib,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,int MC,__local ulong*G,__local uint*HTl,volatile __local int*lc,__global uint*redo){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(((uint)(size_t)G+255u)&~255u)+(uint)l*256u; __local ulong*g=(__local ulong*)(size_t)lb; int ya=0,ylo=0,yhi=0; uint r[RW]; int qa[QN],qb[QN],qc[QN]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0,nq=0,wel=0,wdir=-1,loose=0,cand=0,nd=0,lk=0,lkm=0; uint X1=0,n2=0,prev=0,mck=0,mcw=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&(T>dl||T+tc>TE_)){ int lng=(T+tc>TE_); if(cand||lng||lkm>=8){ EVALQ if((v.cn>0&&v.ccb>=MC)||(lng&&(EXO||lkm>=4))||lkm>=8){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=min(v.cn,255)|(min(lkm,255)<<8)|(v.clb<<16); O[4]=v.ccb; O[5]=v.cA+tc; O[6]=v.cB+tc; O[7]=lng?-(T+tc):(T+tc); } } } act=0; }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; mck=ck; mcw=cw; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*STR;
                for(int i=0;i<32;i+=4){ uint8 q=vload8(0,S+2*i)|vload8(0,S+64+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[(cell>>6)&31]|=((ulong)1)<<(cell&63); { uint yr=S[167]; ylo=8*((int)(yr&0xFFFFu)-4096); yhi=8*((int)(yr>>16)-4096); } for(int i=0;i<32;i+=8) vstore8(vload8(0,S+128+i),0,r+(RW-32)+i); uint8 z=vload8(0,S+160); X1=(z.s0&63u)-1u; ya=(int)((z.s0>>6)&63u)*8; n2=headOf(z.s1)==0?2u:0u; prev=r[RW-1]; v.el=(int)z.s2; v.ex=(int)z.s3; { uint f=z.s4; int dd=(int)(f&255u); v.dir=dd>3?-1:dd; v.open=(f>>8)&1u; v.lreg=(f>>9)&1u; } v.cc=(int)(z.s5&0xFFu); v.cl=(int)((z.s5>>8)&0xFFu); v.clb=0; v.pf=(int)((z.s5>>16)&31u); v.fe=(int)((z.s5>>24)&31u); par=(int)z.s6; tc=(int)S[168]; v.ccb=0;v.cn=0;v.cA=v.cB=0; T=0; dl=d+GF; act=1; nq=0; cand=0; lk=0; lkm=0; wel=v.el; wdir=v.dir; loose=v.lreg; } }
        if(act&&T<=dl&&T+tc<=TE_){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<32;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=*ADR(ya); MAC5 MAC5 MAC5 MAC5 MAC5 MAC5 MAC5 MAC5 }
            r[(T>>5)&(RW-1)]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc;
            if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=T-k1,t2=T-k2;
                if(wdir==dr&&t1-wel<=6&&nq>0) qb[nq-1]=t2;
                else { if(!(wdir==dr&&t1-wel<=6)){ int tn=(dr-wdir)&3,gp=t1-32-wel; loose=(wdir>=0&&gp<=460&&TOK(tn)); if(wdir>=0&&gp<=500&&tn==3&&t1>d) cand=1; lk=loose?lk+TCN(tn):0; if(t1>d) lkm=max(lkm,lk); } if(nq==0) nd=v.dir>=0?max(v.el-40,t1-640):t1-128; qa[nq]=t1; qb[nq]=t2; qc[nq]=dr|((int)HPH[i1]<<2); nq++; }
                wel=t2; wdir=dr; if(wel>d) dl=wel+(loose?GR_:GA_); } }
            if(nq&&(nq==QN||T-nd>32*RW-128)) EVALQ }
            if(yhi-ylo>=256){ int o=atomic_inc(nout+1); redo[2*o]=mck; redo[2*o+1]=mcw; act=0; } }
    } }

// ================================================================ version 6: compact snapshots (104 words)
// 0..63 32 rows (row y stored at y mod 32), 64..94 last 992 turns, 95 x | (y+4096)<<6, 96 n2 | dir<<2 | open<<5 | loose<<6 | phase<<8, 97 end of last wall - t, 99 parent, 100 row range, 101 t
#define ST6 104
#define BUF6 384
#define FLUSH6 { if(nb){ int ps=atomic_add(cnt,nb); for(int i=0;i<nb;i++) if(ps+i<maxc){ uint z=buf[i]; chd[2*(ps+i)]=(uint)sb+(z>>18); chd[2*(ps+i)+1]=(z&4095u)|(((z>>12)&63u)<<12); } nb=0; } }
#define REC6(xx,tt_) { buf[nb++]=(((uint)y&63u)<<6)|(((xx)^off)&63u)|((uint)((tt_)-c0)<<12); if(nb==BUF6) FLUSH6 }
#define GA6(a) ((__local ulong*)(size_t)(lb|((uint)(a)&248u)))
#define VA6(a) ((__local ulong*)(size_t)(vb|((uint)(a)&248u)))
__kernel void base6(__global const char*par,__global uint*snap,volatile __global int*cnt,int maxc,int maxs,__global uint*chd,__global int*bad,__local ulong*G,__local ulong*V,__local uint*HTl){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; barrier(CLK_LOCAL_MEM_FENCE); int id=(int)get_global_id(0); __global const char*q=par+(size_t)id*32; int k=q[4]; if(k<=0) return; __global const short*qs=(__global const short*)q;
    uint lb=(((uint)(size_t)G+255u)&~255u)+(uint)l*256u,vb=(((uint)(size_t)V+255u)&~255u)+(uint)l*256u; __local ulong*g=(__local ulong*)(size_t)lb,*vis=(__local ulong*)(size_t)vb; uint r[32],buf[BUF6]; int nb=0,y=32,ylo=32,yhi=32;
    int lo0=max((int)qs[0],0),hi=qs[1],c0=lo0&~63,ns=(hi>>6)-(lo0>>6)+1; if(ns<=0) return; int sb=atomic_add(cnt+1,ns);
    for(int i=0;i<32;i++){g[i]=0;vis[i]=0;r[i]=0x55555555u;} for(int i=0;i<k;i++){ int cy=32+q[7+2*i]; uint cx=(uint)(32+q[6+2*i]); g[cy&31]|=((ulong)1)<<(cx&63u); ylo=min(ylo,cy); yhi=max(yhi,cy); }
    uint X1=31u,n2=2u,prev=0x55555555u,off=0; int left=k,t=0,wel=-100000,wdir=-1,wpf=0,loose=0,ok=(yhi-ylo<32);
    while(t<=hi&&ok){
        if((t&63)==0&&t>=c0){ int ck=sb+((t-c0)>>6); if(ck<maxs){ __global uint*S=snap+(size_t)ck*ST6; for(int i=0;i<32;i+=4){ ulong4 z=vload4(0,g+i); if(off) z=rotate(z,(ulong4)(32)); vstore8(as_uint8(z),0,S+2*i); } for(int i=0;i<31;i++) S[64+i]=r[((t>>5)-31+i)&31]; S[95]=(((X1+1u)^off)&63u)|((uint)(y+4096)<<6); S[96]=n2|((uint)(wdir&7)<<2)|(1u<<5)|((uint)loose<<6)|((uint)wpf<<8); S[97]=(uint)(wel-t); S[99]=(uint)id; S[100]=(uint)(ylo+4096)|((uint)(yhi+4096)<<16); S[101]=(uint)t; } }
        uint acc=0; int in=t+32>lo0;
        for(int c=0;c<16;c++){ if((c&7)==0&&X1-8u>45u){ for(int i=0;i<32;i++){ g[i]=rotate(g[i],(ulong)32); vis[i]=rotate(vis[i],(ulong)32); } X1=((X1+1u)^32u)-1u; off^=32u; }
            int ya=8*y; ulong row=*GA6(ya),vr=*VA6(ya); uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; ulong M=((ulong)3)<<(X1+(e2>>1)); acc=(acc<<2)|(n3&2u)|(tt&1u); *GA6(ya)=row^M; *VA6(ya)=vr|M; ylo=min(ylo,y); yhi=max(yhi,y);
            if(left||in){ ulong fr=M&~vr; if(fr){ int ta=t+2*c; if((fr>>(X1+1u))&1u){ if(n3&2u) left--; else if(!left&&ta>=lo0&&ta<=hi) REC6(X1+1u,ta) } if((fr>>(X1+e2))&1u){ if(tt&1u) left--; else if(!left&&ta+1>=lo0&&ta+1<=hi) REC6(X1+e2,ta+1) } } }
            n2=((tt<<1)^e2^2u)&2u; X1+=e2-1u; y+=(int)n2-1; }
        r[(t>>5)&31]=acc; t+=32; ulong S=((ulong)prev<<32)|acc; prev=acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u;
        if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=t-k1,t2=t-k2; if(wdir==dr&&t1-wel<=6) wpf=(wpf+t2-wel)&31; else { int tn=(dr-wdir)&3; loose=(wdir>=0&&t1-32-wel<=460&&TOK(tn)); wpf=((int)HPH[i1]+t2-t1)&31; wdir=dr; } wel=t2; } }
        ok=(yhi-ylo<32);
    } if(ok) FLUSH6 else { int o=atomic_inc(cnt+2); bad[o]=id; } }
__kernel void leaf6(__global const uint*snap,__global const uint*chd,__global const uint*lib,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,int MC,int LT,__local ulong*G,__local uint*HTl,volatile __local int*lc,__global uint*redo){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(((uint)(size_t)G+255u)&~255u)+(uint)l*256u; __local ulong*g=(__local ulong*)(size_t)lb; int ya=0,ylo=0,yhi=0; uint r[RW]; int qa[QN],qb[QN],qc[QN]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0,nq=0,wel=0,wdir=-1,loose=0,cand=0,nd=0,lk=0,lkm=0,lA=0,lB=0,fk=0,fkm=0,tpc=-100000; uint X1=0,n2=0,prev=0,mck=0,mcw=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&(T>dl||T+tc>TE_)){ int lng=(T+tc>TE_); if(cand||lng||lkm>=LT){ EVALQ if((v.cn>0&&v.ccb>=MC)||(lng&&(EXO||lkm>=4))||lkm>=LT){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=min(v.cn,255)|(min(lkm,255)<<8)|(min(v.clb,255)<<16)|(min(v.tcb,127)<<24); O[4]=v.ccb; O[5]=(v.cn?v.cA:lA)+tc; O[6]=(v.cn?v.cB:lB)+tc; O[7]=lng?-(T+tc):(T+tc); } } } act=0; }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; mck=ck; mcw=cw; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*ST6;
                for(int i=0;i<32;i+=4){ uint8 q=vload8(0,S+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[(cell>>6)&31]|=((ulong)1)<<(cell&63); { uint yr=S[100]; ylo=8*((int)(yr&0xFFFFu)-4096); yhi=8*((int)(yr>>16)-4096); } r[RW-32]=0; for(int i=0;i<31;i++) r[RW-31+i]=S[64+i]; uint fl=S[96]; X1=(S[95]&63u)-1u; n2=fl&3u; { int dd=(int)((fl>>2)&7u); v.dir=dd>3?-1:dd; } v.open=(int)((fl>>5)&1u); v.lreg=(int)((fl>>6)&1u); v.pf=v.fe=(int)((fl>>8)&31u); v.cc=v.cl=v.clb=0; v.el=v.ex=(int)S[97]; if(v.dir<0) v.open=0; par=(int)S[99]; tc=(int)S[101]; prev=r[RW-1]; ya=8*((int)(S[95]>>6)-4096); v.ccb=0;v.cn=0;v.cA=v.cB=0; v.tc=v.tcb=0; T=0; dl=d+GF; act=1; nq=0; cand=0; lk=0; lkm=0; lA=lB=0; fk=fkm=0; tpc=-100000; wel=v.el; wdir=v.dir; loose=v.lreg; } }
        if(act&&T<=dl&&T+tc<=TE_){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<32;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=*ADR(ya); MAC5 MAC5 MAC5 MAC5 MAC5 MAC5 MAC5 MAC5 }
            r[(T>>5)&(RW-1)]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc;
            if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=T-k1,t2=T-k2;
                if(wdir==dr&&t1-wel<=6&&nq>0) qb[nq-1]=t2;
                else { if(!(wdir==dr&&t1-wel<=6)){ int tn=(dr-wdir)&3,gp=t1-32-wel; loose=(wdir>=0&&gp<=460&&TOK(tn)); if(wdir>=0&&gp<=500&&tn==3&&t1>d) cand=1; lk=loose?lk+TCN(tn):0; if(loose){ if(tn==3){ fk=(t1-tpc<=300)?fk+1:1; tpc=t1; } } else fk=0; if(t1>d){ fkm=max(fkm,fk); lkm=max(lkm,lk); if(loose&&tn==3){ if(!lA) lA=t1; lB=t1; } } } if(nq==0) nd=v.dir>=0?max(v.el-40,t1-640):t1-128; qa[nq]=t1; qb[nq]=t2; qc[nq]=dr|((int)HPH[i1]<<2); nq++; }
                wel=t2; wdir=dr; if(wel>d) dl=wel+(loose?GR_:GA_); } }
            if(nq&&(nq==QN||T-nd>32*RW-128)) EVALQ }
            if(yhi-ylo>=256){ int o=atomic_inc(nout+1); redo[2*o]=mck; redo[2*o+1]=mcw; act=0; } }
    } }
__kernel void leaf4c(__global const uint*snap,__global const uint*chd,__global const uint*lib,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,int MC,int LT,__local ulong*G,__local uint*HTl,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); __local ulong*g=G+l*64; uint r[RW]; int qa[QN],qb[QN],qc[QN]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0,nq=0,wel=0,wdir=-1,loose=0,cand=0,nd=0,lk=0,lkm=0,lA=0,lB=0,fk=0,fkm=0,tpc=-100000; uint X1=0,y=0,n2=0,prev=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&(T>dl||T+tc>TE_)){ int lng=(T+tc>TE_); if(cand||lng||lkm>=LT){ EVALQ if((v.cn>0&&v.ccb>=MC)||(lng&&(EXO||lkm>=4))||lkm>=LT){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=min(v.cn,255)|(min(lkm,255)<<8)|(min(v.clb,255)<<16)|(min(v.tcb,127)<<24); O[4]=v.ccb; O[5]=(v.cn?v.cA:lA)+tc; O[6]=(v.cn?v.cB:lB)+tc; O[7]=lng?-(T+tc):(T+tc); } } } act=0; }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*ST6;
                for(int i=0;i<64;i++) g[i]=0; { uint yr=S[100]; int a0=(int)(yr&0xFFFFu)-4096,a1=(int)(yr>>16)-4096; for(int yy=a0;yy<=a1;yy++) g[yy&63]=as_ulong(vload2(0,S+2*(yy&31))); } g[cell>>6]|=((ulong)1)<<(cell&63); r[RW-32]=0; for(int i=0;i<31;i++) r[RW-31+i]=S[64+i]; uint fl=S[96]; X1=(S[95]&63u)-1u; n2=fl&3u; { int dd=(int)((fl>>2)&7u); v.dir=dd>3?-1:dd; } v.open=(int)((fl>>5)&1u); v.lreg=(int)((fl>>6)&1u); v.pf=v.fe=(int)((fl>>8)&31u); v.cc=v.cl=v.clb=0; v.el=v.ex=(int)S[97]; if(v.dir<0) v.open=0; par=(int)S[99]; tc=(int)S[101]; prev=r[RW-1]; y=((S[95]>>6)-4096u)&63u; v.ccb=0;v.cn=0;v.cA=v.cB=0; v.tc=v.tcb=0; T=0; dl=d+GF; act=1; nq=0; cand=0; lk=0; lkm=0; lA=lB=0; fk=fkm=0; tpc=-100000; wel=v.el; wdir=v.dir; loose=v.lreg; } }
        if(T<=dl&&T+tc<=TE_){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=g[y&63u]; MAC MAC MAC MAC MAC MAC MAC MAC }
            r[(T>>5)&(RW-1)]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc;
            if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=T-k1,t2=T-k2;
                if(wdir==dr&&t1-wel<=6&&nq>0) qb[nq-1]=t2;
                else { if(!(wdir==dr&&t1-wel<=6)){ int tn=(dr-wdir)&3,gp=t1-32-wel; loose=(wdir>=0&&gp<=460&&TOK(tn)); if(wdir>=0&&gp<=500&&tn==3&&t1>d) cand=1; lk=loose?lk+TCN(tn):0; if(loose){ if(tn==3){ fk=(t1-tpc<=300)?fk+1:1; tpc=t1; } } else fk=0; if(t1>d){ fkm=max(fkm,fk); lkm=max(lkm,lk); if(loose&&tn==3){ if(!lA) lA=t1; lB=t1; } } } if(nq==0) nd=v.dir>=0?max(v.el-40,t1-640):t1-128; qa[nq]=t1; qb[nq]=t2; qc[nq]=dr|((int)HPH[i1]<<2); nq++; }
                wel=t2; wdir=dr; if(wel>d) dl=wel+(loose?GR_:GA_); } }
            if(nq&&(nq==QN||T-nd>32*RW-128)) EVALQ } }
    } }

// ================================================================ version 7: same as version 6 with all 64 rows (tall boards)
#define ST7 168
#define GA7(a) ((__local ulong*)(size_t)(lb|((uint)(a)&504u)))
#define VA7(a) ((__local ulong*)(size_t)(vb|((uint)(a)&504u)))
#define AD7(a) ((__local ulong*)(size_t)(lb+((uint)(a)&504u)))
#ifndef SPEC7
#define SPEC7 0
#endif
#if SPEC7
#define MAC7 { ulong up=*AD7(ya+8),dn=*AD7(ya-8); uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=n2?up:dn; }
#else
#define MAC7 { uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; n2=((tt<<1)^e2^2u)&2u; acc=(acc<<2)|(n3&2u)|(tt&1u); *AD7(ya)=row^(((ulong)3)<<(X1+(e2>>1))); X1+=e2-1u; ya+=8*(int)n2-8; row=*AD7(ya); }
#endif
__kernel void base7(__global const char*par,__global uint*snap,volatile __global int*cnt,int maxc,int maxs,__global uint*chd,__global int*bad,__local ulong*G,__local ulong*V,__local uint*HTl){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; barrier(CLK_LOCAL_MEM_FENCE); int id=(int)get_global_id(0); __global const char*q=par+(size_t)id*32; int k=q[4]; if(k<=0) return; __global const short*qs=(__global const short*)q;
    uint lb=(((uint)(size_t)G+511u)&~511u)+(uint)l*512u,vb=(((uint)(size_t)V+511u)&~511u)+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb,*vis=(__local ulong*)(size_t)vb; uint r[32],buf[BUF6]; int nb=0,y=32,ylo=32,yhi=32;
    int lo0=max((int)qs[0],0),hi=qs[1],c0=lo0&~63,ns=(hi>>6)-(lo0>>6)+1; if(ns<=0) return; int sb=atomic_add(cnt+1,ns);
    for(int i=0;i<64;i++){g[i]=0;vis[i]=0;} for(int i=0;i<32;i++) r[i]=0x55555555u; for(int i=0;i<k;i++){ int cy=32+q[7+2*i]; uint cx=(uint)(32+q[6+2*i]); g[cy&63]|=((ulong)1)<<(cx&63u); ylo=min(ylo,cy); yhi=max(yhi,cy); }
    uint X1=31u,n2=2u,prev=0x55555555u,off=0; int left=k,t=0,wel=-100000,wdir=-1,wpf=0,loose=0,ok=1;
    while(t<=hi&&ok){
        if((t&63)==0&&t>=c0){ int ck=sb+((t-c0)>>6); if(ck<maxs){ __global uint*S=snap+(size_t)ck*ST7; for(int i=0;i<64;i+=4){ ulong4 z=vload4(0,g+i); if(off) z=rotate(z,(ulong4)(32)); vstore8(as_uint8(z),0,S+2*i); } for(int i=0;i<31;i++) S[128+i]=r[((t>>5)-31+i)&31]; S[159]=(((X1+1u)^off)&63u)|((uint)(y+4096)<<6); S[160]=n2|((uint)(wdir&7)<<2)|(1u<<5)|((uint)loose<<6)|((uint)wpf<<8); S[161]=(uint)(wel-t); S[163]=(uint)id; S[164]=(uint)(ylo+4096)|((uint)(yhi+4096)<<16); S[165]=(uint)t; } }
        uint acc=0; int in=t+32>lo0;
        for(int c=0;c<16;c++){ if((c&7)==0&&X1-8u>45u){ for(int i=0;i<64;i++){ g[i]=rotate(g[i],(ulong)32); vis[i]=rotate(vis[i],(ulong)32); } X1=((X1+1u)^32u)-1u; off^=32u; }
            int ya=8*y; ulong row=*GA7(ya),vr=*VA7(ya); uint n3=(uint)(row>>X1); uint e2=(n3^n2)&2u; uint tt=n3>>e2; ulong M=((ulong)3)<<(X1+(e2>>1)); acc=(acc<<2)|(n3&2u)|(tt&1u); *GA7(ya)=row^M; *VA7(ya)=vr|M; ylo=min(ylo,y); yhi=max(yhi,y);
            if(left||in){ ulong fr=M&~vr; if(fr){ int ta=t+2*c; if((fr>>(X1+1u))&1u){ if(n3&2u) left--; else if(!left&&ta>=lo0&&ta<=hi) REC6(X1+1u,ta) } if((fr>>(X1+e2))&1u){ if(tt&1u) left--; else if(!left&&ta+1>=lo0&&ta+1<=hi) REC6(X1+e2,ta+1) } } }
            n2=((tt<<1)^e2^2u)&2u; X1+=e2-1u; y+=(int)n2-1; }
        r[(t>>5)&31]=acc; t+=32; ulong S=((ulong)prev<<32)|acc; prev=acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u;
        if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=t-k1,t2=t-k2; if(wdir==dr&&t1-wel<=6) wpf=(wpf+t2-wel)&31; else { int tn=(dr-wdir)&3; loose=(wdir>=0&&t1-32-wel<=460&&TOK(tn)); wpf=((int)HPH[i1]+t2-t1)&31; wdir=dr; } wel=t2; } }
    } if(ok) FLUSH6 else { int o=atomic_inc(cnt+2); bad[o]=id; } }
__kernel void leaf7(__global const uint*snap,__global const uint*chd,__global const uint*lib,int N,__global int*out,volatile __global int*nout,int maxo,int GF,int GA_,int GR_,int TE_,int MC,int LT,__local ulong*G,__local uint*HTl,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l<32) HTl[l]=HT0[l]; if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int ya=0,ylo=0,yhi=0; uint r[RW]; int qa[QN],qb[QN],qc[QN]; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,dl=0,tc=0,d=0,par=0,cell=0,nq=0,wel=0,wdir=-1,loose=0,cand=0,nd=0,lk=0,lkm=0,lA=0,lB=0,fk=0,fkm=0,tpc=-100000; uint X1=0,n2=0,prev=0,mck=0,mcw=0; RV v; v.el=v.ex=0;v.dir=-1;v.open=v.lreg=v.cc=v.ccb=v.cn=v.cA=v.cB=0;v.pf=v.fe=0;v.cl=v.clb=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act&&(T>dl||T+tc>TE_)){ int lng=(T+tc>TE_); if(cand||lng||lkm>=LT){ EVALQ if((v.cn>0&&v.ccb>=MC)||(lng&&(EXO||lkm>=4))||lkm>=LT){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=min(v.cn,255)|(min(lkm,255)<<8)|(min(v.clb,255)<<16)|(min(v.tcb,127)<<24); O[4]=v.ccb; O[5]=(v.cn?v.cA:lA)+tc; O[6]=(v.cn?v.cB:lB)+tc; O[7]=lng?-(T+tc):(T+tc); } } } act=0; }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; mck=ck; mcw=cw; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*ST7;
                for(int i=0;i<64;i+=4){ uint8 q=vload8(0,S+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[(cell>>6)&63]|=((ulong)1)<<(cell&63); { uint yr=S[164]; ylo=8*((int)(yr&0xFFFFu)-4096); yhi=8*((int)(yr>>16)-4096); } r[RW-32]=0; for(int i=0;i<31;i++) r[RW-31+i]=S[128+i]; uint fl=S[160]; X1=(S[159]&63u)-1u; n2=fl&3u; { int dd=(int)((fl>>2)&7u); v.dir=dd>3?-1:dd; } v.open=(int)((fl>>5)&1u); v.lreg=(int)((fl>>6)&1u); v.pf=v.fe=(int)((fl>>8)&31u); v.cc=v.cl=v.clb=0; v.el=v.ex=(int)S[161]; if(v.dir<0) v.open=0; par=(int)S[163]; tc=(int)S[165]; prev=r[RW-1]; ya=8*((int)(S[159]>>6)-4096); v.ccb=0;v.cn=0;v.cA=v.cB=0; v.tc=v.tcb=0; T=0; dl=d+GF; act=1; nq=0; cand=0; lk=0; lkm=0; lA=lB=0; fk=fkm=0; tpc=-100000; wel=v.el; wdir=v.dir; loose=v.lreg; } }
        if(act&&T<=dl&&T+tc<=TE_){ for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 }
            r[(T>>5)&(RW-1)]=acc; T+=32; ulong S=((ulong)prev<<32)|acc; ulong Y=S^(S>>16); Y&=Y>>1; Y&=Y>>2; Y&=Y>>4; Y&=Y>>8; uint h=(uint)Y&0x11111111u; prev=acc;
            if(h){ int k1,k2; uint i1=0; FINDW(S,h,k1,k2,i1) if(k1>=0){ int hd=((n2?0:2)+2*(int)popcount(acc&((1u<<k1)-1u)))&3,dr=(hd+HO[i1])&3,t1=T-k1,t2=T-k2;
                if(wdir==dr&&t1-wel<=6&&nq>0) qb[nq-1]=t2;
                else { if(!(wdir==dr&&t1-wel<=6)){ int tn=(dr-wdir)&3,gp=t1-32-wel; loose=(wdir>=0&&gp<=460&&TOK(tn)); if(wdir>=0&&gp<=500&&tn==3&&t1>d) cand=1; lk=loose?lk+TCN(tn):0; if(loose){ if(tn==3){ fk=(t1-tpc<=300)?fk+1:1; tpc=t1; } } else fk=0; if(t1>d){ fkm=max(fkm,fk); lkm=max(lkm,lk); if(loose&&tn==3){ if(!lA) lA=t1; lB=t1; } } } if(nq==0) nd=v.dir>=0?max(v.el-40,t1-640):t1-128; qa[nq]=t1; qb[nq]=t2; qc[nq]=dr|((int)HPH[i1]<<2); nq++; }
                wel=t2; wdir=dr; if(wel>d) dl=wel+(loose?GR_:GA_); } }
            if(nq&&(nq==QN||T-nd>32*RW-128)) EVALQ }
 }
    } }

// ================================================================ universal detector: share of time spent on ANY regular wall (no assumption on wall, corners or shape)
// a 32-step block counts if its turns repeat the turns p steps earlier for p = 20 24 30 32 44 48. best = largest count in 48 consecutive blocks.
#define SHB(p) ((p)<32 ? ((acc>>(p))|(p1<<(32-(p)))) : (p)==32 ? p1 : ((p1>>((p)&31))|(p2<<(32-((p)&31)))))
__kernel void leafu(__global const uint*snap,__global const uint*chd,int N,__global int*out,volatile __global int*nout,int maxo,int G1,int TE_,int LT,__local ulong*G,volatile __local int*lc){
    int l=(int)get_local_id(0); if(l==0) lc[0]=0; barrier(CLK_LOCAL_MEM_FENCE); uint lb=(uint)(size_t)G+(uint)l*512u; __local ulong*g=(__local ulong*)(size_t)lb; int wgi=(int)get_group_id(0),nwg=(int)get_num_groups(0); int rs=(int)(((long)N*wgi)/nwg),re=(int)(((long)N*(wgi+1))/nwg); int act=0,T=0,tc=0,d=0,par=0,cell=0,best=0,bt=0,ya=0; uint X1=0,n2=0,p1=0,p2=0; ulong hist=0;
    for(int it=0;;it++){
        if((it&3)==0){
            if(act){ int age=T-d,cnt=(int)popcount(hist&0xFFFFFFFFFFFFul),lng=(T+tc>TE_); int stop=lng||(age>=G1&&best<3)||(age>=2*G1&&cnt<4)||(age>=3*G1&&cnt<5); if(stop){ if(best>=LT){ int o=atomic_inc(nout); if(o<maxo){ __global int*O=out+(size_t)o*8; O[0]=par; O[1]=cell; O[2]=tc+d; O[3]=best; O[4]=best; O[5]=bt+tc; O[6]=cnt; O[7]=lng?-(T+tc):(T+tc); } } act=0; } }
            if(!act){ int id=rs+atomic_inc(lc); if(id>=re) break; uint ck=chd[2*id],cw=chd[2*id+1]; cell=(int)(cw&4095u); d=(int)(cw>>12); __global const uint*S=snap+(size_t)ck*ST7;
                for(int i=0;i<64;i+=4){ uint8 q=vload8(0,S+2*i); g[i]=as_ulong(q.s01); g[i+1]=as_ulong(q.s23); g[i+2]=as_ulong(q.s45); g[i+3]=as_ulong(q.s67); } g[(cell>>6)&63]|=((ulong)1)<<(cell&63); p1=S[128+30]; p2=S[128+29]; uint fl=S[160]; X1=(S[159]&63u)-1u; n2=fl&3u; par=(int)S[163]; tc=(int)S[165]; ya=8*((int)(S[159]>>6)-4096); T=0; hist=0; best=0; bt=0; act=1; } }
        { for(int hf=0;hf<2;hf++){ uint acc=0;
            for(int c=0;c<2;c++){ if(X1-8u>45u){ for(int i=0;i<64;i++) g[i]=rotate(g[i],(ulong)32); X1=((X1+1u)^32u)-1u; } ulong row=*AD7(ya); MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 MAC7 }
            T+=32; int m=(acc==SHB(20))|(acc==SHB(24))|(acc==SHB(30))|(acc==SHB(32))|(acc==SHB(44))|(acc==SHB(48)); hist=(hist<<1)|(ulong)m; p2=p1; p1=acc; if(m&&T>d){ int c48=(int)popcount(hist&0xFFFFFFFFFFFFul); if(c48>best){ best=c48; bt=T; } } } }
    } }
