// Langton's ant engine: 64x64 byte torus, cell value 16 = white (rotate 16 -> right), 48 = black (rotate 48 -> left)
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <thread>
#include <atomic>
#include <mutex>
#include <chrono>
#include <algorithm>
#include <immintrin.h>
#include "compat.h"
#include "wallconst.h"
#if defined(_MSC_VER) && !defined(__clang__)
#define FI __forceinline
#define NI __declspec(noinline)
static FI uint64_t ror64(uint64_t v,unsigned c){return _rotr64(v,(int)c);}
#else
#define FI inline __attribute__((always_inline))
#define NI __attribute__((noinline))
static FI uint64_t ror64(uint64_t v,unsigned c){c&=63;return (v>>c)|(v<<((64-c)&63));}
#endif
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;
constexpr u32 GM=4095;
constexpr u32 P0=32*64+32;
static const u64 DN=(u64)64|((u64)1<<16)|((u64)(uint16_t)-64<<32)|((u64)(uint16_t)-1<<48);
static FI int headOf(u64 D){ uint16_t d=(uint16_t)D; return d==64?0:d==1?1:d==(uint16_t)-64?2:3; }
struct Ev{ int lastT=-100000,lastDir=-1,chain=0,best=0,chainT0=0,bestT1=0,nruns=0,bestT0=0; };
constexpr int G1=450;             // max gap inside a chain
static NI void onMatch(Ev&e,unsigned slot,u64 D,int t){
    int d=(headOf(D)+HO[slot])&3;
    if(t-e.lastT<=6 && d==e.lastDir){ e.lastT=t; if(e.chain==e.best) e.bestT1=t; return; }
    int gap=t-e.lastT; e.nruns++;
    if(e.chain>0 && gap<=G1 && (d==e.lastDir || d==((e.lastDir+3)&3))) e.chain++;
    else { e.chain=1; e.chainT0=t; }
    e.lastDir=d; e.lastT=t;
    if(e.chain>e.best){ e.best=e.chain; e.bestT1=t; e.bestT0=e.chainT0; }
}
struct alignas(64) Node{ u8 g[4096]; u64 D,hist; u32 p; int t; int x,y; Ev ev; };
static void initNode(Node&n){ memset(n.g,16,4096); n.D=DN; n.hist=0x5555555555555555ull; n.p=P0; n.t=0; n.x=n.y=0; n.ev=Ev(); }
// one step with visited flag (bit 7) and coordinates
static FI void stepNode(Node&n){
    u8 c=n.g[n.p]; n.g[n.p]=(u8)((c^32)|128);
    n.D=ror64(n.D,c&63); n.hist=n.hist*2+((c>>5)&1);
    n.p=(n.p+(u32)n.D)&GM; n.t++;
    int16_t d=(int16_t)n.D; if(d==64)n.y++; else if(d==-64)n.y--; else n.x+=d;
    if((n.t&3)==0){ u32 w=(u32)n.hist; u32 i=(w*HM)>>(32-HB); if(HT[i]==w) onMatch(n.ev,i,n.D,n.t); }
}
static FI void copyNode(Node&d,const Node&s){
    for(int i=0;i<4096;i+=64) _mm512_store_si512((void*)(d.g+i),_mm512_load_si512((const void*)(s.g+i)));
    d.D=s.D; d.hist=s.hist; d.p=s.p; d.t=s.t; d.x=s.x; d.y=s.y; d.ev=s.ev;
}
