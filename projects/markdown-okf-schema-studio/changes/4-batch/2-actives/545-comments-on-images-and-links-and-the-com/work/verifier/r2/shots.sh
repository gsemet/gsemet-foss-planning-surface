#!/usr/bin/env bash
# CR-545 Verifier, second pass: retakes the before/after pictures (../shots.cjs) at the head into
# ../evidence, with page files under the head worktree's ignored out/. usage: shots.sh
V="$(cd "$(dirname "$0")" && pwd -W)"
HEAD_TREE="$(pwd -W)"
BASE_TREE="$HEAD_TREE/../verify-545-base"
mkdir -p "$HEAD_TREE/out/verifier-pages" "$V/results"
export TEMP="$HEAD_TREE/out/verifier-pages" TMP="$HEAD_TREE/out/verifier-pages"
fnm exec -- node --import ./scripts/register-myst-patches.mjs "$V/../shots.cjs" "$HEAD_TREE" "$BASE_TREE" "$V/../evidence" > "$V/results/shots.txt" 2>&1
echo "shots exit $?"
