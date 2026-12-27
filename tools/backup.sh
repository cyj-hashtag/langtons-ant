#!/bin/bash
# backup.sh "message" : commit everything that belongs in the repository and push it to the GitHub repository (public since 2026-12-28).
# Stops if a file matches one of the patterns in tools/private.txt (one regular expression per line; that file stays on this computer).
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1
[ -s tools/private.txt ] || { echo "tools/private.txt is missing: list what must never be pushed, one pattern per line"; exit 1; }
git add -A && find runs -type f \( -name '*.log' -o -name '*.txt' \) -size -100k -print0 | xargs -0 git add -f --
big=$(git diff --cached --name-only --diff-filter=AM -z | xargs -0 -r stat -c '%s %n' | awk '$1>20000000'); [ -z "$big" ] || { echo "too big for the repository: $big"; exit 1; }
bad=$(git grep --cached -I -l -i -E -f tools/private.txt); [ -z "$bad" ] || { echo "private details in:"; echo "$bad"; exit 1; }
git diff --cached --quiet && { echo "nothing new"; exit 0; }
git commit -q -m "$1" && git push -q -u origin main && git log -1 --format='pushed %h %an <%ae>: %s'
