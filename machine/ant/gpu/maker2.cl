// maker2: same search as maker.cl, forward and backward steps share one code path. Board 32 columns (bit = x+9) x 32 rows (index y+11); level entry = position (10 bits) | step (12 bits) << 10 | guess << 31
#define B(x) (1u<<((x)+9))
#ifndef IT
#define IT 256
#endif
__kernel void mk(__global const ulong*J,int NJ,__global volatile int*next,__global volatile int*nrec,__global ulong*rec,int RMAX,__global volatile uint*hl,__global volatile uint*hn,__local uint2*G,__local uint*LV){
    int l=(int)get_local_id(0); __local uint2*g=G+l*32; __local uint*lv=LV+l*64; int r=0,h=0,T=0,k=0,Ts=0,lim=0; uint X=0,top=0; bool fwd=true,run=true,stage=false; uint nodes=0; const uint ideal=(B(-1)|(B(-1)-1u))&~(B(TIP)-1u); const uint blankcol=(RR-DXS>=22)?0u:~((B(RR-DXS+1))-1u); ulong gs=0; int job; bool need=true;
    // X = x+9, r = y+11
    for(;;){
        if(need){ job=atomic_inc(next); if(job>=NJ) break; need=false; for(int i=0;i<32;i++){ int yy=i-11; g[i]=(uint2)(yy==0?ideal:0u,(yy<=3-DD)?0xFFFFFFFFu:((B(0)-1u)|blankcol)); } g[10].x|=B(TIP)|B(TIP+1);
#ifdef CHAIN
            for(int i=0;i<32;i++){ int yy=i-11; if(yy<=3-DD) g[i].x|=B(CHAIN+(((-yy)>>1)&1)); }
#endif
            X=TIP+10; r=10; h=2; T=0; k=0; stage=false; lim=NA; gs=J[job]; fwd=true;
            // replay of the beginning
            for(;;){ uint2 w=g[r]; uint b=1u<<X; if(!(w.y&b)){ if(k==PL) break; uint c=(uint)((gs>>k)&1ul); top=(uint)(r*32)+X|((uint)T<<10)|(c<<31); lv[k]=top; k++; w.y|=b; if(c) w.x|=b; } uint c=(w.x>>X)&1u; w.x^=b; g[r]=w; h=(h+1+2*(int)c)&3; X+=(h&1)?2-h:0; r+=(h&1)?0:1-h; T++; if(!stage&&(int)X<=TIP+10&&T>60){ stage=true; Ts=T; lim=min(k+NB,62); } } }
        for(int it=0;it<IT;it++){
            if(!fwd){ if(T==(int)((top>>10)&0xFFFu)){ uint2 w=g[r]; uint b=1u<<X; if(!(top>>31)){ top|=0x80000000u; lv[k-1]=top; w.x|=b; g[r]=w; fwd=true; } else { w.x&=~b; w.y&=~b; g[r]=w; k--; if(k<=PL){ need=true; break; } top=lv[k-1]; } } }
            // one step, forwards or backwards
            int hx=(h&1)?2-h:0,hy=(h&1)?0:1-h; uint cX=fwd?X:X-hx; int cr=fwd?r:r-hy; uint2 w=g[cr]; uint b=1u<<cX;
            if(fwd&&!(w.y&b)){ if(k>=lim){ fwd=false; continue; } top=(uint)(cr*32)+cX|((uint)T<<10); lv[k]=top; k++; nodes++; w.y|=b; }
            uint c=((w.x>>cX)&1u); w.x^=b; g[cr]=w; h=(h+1+2*(int)c)&3;      // forwards: white +1, black -1; backwards the square shows the flipped colour, so the same rule undoes the turn
            if(fwd){ int nx=(h&1)?2-h:0,ny=(h&1)?0:1-h; X=cX+nx; r=cr+ny; T++;
                if((int)X<=TIP+10){ if(!stage&&T>60){ stage=true; Ts=T; lim=min(k+NB,62); } if((int)X<TIP+8) fwd=false;
                    if((int)X==TIP+10&&r==6&&h==2&&stage&&T>Ts+20){ atomic_inc(hl+min(k,63)); bool ok=true; const uint cm=((DXS>0?B(DXS):B(0))-1u)&~(B(TIP+2)-1u); for(int i=0;i<32&&ok;i++){ uint2 v=g[i]; uint want=(i==7)?cm:0u; if((v.x^want)&v.y&cm) ok=false; if(i==7&&(v.y&cm)!=cm) ok=false; }
                        for(int i=0;i<k&&ok;i++){ uint e=lv[i]; int XX=(int)(e&31u),YY=(int)((e>>5)&31u); uint want=e>>31,val=0u; for(int j=1;j<9;j++){ int xx=XX+j*DXS,yy=YY-4*j; if(xx>31||yy<0) break; uint2 v=g[yy]; if(v.y&(1u<<xx)){ val=(v.x>>xx)&1u; break; } } if(val!=want) ok=false; }
                        if(ok){ int n=atomic_inc(nrec); if(n<RMAX){ ulong q=0; for(int i=0;i<k;i++) if(lv[i]>>31) q|=1ul<<i; rec[2*n]=q; rec[2*n+1]=(ulong)k; } } fwd=false; } }
                if((int)X>RR+9||r<11-DD||r>UU+11||T>TM) fwd=false; }
            else { X=cX; r=cr; T--; if(stage&&T<Ts){ stage=false; lim=NA; } }
        } }
    atomic_add(hn,nodes>>8); }
