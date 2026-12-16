#!/bin/sh
# scratch CLI: the worktree's code on the scratch surface only
S=C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/642-a-maximum-of-active-workers-per-surface/work/scratch/v5
cd "$S" && exec uv run --no-sync --project "C:/Users/gaeta/Projets/chantier.worktrees/batch-36-CR-642/skills/chantier/scripts/cli" chantier --project "$S/projects/demo" "$@"
