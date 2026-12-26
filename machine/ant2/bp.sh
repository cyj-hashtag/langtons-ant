#!/bin/bash
# bp.sh dir "command" ... : pause the main GPU job, run the commands in dir, always resume
D=$1; shift; P=$(pgrep -x "gclose6|gfull6|gfull6n" | head -1); trap '[ -n "$P" ] && kill -CONT $P' EXIT; [ -n "$P" ] && kill -STOP $P; sleep 0.6; cd $D; for c in "$@"; do echo "[$c]"; timeout 15 bash -c "$c" 2>/dev/null | grep -v "^GPU\|^library"; done
