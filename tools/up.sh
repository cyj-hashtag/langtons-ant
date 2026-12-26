#!/bin/bash
# up.sh target_dir files... : copy files to the rented machine. Address and key: tools/machine.sh
. "$(dirname "${BASH_SOURCE[0]}")/machine.sh"
d=$1; shift; /c/Windows/System32/OpenSSH/scp.exe -q -B -i "$KEY" -P "$PORT" "$@" "$HOST:$d"
