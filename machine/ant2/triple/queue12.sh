#!/bin/bash
cd /hy-tmp/ant2/triple; exec > queue12.log 2>&1
python3 -u jfam.py climb 5 7 5 4 40 5 24 9
python3 -u jfam.py fam 5 7 5 4 40 5 24 9
echo QUEUE DONE
