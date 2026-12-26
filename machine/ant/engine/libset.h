#pragma once
#include "core.h"
#include "lib.h"
struct LibSet{ u64 k[1024]; u8 v[1024]; LibSet(){ memset(k,0,sizeof k); memset(v,0,sizeof v); for(int i=0;i<NLIB;i++){ u64 key=LIB[i].h*4+LIB[i].turn+1; u32 p=(u32)(key*0x9E3779B97F4A7C15ull>>54); while(k[p]) p=(p+1)&1023; k[p]=key; v[p]=1; } }
    bool has(u64 h,int turn)const{ u64 key=h*4+turn+1; u32 p=(u32)(key*0x9E3779B97F4A7C15ull>>54); while(k[p]){ if(k[p]==key) return true; p=(p+1)&1023; } return false; } };
static const LibSet LS;
