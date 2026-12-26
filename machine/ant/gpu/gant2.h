// GPU evaluation of all one-square extensions of a list of boards
#pragma once
#include "clmin.h"
#include "../engine/wallconst.h"
#include "../engine/lib.h"
#include <string>
#include <chrono>
struct GPar{ int k; int8_t xy[9][2]; int lo,hi; };                 // lo<0: branch from right after the last square
struct GOut{ int par,cell,t0,cn,ccb,tA,tB,tend; int n()const{return cn&0xFFFF;} int strict()const{return cn>>16;} int x()const{return (cell&63)-32;} int y()const{return (cell>>6)-32;} bool alive()const{return tend<0;} };
struct GAnt{ int KV=2; double tBase=0,tLeaf=0; CL cl; clh kb,kl,kl2,bPar,bHi,bLib,bSnap,bCnt,bNext,bOut,bNout,bChd; int maxs=0; int WG=64,maxc=200000,maxo=1<<20,maxp=1<<18; size_t lanes=0; int nck=0; unsigned long long children=0; double secs=0; int GF=460,GA=345,GR=950,TE=9000; std::vector<int> pb,hb;
    static uint32_t strHash(const std::string&w,int turn){ uint32_t h=0x811C9DC5u^(uint32_t)w.size(); size_t k=0; for(;k<w.size();k+=32){ uint32_t c=0; for(size_t i=0;i<32;i++) c=c*2+((k+i<w.size()&&w[k+i]=='L')?1:0); h=(h^c)*0x9E3779B1u; h^=h>>15; } h=h*4u+(uint32_t)turn; return h?h:1u; }
    static std::string slurp(const char*f){ FILE*h=fopen(f,"rb"); if(!h){printf("cannot open %s\n",f);exit(1);} std::string s; char b[65536]; size_t n; while((n=fread(b,1,65536,h))>0) s.append(b,n); fclose(h); return s; }
    bool init(const std::string&root,int which,int wg,size_t nl,int mc){ WG=wg; maxc=mc; if(!cl.init(which)) return false; std::string src=slurp((root+"/gpu/ant2.cl").c_str()); std::string a,b,c3; for(int i=0;i<32;i++){ a+=(i?",":"")+std::to_string(HT[i])+"u"; b+=(i?",":"")+std::to_string((int)HO[i]); c3+=(i?",":"")+std::to_string((int)HP[i]); } auto rep=[&](const char*k,const std::string&v){ size_t p=src.find(k); src.replace(p,strlen(k),v); }; rep("HTVALS",a); rep("HOVALS",b); rep("HPVALS",c3);
        if(!cl.build(src,"-DSTR=169 -DCKD=64 -cl-mad-enable")) return false; kb=cl.kernel("base"); kl=cl.kernel("leaf"); kl2=cl.kernel("leaf2"); lanes=nl/WG*WG;
        std::vector<uint32_t> L(2048,0); FILE*f=fopen((root+"/engine/libwords.txt").c_str(),"r"); int t,n=0; char w[2048]; while(f&&fscanf(f,"%d %2047s",&t,w)==2){ std::string s=w[0]=='-'?"":w; if(s.size()>448) continue; uint32_t k=strHash(s,t); uint32_t q=(k*0x9E3779B1u)>>21; while(L[q]&&L[q]!=k) q=(q+1)&2047; if(!L[q]){L[q]=k;n++;} } if(f) fclose(f); fprintf(stderr,"library words on GPU: %d\n",n);
        bPar=cl.buf((size_t)maxp*40); bHi=cl.buf((size_t)maxp*4); bLib=cl.buf(8192); maxs=maxc/6; bSnap=cl.buf((size_t)maxs*676); bChd=cl.buf((size_t)maxc*8); bCnt=cl.buf(8); bNext=cl.buf(4); bOut=cl.buf((size_t)maxo*32); bNout=cl.buf(4); cl.EnqueueWriteBuffer(cl.q,bLib,1,0,8192,L.data(),0,0,0); return true; }
    // returns false if the snapshot buffer overflowed (caller must split)
    bool run(const GPar*P,int np,std::vector<GOut>&out,int&nch){ pb.assign((size_t)np*10,0); hb.assign(np,0); for(int i=0;i<np;i++){ int*q=&pb[(size_t)i*10]; q[0]=P[i].k; for(int j=0;j<P[i].k;j++) q[1+j]=((2080+P[i].xy[j][1]*64+P[i].xy[j][0])&4095); q[9]=P[i].lo; hb[i]=P[i].hi; } auto z0=std::chrono::steady_clock::now(); int z=0,zz[2]={0,0};
        cl.EnqueueWriteBuffer(cl.q,bPar,0,0,(size_t)np*40,pb.data(),0,0,0); cl.EnqueueWriteBuffer(cl.q,bHi,0,0,(size_t)np*4,hb.data(),0,0,0); cl.EnqueueWriteBuffer(cl.q,bCnt,0,0,8,zz,0,0,0); cl.EnqueueWriteBuffer(cl.q,bNext,0,0,4,&z,0,0,0); cl.EnqueueWriteBuffer(cl.q,bNout,1,0,4,&z,0,0,0);
        size_t lb=32,gb=((size_t)np+lb-1)/lb*lb; // pad with k=0 parents
        if(gb>(size_t)np){ std::vector<int> pad((gb-np)*10,0); cl.EnqueueWriteBuffer(cl.q,bPar,1,(size_t)np*40,pad.size()*4,pad.data(),0,0,0); }
        cl_uint a=0; auto A=[&](clh k,size_t s,const void*v){ cl_int e=cl.SetKernelArg(k,a++,s,v); if(e) printf("arg %u error %d\n",a-1,e); };
        A(kb,8,&bPar);A(kb,8,&bHi);A(kb,8,&bLib);A(kb,8,&bSnap);A(kb,8,&bCnt);A(kb,4,&maxc);A(kb,4,&maxs);A(kb,8,&bChd);A(kb,lb*512,0);A(kb,lb*512,0);A(kb,lb*128,0);A(kb,128,0); cl_int e=cl.EnqueueNDRangeKernel(cl.q,kb,1,0,&gb,&lb,0,0,0); if(e) printf("base enqueue %d\n",e); int nn[2]={0,0}; cl.EnqueueReadBuffer(cl.q,bCnt,1,0,8,nn,0,0,0); int n=nn[0]; nch=n; { auto z1=std::chrono::steady_clock::now(); tBase+=std::chrono::duration<double>(z1-z0).count(); z0=z1; } nck=nn[1]; if(n>maxc||nn[1]>maxs){ if(nch<=maxc) nch=maxc+1; return false; } if(!n) return true;
        a=0; size_t lw=WG,gl=lanes; if((size_t)n<gl) gl=((size_t)n+lw-1)/lw*lw; clh K=KV==2?kl2:kl; A(K,8,&bSnap);A(K,8,&bChd);A(K,8,&bLib);A(K,8,&bNext);A(K,4,&n);A(K,8,&bOut);A(K,8,&bNout);A(K,4,&maxo);A(K,4,&GF);A(K,4,&GA);A(K,4,&GR);A(K,4,&TE);A(K,lw*512,0);if(KV!=2) A(K,lw*128,0);A(K,128,0);A(K,4,0); e=cl.EnqueueNDRangeKernel(cl.q,K,1,0,&gl,&lw,0,0,0); if(e) printf("leaf enqueue %d\n",e);
        int no=0; e=cl.EnqueueReadBuffer(cl.q,bNout,1,0,4,&no,0,0,0); if(e) printf("read %d\n",e); tLeaf+=std::chrono::duration<double>(std::chrono::steady_clock::now()-z0).count(); if(no>maxo){ printf("output overflow %d\n",no); no=maxo; } size_t o0=out.size(); out.resize(o0+no); if(no) cl.EnqueueReadBuffer(cl.q,bOut,1,0,(size_t)no*32,&out[o0],0,0,0); children+=n; return true; }
};
