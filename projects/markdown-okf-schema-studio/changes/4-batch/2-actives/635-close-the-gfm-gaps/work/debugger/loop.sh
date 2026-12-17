#!/usr/bin/env bash
# Alternates the branch and main runs (runs 2 and 3), so a drift of the machine hits both.
here=$(cd "$(dirname "$0")" && pwd)
W=$(cd "$here/.." && pwd)
for i in 2 3; do
  bash "$here/repro.sh" /c/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-635 branch $i $i
  bash "$here/repro.sh" "$W/scratch/main-head" main $i $i
done
