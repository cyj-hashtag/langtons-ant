#!/bin/bash
# stop the self-steering search at 06:00 machine time (07:00 Korean time)
cd /hy-tmp/ant; while [ "$(date +%H)" != "06" ]; do sleep 60; done; touch evolve.stop
