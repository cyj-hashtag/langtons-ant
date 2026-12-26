// Block-lookup engine. Torus 64 wide x 96 high, cut into 4x3 blocks (16 x 32 = 512 blocks), 12 content bits per block (1 = black).
// One table lookup moves the ant through its block for up to 8 steps.
// lane word w: bits 0-8 block, bits 12-17 state (cell + 16*heading), bits 32-47 step counter
// table entry e: bits 0-8 block delta, 12-17 next state, 18-25 turns (newest = lsb), 32-35 n, 48-63 new content
#pragma once
#include "core.h"
#include "libset.h"
constexpr int NBX=16,NBY=32; constexpr u32 BM=511;
constexpr u64 M1=0x0000FFFF000001FFull, M2=0x0000FFFF0003F1FFull;
struct Tab{ u64*T; Tab(){ T=(u64*)_mm_malloc(64*4096*8,4096);
        static const int dx[4]={0,1,0,-1},dy[4]={1,0,-1,0};
        for(int s=0;s<64;s++) for(int c=0;c<4096;c++){ int cell=s%16,h=s/16; if(cell>=12){T[s*4096+c]=0;continue;} int x=cell%4,y=cell/4,con=c,n=0; u64 tr=0; int del=0;
            while(n<8){ int b=y*4+x; int v=(con>>b)&1; con^=1<<b; h=(h+(v?3:1))&3; tr=tr*2+v; n++; x+=dx[h]; y+=dy[h]; if(x<0){x=3;del=-1;break;} if(x>3){x=0;del=1;break;} if(y<0){y=2;del=-NBX;break;} if(y>2){y=0;del=NBX;break;} }
            u64 st=(u64)(h*16+y*4+x); T[s*4096+c]=((u64)con<<48)|(st<<12)|(u64)(del&BM)|(tr<<18)|((u64)n<<32); } } };
static const Tab TB;
#define LOOK(j) { u16*gp=(u16*)((char*)G+(j)*1024+((w##j)&511)*2); u64 e=*(const u64*)((const char*)T+(((w##j)&0x3F000)+*gp)*8); *gp=(u16)(e>>48); h##j=(h##j<<((e>>32)&63))|((e>>18)&255); w##j=((w##j&M1)+e)&M2; }
