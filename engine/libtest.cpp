#include "tmpl.h"
int main(int ac,char**av){ // reads boards "x,y ..." ; prints number of transitions, how many are in the library
    char b[65536]; int tot=0,reg=0,nb=0; while(fgets(b,65536,stdin)){ TS*n=(TS*)_mm_malloc(sizeof(TS),64); tsInit(*n); int k=0; for(char*p=strtok(b," \n");p;p=strtok(0," \n")) if(strchr(p,',')){ int x,y; sscanf(p,"%d,%d",&x,&y); tsPut(*n,x,y); k++; }
        int pn=0,r=0,t=0,cb=0; while(n->t<11000){ tsStep(*n); if(n->v.nr!=pn){ pn=n->v.nr; if(n->t>5000){ t++; r+=n->v.lreg; } } cb=n->v.ccb; } tot+=t; reg+=r; nb++; _mm_free(n); if(nb<=3) printf("k=%d transitions after step 5000: %d, in library: %d, best consecutive corners %d\n",k,t,r,cb); }
    printf("library size %d | boards %d transitions %d regular %d (%.3f)\n",NLIB,nb,tot,reg,(double)reg/tot); }
