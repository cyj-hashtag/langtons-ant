#!/bin/bash
# stops only the python drivers and searches of this folder (never hunt8.py or anything else)
ps -C python3 -o pid=,args= | grep -E ' python3 (fam2|dwest|west|multi|ways|laps|deep|gather|white|ndef|northx|two|channel|full|bfs|cross|near|third|cuts|lawtest|pool)\.py' | awk '{print $1}' | xargs -r kill 2>/dev/null; sleep 0.5; pkill -x wave; pkill -x wavem; pkill -x wave2; pkill -x wave3; true
