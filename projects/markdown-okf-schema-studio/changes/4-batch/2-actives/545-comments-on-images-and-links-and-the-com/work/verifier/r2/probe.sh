#!/usr/bin/env bash
# CR-545 Verifier, second pass. usage: probe.sh <head|base> <cases file> [name filter]
V="$(cd "$(dirname "$0")" && pwd -W)"
WT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees"
if [ "$1" = head ]; then ROOT="$WT/batch-11-CR-545"; else ROOT="$WT/verify-545-base"; fi
mkdir -p "$WT/batch-11-CR-545/out/verifier-pages" "$V/results"
export TEMP="$WT/batch-11-CR-545/out/verifier-pages" TMP="$WT/batch-11-CR-545/out/verifier-pages"
name="$(basename "$2" .cjs)"
cd "$ROOT" && fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/select2.cjs" "$ROOT" "$2" "$V/results/$name-$1.json" $3 > "$V/results/$name-$1.txt" 2>&1
echo "$1 $name exit $?"
