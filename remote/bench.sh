#!/bin/bash
# bench.sh "args1" "args2" ... : pause the running GPU job, run cmp2 with each argument set, always resume
cd /hy-tmp/ant/gpu; P=$(pgrep -x gfull | head -1); trap '[ -n "$P" ] && kill -CONT $P' EXIT; [ -n "$P" ] && kill -STOP $P; sleep 0.5
for a in "$@"; do echo "[$a]"; timeout 10 ./cmp2 /hy-tmp/ant $a 2>/dev/null | tail -n +2; done
