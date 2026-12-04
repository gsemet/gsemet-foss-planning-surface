#!/usr/bin/env bash
# usage: probe.sh <head|base> <cases name> [name filter]
V="$(cd "$(dirname "$0")" && pwd -W)"
WT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees"
[ "$1" = head ] && ROOT="$WT/batch-11-CR-545" || ROOT="$WT/verify-545-base"
mkdir -p "$WT/batch-11-CR-545/out/verifier-pages"
export TEMP="$WT/batch-11-CR-545/out/verifier-pages" TMP="$WT/batch-11-CR-545/out/verifier-pages"
cd "$ROOT" && fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/select.cjs" "$ROOT" "$V/$2.cjs" "$V/results/$2-$1.json" $3 > "$V/results/$2-$1.txt" 2>&1
echo "$2 $1 exit $?"
