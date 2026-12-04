#!/bin/sh
# usage: run_probe.sh <test file> ; runs a scratch test against the CR-560 worktree head, no files written in the worktree
W=C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-560/skills/chantier/scripts/cli
SC=C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/560-t3-steering-wake-is-30-minutes-help-stac/work/scratch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$W/tests;$W/src" uv run --no-sync --project C:/Users/gaeta/Projets/chantier python -m pytest -p no:cacheprovider -p conftest --rootdir "$SC" "$SC/$1" -x -q -s
