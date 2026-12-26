#!/bin/bash
# bench.sh "args1" "args2" ... : pause the running GPU job, run cmp2 with each argument set, always resume
cd /hy-tmp/ant/gpu; P=$(pgrep -x "gfull2|gfull3|gclose" | head -1); trap '[ -n "$P" ] && kill -CONT $P' EXIT; [ -n "$P" ] && kill -STOP $P; sleep 0.5
for a in "$@"; do echo "[$a]"; timeout 10 ./${PROG:-cmp3} /hy-tmp/ant $a 2>/dev/null | grep -v "^GPU\|^library"; done
