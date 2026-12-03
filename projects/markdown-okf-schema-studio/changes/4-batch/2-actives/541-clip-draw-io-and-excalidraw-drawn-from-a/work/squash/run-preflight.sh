#!/usr/bin/env bash
# Direct run of `just preflight` at the worktree's head, with its log named for that head.
set -u
wt="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-541"
work="C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/541-clip-draw-io-and-excalidraw-drawn-from-a/work"
head=$(git -C "$wt" rev-parse HEAD)
log="$work/gates/preflight-${head:0:8}.log"
{
    echo "$head"
    echo "direct run of 'just preflight' by the cr-driver, not 'chantier gate' (chantier.yaml names no long gate)"
    start=$(date +%s)
    just --justfile "$wt/justfile" preflight
    code=$?
    echo "head after the run: $(git -C "$wt" rev-parse HEAD); tracked or untracked changes: $(git -C "$wt" status --porcelain | wc -l)"
    echo "exit $code after $(($(date +%s) - start)) s"
} > "$log" 2>&1
echo "$log"
tail -n 6 "$log"
