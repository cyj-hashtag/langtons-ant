#!/bin/bash
# fetch.sh : copy the small files of the rented machine (scripts, programs, logs, search state) to machine/
cd "$(dirname "${BASH_SOURCE[0]}")/.." && . tools/machine.sh && mkdir -p machine && t=$(mktemp) || exit 1
/c/Windows/System32/OpenSSH/ssh.exe -n -o BatchMode=yes -o ConnectTimeout=15 -i "$KEY" -p "$PORT" "$HOST" 'cd /hy-tmp && { find ant ant2 -type f -size -100k \( ! -perm -u+x -o -name "*.*" \) ! -name "*.cubin" ! -name "*.ptx" ! -name "*.pyc" ! -name "*.sass" -print0; printf "ant/runs/evolve.json\0"; } | tar --null -T - -czf - 2>/dev/null' > "$t"
n=$(tar -tzf "$t" | wc -l); [ "$n" -gt 1000 ] || { echo "only $n files arrived, nothing changed"; rm -f "$t"; exit 1; }
tar -xzf "$t" -C machine && rm -f "$t" && echo "$n files fetched"
