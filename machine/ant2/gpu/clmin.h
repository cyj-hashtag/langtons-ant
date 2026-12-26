// minimal OpenCL loader (no SDK needed)
#pragma once
#ifdef _WIN32
#define NOMINMAX
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#define CLCALL __stdcall
static void*clib(){ static HMODULE h=LoadLibraryA("OpenCL.dll"); return (void*)h; }
static void*csym(const char*n){ return (void*)GetProcAddress((HMODULE)clib(),n); }
#else
#include <dlfcn.h>
#define CLCALL
static void*clib(){ static void*h=dlopen("libOpenCL.so.1",RTLD_NOW); if(!h) h=dlopen("libOpenCL.so",RTLD_NOW); return h; }
static void*csym(const char*n){ return clib()?dlsym(clib(),n):nullptr; }
#endif
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
typedef int32_t cl_int; typedef uint32_t cl_uint; typedef uint64_t cl_ulong; typedef void*clh;
struct CL{ 
    cl_int (CLCALL*GetPlatformIDs)(cl_uint,clh*,cl_uint*); cl_int (CLCALL*GetDeviceIDs)(clh,cl_ulong,cl_uint,clh*,cl_uint*); cl_int (CLCALL*GetDeviceInfo)(clh,cl_uint,size_t,void*,size_t*);
    clh (CLCALL*CreateContext)(const intptr_t*,cl_uint,const clh*,void*,void*,cl_int*); clh (CLCALL*CreateCommandQueue)(clh,clh,cl_ulong,cl_int*);
    clh (CLCALL*CreateProgramWithSource)(clh,cl_uint,const char**,const size_t*,cl_int*); cl_int (CLCALL*BuildProgram)(clh,cl_uint,const clh*,const char*,void*,void*); cl_int (CLCALL*GetProgramBuildInfo)(clh,clh,cl_uint,size_t,void*,size_t*);
    clh (CLCALL*CreateKernel)(clh,const char*,cl_int*); cl_int (CLCALL*SetKernelArg)(clh,cl_uint,size_t,const void*); clh (CLCALL*CreateBuffer)(clh,cl_ulong,size_t,void*,cl_int*);
    cl_int (CLCALL*EnqueueNDRangeKernel)(clh,clh,cl_uint,const size_t*,const size_t*,const size_t*,cl_uint,const clh*,clh*); cl_int (CLCALL*EnqueueReadBuffer)(clh,clh,cl_uint,size_t,size_t,void*,cl_uint,const clh*,clh*); cl_int (CLCALL*EnqueueWriteBuffer)(clh,clh,cl_uint,size_t,size_t,const void*,cl_uint,const clh*,clh*);
    cl_int (CLCALL*Finish)(clh); cl_int (CLCALL*Flush)(clh);
    clh dev=nullptr,ctx=nullptr,q=nullptr,prog=nullptr;
    bool load(){ if(!clib()) return false; 
#define LD(n) *(void**)&n=csym("cl" #n); if(!n){ printf("missing cl%s\n",#n); return false; }
        LD(GetPlatformIDs) LD(GetDeviceIDs) LD(GetDeviceInfo) LD(CreateContext) LD(CreateCommandQueue) LD(CreateProgramWithSource) LD(BuildProgram) LD(GetProgramBuildInfo) LD(CreateKernel) LD(SetKernelArg) LD(CreateBuffer) LD(EnqueueNDRangeKernel) LD(EnqueueReadBuffer) LD(EnqueueWriteBuffer) LD(Finish) LD(Flush)
        return true; }
    bool init(int which=0){ if(!load()) return false; clh p[8]; cl_uint n=0; GetPlatformIDs(8,p,&n); std::vector<clh> D; for(cl_uint i=0;i<n;i++){ clh d[16]; cl_uint m=0; if(GetDeviceIDs(p[i],4,16,d,&m)==0) for(cl_uint j=0;j<m;j++) D.push_back(d[j]); } if((int)D.size()<=which){ printf("no GPU device\n"); return false; } dev=D[which]; char nm[256]={0}; GetDeviceInfo(dev,0x102B,256,nm,0); cl_uint cu=0; GetDeviceInfo(dev,0x1002,4,&cu,0); cl_ulong lm=0; GetDeviceInfo(dev,0x1023,8,&lm,0); fprintf(stderr,"GPU %d/%zu: %s, %u compute units, local memory %llu\n",which,D.size(),nm,cu,(unsigned long long)lm); cl_int e; ctx=CreateContext(0,1,&dev,0,0,&e); q=CreateCommandQueue(ctx,dev,0,&e); return e==0; }
    bool build(const std::string&src,const std::string&opt){ const char*s=src.c_str(); size_t l=src.size(); cl_int e; prog=CreateProgramWithSource(ctx,1,&s,&l,&e); e=BuildProgram(prog,1,&dev,opt.c_str(),0,0); if(e){ std::vector<char> b(200000,0); GetProgramBuildInfo(prog,dev,0x1183,b.size()-1,b.data(),0); printf("build error %d\n%s\n",e,b.data()); return false; } return true; }
    clh kernel(const char*n){ cl_int e; clh k=CreateKernel(prog,n,&e); if(e) printf("kernel %s error %d\n",n,e); return k; }
    clh buf(size_t s,cl_ulong fl=1){ cl_int e; clh b=CreateBuffer(ctx,fl,s,0,&e); if(e) printf("buffer %zu error %d\n",s,e); return b; }
};
