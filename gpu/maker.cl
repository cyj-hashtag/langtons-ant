// maker: systematic search (depth first, undoing steps with the reversed ant) for a right end of the curtain that rebuilds itself DXS columns to the right and 4 rows lower.
// Real left tip at column TIP; columns TIP..-1 are the clean line, columns >= 0 are unknown (branched on when first read). Board 32 columns (bit = x+9) x 32 rows (index y+11). Defines: DXS RR DD UU NA NB TM TIP PL
#define B(x) (1u<<((x)+9))
inline int px(int p){ return (p&31)-9; }
__constant int DXA[4]={0,1,0,-1}; __constant int DYA[4]={1,0,-1,0};
__kernel void mk(__global const ulong*J,int NJ,__global volatile int*next,__global volatile int*nrec,__global ulong*rec,int RMAX,__global volatile uint*hl,__global volatile uint*hn,__local uint2*G,__local uint*LV){
    int l=(int)get_local_id(0); __local uint2*g=G+l*32; __local uint*lv=LV+l*64; int job=-1,x=0,y=0,h=0,T=0,k=0,stage=0,Ts=0,lim=0; ulong gs=0; bool fwd=true,run=false; uint nodes=0; const uint ideal=(B(-1)|(B(-1)-1u))&~(B(TIP)-1u);   // columns TIP..-1
    const uint blankcol=(RR-DXS>=22)?0u:~((B(RR-DXS+1))-1u);
    for(;;){
        if(!run){ job=atomic_inc(next); if(job>=NJ) break; for(int r=0;r<32;r++){ int yy=r-11; g[r]=(uint2)(yy==0?ideal:0u,(yy<=3-DD)?0xFFFFFFFFu:((B(0)-1u)|blankcol)); } g[10].x|=B(TIP)|B(TIP+1);
#ifdef CHAIN
            for(int r=0;r<32;r++){ int yy=r-11; if(yy<=3-DD) g[r].x|=B(CHAIN+(((-yy)>>1)&1)); }   // control: a ready-made chain on the ground ahead
#endif
            x=TIP+1; y=-1; h=2; T=0; k=0; stage=0; lim=NA; gs=J[job]; fwd=true; run=true; }
        if(fwd){
            uint2 w=g[y+11]; uint b=B(x); if(!(w.y&b)){ if(k>=lim){ fwd=false; continue; } uint c=(k<PL)?(uint)((gs>>k)&1ul):0u; if(k>=PL){ gs&=~(1ul<<k); nodes++; } lv[k]=(uint)((y+11)*32+x+9)|((uint)T<<10); k++; w.y|=b; if(c) w.x|=b; }
            uint c=(w.x&b)?1u:0u; w.x^=b; g[y+11]=w; h=(h+(c?3:1))&3; x+=(h&1)?2-h:0; y+=(h&1)?0:1-h; T++;
            if(!stage&&x<=TIP+1&&T>60){ stage=1; Ts=T; lim=min(k+NB,62); }
            if(x>RR||x<TIP-1||y<-DD||y>UU||T>TM){ fwd=false; continue; }
            if(x==TIP+1&&y==-5&&h==2&&stage&&T>Ts+20){ atomic_inc(hl+min(k,63)); bool ok=true; const uint cm=((DXS>0?B(DXS):B(0))-1u)&~(B(TIP+2)-1u); for(int r=0;r<32&&ok;r++){ uint2 v=g[r]; uint want=(r==7)?cm:0u; if((v.x^want)&v.y&cm) ok=false; if(r==7&&(v.y&cm)!=cm) ok=false; }
                for(int i=0;i<k&&ok;i++){ int p=(int)(lv[i]&1023u); int X=(p&31),Y=p>>5; uint want=(uint)((gs>>i)&1ul),val=0u; for(int j=1;j<9;j++){ int xx=X+j*DXS,yy=Y-4*j; if(xx>31||yy<0) break; uint2 v=g[yy]; if(v.y&(1u<<xx)){ val=(v.x>>xx)&1u; break; } } if(val!=want) ok=false; }
                if(ok){ int n=atomic_inc(nrec); if(n<RMAX){ rec[2*n]=gs; rec[2*n+1]=(ulong)k; } } fwd=false; continue; }
        } else {
            if(k<=PL){ run=false; continue; } uint e=lv[k-1]; int Tt=(int)(e>>10);
            if(T==Tt){ uint2 w=g[y+11]; uint b=B(x); if(!((gs>>(k-1))&1ul)){ gs|=1ul<<(k-1); w.x|=b; g[y+11]=w; fwd=true; } else { gs&=~(1ul<<(k-1)); w.x&=~b; w.y&=~b; g[y+11]=w; k--; } }
            else { x-=(h&1)?2-h:0; y-=(h&1)?0:1-h; uint2 w=g[y+11]; uint b=B(x); w.x^=b; g[y+11]=w; uint c=(w.x&b)?1u:0u; h=(h+(c?1:3))&3; T--; if(stage&&T<Ts){ stage=0; lim=NA; } }
        } }
    atomic_add(hn,nodes>>8); }
