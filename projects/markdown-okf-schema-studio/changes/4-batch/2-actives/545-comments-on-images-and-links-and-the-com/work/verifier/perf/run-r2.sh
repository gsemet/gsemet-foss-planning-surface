#!/usr/bin/env bash
# CR-545 Verifier, second pass: one setup of CR-543's pass rule O-100 at the head, 6 repetitions:
# a = save at the head, a2 = the same save at f2fb635, c = one-word edit at 8a9df92. Head compiled first.
# usage: run-r2.sh <margin-git|auto-nogit|auto-git>
set -u
V="$(cd "$(dirname "$0")" && pwd -W)"
HEAD_TREE="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545"
BASEWT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-545-base"
export BASE="$BASEWT/out/base-8a9df92f"
export BASE2="$BASEWT"
export PROBE_TMP="$HEAD_TREE/out/verifier-tmp"
mkdir -p "$PROBE_TMP"
case "$1" in
  margin-git) export PROBE_WIDTH=default PROBE_GIT=1 ;;
  auto-nogit) ;;
  auto-git) export PROBE_GIT=1 ;;
  *) echo "unknown setup $1"; exit 2 ;;
esac
cd "$HEAD_TREE" || exit 1
rm -f "$V/r2-$1.jsonl"
fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/live.cjs" 6 "$V/r2-$1.jsonl" a,a2,c > "$V/r2-$1.log" 2>&1
echo "$1 exit $?"
