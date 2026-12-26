// dump root : write the compiled OpenCL program (PTX on NVIDIA) to prog.ptx
#include "gant3.h"
int main(int ac,char**av){ GAnt G; if(!G.init(av[1],0,64,64,1000)) return 1; auto gi=(cl_int(*)(clh,cl_uint,size_t,void*,size_t*))csym("clGetProgramInfo"); size_t n=0; gi(G.cl.prog,0x1165,8,&n,0); std::vector<unsigned char> b(n+1,0); unsigned char*p=b.data(); gi(G.cl.prog,0x1166,8,&p,0); FILE*f=fopen("prog.ptx","wb"); fwrite(b.data(),1,n,f); fclose(f); printf("%zu bytes\n",n); }
