// template-guided growth: at the end of every wall run try to force each known connecting word, paying one square for every unvisited cell that must be black
#pragma once
#include "core.h"
#include "reg.h"
struct TNodeT{ int ch[2]; int term; }; static std::vector<TNodeT> TR; static int TROOT[32]; static int NT0=0; struct TI{ int fe,turn,fs,len,wl; }; static std::vector<TI> TINF;
static const char*VW="RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR";
static void trieAdd(int fe,const std::string&s,TI ti){ if(TROOT[fe]<0){ TROOT[fe]=(int)TR.size(); TR.push_back({{0,0},-1}); } int n=TROOT[fe]; for(char c:s){ int b=c=='L'; if(!TR[n].ch[b]){ int m=(int)TR.size(); TR.push_back({{0,0},-1}); TR[n].ch[b]=m; } n=TR[n].ch[b]; } if(TR[n].term<0){ TR[n].term=(int)TINF.size(); TINF.push_back(ti);} }
static void loadTemplates(const char*fn,int maxLen,int minInst){ for(int i=0;i<32;i++) TROOT[i]=-1; TR.clear(); TR.push_back({{0,0},-1}); FILE*f=fopen(fn,"r"); int fe,t,fs,c,in; char w[4096]; while(fscanf(f,"%d %d %d %d %d %4095s",&fe,&t,&fs,&c,&in,w)==6){ std::string s=w[0]=='-'?"":w; if((int)s.size()>maxLen||in<minInst) continue; int wl=(int)s.size(); for(int i=0;i<36;i++) s+=VW[(fs+i)%32]; trieAdd(fe,s,{fe,t,fs,(int)s.size(),wl}); } fclose(f);
    for(int e=0;e<32;e++) if(VW[e]=='L'){ std::string s; for(int i=0;i<34;i++) s+=VW[(e+i)%32]; trieAdd(e,s,{e,0,e,(int)s.size(),0}); } }
constexpr int TW=64,TH=96,TNC=TW*TH;
struct alignas(64) TS{ u8 c[TNC]; Ring r; RV v; u64 hist; int t,x,y,px,py,h; int run; };   // run: phase if the last 32 turns are a rotation of V, else -1
static void tsInit(TS&n){ memset(&n,0,sizeof n); memset(&n.r,0x55,sizeof n.r); rvInit(n.v); n.hist=0x5555555555555555ull; n.px=32;n.py=48; n.run=-1; }
static FI int tsP(const TS&n){ return n.py*TW+n.px; }
static FI void mv(int h,int&px,int&py){ switch(h){case 0: if(++py==TH)py=0;break; case 1: px=(px+1)&63;break; case 2: if(--py<0)py=TH-1;break; default: px=(px-1)&63;} }
static FI void tsStep(TS&n){ u8&q=n.c[tsP(n)]; int c=q&1; q=(u8)((q^1)|2); n.h=(n.h+(c?3:1))&3; n.hist=n.hist*2+c; { int i=n.t; u32&w=n.r.w[(i>>5)&127]; u32 m=1u<<(31-(i&31)); if(c) w|=m; else w&=~m; }
    n.t++; if(n.h==0)n.y++; else if(n.h==1)n.x++; else if(n.h==2)n.y--; else n.x--; mv(n.h,n.px,n.py);
    u32 w=(u32)n.hist,i=(w*HM)>>(32-HB); if(HT[i]==w){ n.run=HP[i]; rvEvent(n.v,n.r,n.t,(n.h+HO[i])&3,n.t,HP[i]); } else n.run=-1; }
struct Match{ int cost,len,term; int8_t dx[6],dy[6]; };
struct Matcher{ std::vector<Match> out; TS*n; int bud; int sx[8],sy[8]; u64 work=0;
    void dfs(int nd,int px,int py,int h,int x,int y,int cost,int len){ work++; const TNodeT&T=TR[nd]; if(T.term>=0){ if(cost>0){ Match m; m.cost=cost;m.len=len;m.term=T.term; for(int i=0;i<cost;i++){m.dx[i]=(int8_t)sx[i];m.dy[i]=(int8_t)sy[i];} out.push_back(m);} return; }
        u8&q=n->c[py*TW+px]; const u8 c=q; for(int b=0;b<2;b++){ int ch=T.ch[b]; if(!ch) continue; int nc=cost; if(c&2){ if((c&1)!=b) continue; } else if(b){ if(c&1){} else { if(cost>=bud) continue; sx[cost]=x;sy[cost]=y;nc=cost+1; } } else if(c&1) continue;
            q=(u8)((b^1)|2); int hh=(h+(b?3:1))&3,ax=px,ay=py,X=x,Y=y; mv(hh,ax,ay); if(hh==0)Y++; else if(hh==1)X++; else if(hh==2)Y--; else X--; dfs(ch,ax,ay,hh,X,Y,nc,len+1); q=c; } }
    void go(TS&s,int budget){ out.clear(); n=&s; bud=budget; int r=TROOT[s.run]; if(r>=0) dfs(r,s.px,s.py,s.h,s.x,s.y,0,0); } };
static FI void tsPut(TS&n,int X,int Y){ int px=(X+32)&63,py=((Y+48)%TH+TH)%TH; n.c[py*TW+px]|=1; }
