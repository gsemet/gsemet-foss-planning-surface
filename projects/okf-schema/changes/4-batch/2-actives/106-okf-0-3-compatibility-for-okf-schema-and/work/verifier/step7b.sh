source "$(dirname "$0")/lib.sh" head step7b
: "${WORKTREE:?set WORKTREE to the CR-106 worktree path}"
cd $WORKTREE
say "## 7b. project checks in the worktree at $(git rev-parse HEAD), installed wheel build of the head"
run okfreq validate requirements --prose --check-links --project-root .
run okfreq lint requirements --check --prose --check-links --project-root .
run okfreq update-coverage requirements --check
run okfreq trace requirements --json
git status --short | scrub >> "$LOG"
