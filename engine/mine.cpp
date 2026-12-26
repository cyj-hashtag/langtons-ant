// mine: natural connecting words between consecutive walls after the last square, over random K-square boards. mine K TM threads seconds out
#include "tmpl.h"
#include <unordered_map>
struct Info{ std::string w; int turn,fs,fe; u64 n=0; u64 next=0; u64 wl=0; u32 lastb=0; };
int main(int ac,char**av){ int K=atoi(av[1]),TM=atoi(av[2]),nt=atoi(av[3]); double tl=atof(av[4]); std::vector<std::unordered_map<u64,Info>> H(nt); std::vector<std::thread> th; std::atomic<u64> nb{0}; auto t0=std::chrono::steady_clock::now();
    for(int w=0;w<nt;w++) th.emplace_back([&,w]{ TS*base=(TS*)_mm_malloc(sizeof(TS),64),*n=(TS*)_mm_malloc(sizeof(TS),64); u64 s=0x9E3779B97F4A7C15ull*(w+12345); auto rnd=[&]{ s^=s<<13;s^=s>>7;s^=s<<17; return s; }; auto&M=H[w]; std::vector<u8> tr(8192); u32 bid=0;
        while(std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()<tl){ for(int rep=0;rep<50;rep++){ bid++; nb++;
            // random board: choose K random first-visit times by independent thinning
            tsInit(*n); int left=K; int tk[12]; for(int i=0;i<K;i++) tk[i]=(int)(rnd()%TM); std::sort(tk,tk+K); int i=0; int tlast=0; while(i<K){ if(n->t>=tk[i]&&!(n->c[tsP(*n)]&2)){ n->c[tsP(*n)]|=1; tlast=n->t; i++; } tr[n->t&8191]=n->c[tsP(*n)]&1; tsStep(*n); } (void)left;
            int s0=-1,e0=-1,d0=0,fe0=0; u64 prevKey=0; int s1=-1; int ref=n->t; 
            while(n->t<7000){ int r0=n->run; int c=n->c[tsP(*n)]&1; tr[n->t&8191]=(u8)c; int hh=n->h; tsStep(*n); if(n->run>=0){ if(s1<0){ // new maximal run starts
                        s1=n->t-32; while(s1>tlast+1&&tr[(s1-1)&8191]==tr[(s1+31)&8191]) s1--; int d=(n->h+HO[((u32)n->hist*HM)>>(32-HB)])&3; int fs=((HP[((u32)n->hist*HM)>>(32-HB)]-(n->t-s1))%32+64)%32; 
                        if(e0>=0&&s1-e0<420&&s1>=e0){ u64 h=1469598103934665603ull; for(int j=e0;j<s1;j++) h=(h^(tr[j&8191]?2:1))*1099511628211ull; int turn=(d-d0)&3; h=h*4+turn; h=h*32+fe0; auto&I=M[h]; if(!I.n){ for(int j=e0;j<s1;j++) I.w+=tr[j&8191]?'L':'R'; I.turn=turn;I.fs=fs;I.fe=fe0; } if(I.lastb!=bid){ I.n++; I.lastb=bid; } if(prevKey){ auto it=M.find(prevKey); if(it!=M.end()&&(turn==3||turn==0)) it->second.next++; } prevKey=h; } else prevKey=0; d0=d; } ref=n->t; }
                else if(s1>=0){ // run ended at n->t-1
                    e0=n->t-1; fe0=r0; s0=s1; s1=-1; (void)s0;(void)hh; }
                if(n->t-ref>700) break; } } } });
    for(auto&x:th)x.join(); auto&A=H[0]; for(int w=1;w<nt;w++) for(auto&k:H[w]){ auto&I=A[k.first]; if(!I.n){ u64 x=0; I=k.second; (void)x; } else { I.n+=k.second.n; I.next+=k.second.next; } }
    std::vector<Info*> v; for(auto&k:A) v.push_back(&k.second); std::sort(v.begin(),v.end(),[](Info*a,Info*b){return a->n>b->n;}); FILE*f=fopen(av[5],"w"); u64 tot=0; for(auto*I:v){ tot+=I->n; if(I->n>=3) fprintf(f,"%d %d %d %llu %llu %s\n",I->fe,I->turn,I->fs,I->n,I->next,I->w.empty()?"-":I->w.c_str()); } printf("boards %llu transitions %llu distinct %zu\n",(u64)nb,tot,v.size()); }
