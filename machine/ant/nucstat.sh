#!/bin/bash
cd /hy-tmp/ant/runs; F=${1:-k6a.out.nuclei}
echo "cores $(wc -l < $F)"; awk '{s[$2]++; c[$1]++; d=int(($3-0)/200)*200; t[d]++; if($2>=2) t2[d]++; if($2>=3) t3[d]++; if($1>=3) c3[d]++} END{printf "strict chain:"; for(i=1;i<12;i++) if(s[i]) printf " %d:%d",i,s[i]; printf "\nregular chain:"; for(i=1;i<14;i++) if(c[i]) printf " %d:%d",i,c[i]; printf "\nfirst corner at step: cores, strict>=2, strict>=3, regular>=3\n"; for(i=0;i<3400;i+=200) if(t[i]) printf "%5d %8d %6d %4d %5d\n",i,t[i],t2[i],t3[i],c3[i]}' $F
