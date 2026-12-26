#!/bin/bash
for p in $(pgrep -f 'cfree.sh'); do [ $p != $$ ] && kill $p; done; pkill -x cornerfree; sleep 1; ps -eo args | grep -E "[c]free|[c]ornerfree" | head -3
