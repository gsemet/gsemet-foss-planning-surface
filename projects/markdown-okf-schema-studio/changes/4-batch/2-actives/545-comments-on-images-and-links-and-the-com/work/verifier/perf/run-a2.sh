#!/usr/bin/env bash
# CR-545 Verifier: the same comment save at the head (a) and at this change's base (a2). Run after run.sh, from the CR's worktree.
set -eu
V="$(cd "$(dirname "$0")" && pwd -W)"
BASEWT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-545-base"
export BASE="$BASEWT/out/base-8a9df92f"
export BASE2="$BASEWT"
export PROBE_TMP="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/out/verifier-tmp"
mkdir -p "$PROBE_TMP"
run() {
  fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/live.cjs" 6 "$V/save-$1.jsonl" a,a2 > "$V/save-$1.log" 2>&1
  echo "$1 done"
}
rm -f "$V"/save-margin-git.jsonl "$V"/save-auto-nogit.jsonl "$V"/save-auto-git.jsonl
PROBE_WIDTH=default PROBE_GIT=1 run margin-git
run auto-nogit
PROBE_GIT=1 run auto-git
