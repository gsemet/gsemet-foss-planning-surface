#!/usr/bin/env bash
# CR-545 Verifier, second pass: layout boxes of source and written pages. usage: pixels.sh <head|base> <results name> <filter>
V="$(cd "$(dirname "$0")" && pwd -W)"
WT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees"
if [ "$1" = base ]; then ROOT="$WT/verify-545-base"; else ROOT="$WT/batch-11-CR-545"; fi
mkdir -p "$WT/batch-11-CR-545/out/verifier-pages"
export TEMP="$WT/batch-11-CR-545/out/verifier-pages" TMP="$WT/batch-11-CR-545/out/verifier-pages"
cd "$ROOT" && fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/pixels.cjs" "$ROOT" "$V/results/$2-$1.json" "$3" "$WT/batch-11-CR-545/out/verifier-tmp/pixels" > "$V/results/pixels-$2-$1.txt" 2>&1
echo "pixels $2 $1 exit $?"
