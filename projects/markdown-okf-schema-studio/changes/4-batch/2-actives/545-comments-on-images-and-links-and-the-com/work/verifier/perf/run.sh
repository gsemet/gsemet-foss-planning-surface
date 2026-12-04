#!/usr/bin/env bash
# CR-545 Verifier: the three setups of CR-543's pass rule O-100. Run from the CR's worktree after `npm run compile`.
set -eu
V="$(cd "$(dirname "$0")" && pwd -W)"
BASEWT="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-545-base"
export BASE="$BASEWT/out/base-8a9df92f"
export BASE2="$BASEWT"
# Temporary files go under the CR worktree out/, which the Verifier may write; remove them afterwards.
export PROBE_TMP="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/out/verifier-tmp"
mkdir -p "$PROBE_TMP"
run() {
  fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/live.cjs" 6 "$V/$1.jsonl" a,c,c2 > "$V/$1.log" 2>&1
  echo "$1 done"
}
rm -f "$V"/margin-git.jsonl "$V"/auto-nogit.jsonl "$V"/auto-git.jsonl
PROBE_WIDTH=default PROBE_GIT=1 run margin-git
run auto-nogit
PROBE_GIT=1 run auto-git
