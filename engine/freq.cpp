#include "core.h"
#include <intrin.h>
static NI u64 dep(u64 n,u64 x){ // chain of 64 dependent multiplies (3 cycles each)
    for(u64 i=0;i<n;i++){ x*=0x9E3779B97F4A7C15ull; x*=x|1; x*=0x9E3779B97F4A7C15ull; x*=x|1; } return x; }
int main(int ac,char**av){ int nt=atoi(av[1]); std::vector<std::thread> th; std::vector<double> r(nt); static volatile u64 sink; for(int i=0;i<nt;i++) th.emplace_back([&,i]{ u64 n=150000000; auto t0=std::chrono::steady_clock::now(); sink=dep(n,i+3); double e=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); r[i]=n*14.0/e/1e9; }); for(auto&t:th)t.join(); double s=0; for(double v:r)s+=v; printf("threads %d approx clock %.2f GHz\n",nt,s/nt); }
