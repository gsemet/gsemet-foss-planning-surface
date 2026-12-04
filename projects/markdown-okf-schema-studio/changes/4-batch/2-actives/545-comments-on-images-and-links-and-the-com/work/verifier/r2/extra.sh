#!/usr/bin/env bash
# CR-545 Verifier, second pass: runs extra.cjs on one tree, pages under the head worktree's ignored out/.
# usage: extra.sh <head|base>
V="$(cd "$(dirname "$0")" && pwd -W)"
WT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees"
if [ "$1" = base ]; then ROOT="$WT/verify-545-base"; else ROOT="$WT/batch-11-CR-545"; fi
mkdir -p "$WT/batch-11-CR-545/out/verifier-pages" "$V/results"
export TEMP="$WT/batch-11-CR-545/out/verifier-pages" TMP="$WT/batch-11-CR-545/out/verifier-pages"
cd "$ROOT" && fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/extra.cjs" "$ROOT" > "$V/results/extra-$1.txt" 2>&1
echo "$1 extra exit $?"
