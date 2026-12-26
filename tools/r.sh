#!/bin/bash
# r.sh "command"  : run a command on the rented machine (Windows ssh, key login, no password). Address and key: tools/machine.sh
. "$(dirname "${BASH_SOURCE[0]}")/machine.sh"
/c/Windows/System32/OpenSSH/ssh.exe -n -o BatchMode=yes -o ConnectTimeout=15 -i "$KEY" -p "$PORT" "$HOST" "$1"
