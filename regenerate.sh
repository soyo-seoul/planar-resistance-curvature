#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in {3..9}; do
    nauty-geng -cq "$n" | nauty-planarg -q | nauty-labelg -q | sort > "$tmp/generated"
    nauty-labelg -q "p$n.g6" | sort > "$tmp/catalogue"
    cmp "$tmp/generated" "$tmp/catalogue"
    uniq "$tmp/generated" > "$tmp/unique"
    cmp "$tmp/unique" "$tmp/generated"
    echo "n=$n matched $(wc -l < "$tmp/generated") distinct classes"
done
