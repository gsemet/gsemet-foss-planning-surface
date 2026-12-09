#!/usr/bin/env bash
# The CLI at the PR's head (the CR's worktree), run in the scratch project only (no --project).
# Usage: ch.sh <chantier args...>; echoes the command and its exit code.
W=/c/Users/gaeta/Projets/chantier.worktrees/batch-34-CR-594
S=${SCR:-/c/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/594-stack-base-known-late/work/scratch/p}
cd "$S" || exit 9
echo "\$ chantier $*"
uv run --no-sync --project "$W" chantier "$@" 2>&1
code=$?
echo "[exit $code]"
exit $code
