#!/bin/sh
# Baseline (base commit) then head, live journey on chunks and 2m, plain then --profile.
D="$(cd "$(dirname "$0")" && pwd)"
WT=C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-726
cd "$WT" || exit 1
[ -z "$(git status --porcelain)" ] || { echo "dirty worktree"; exit 1; }
trap 'git -C "$WT" checkout -q chantier/batch-16/cr-726-a-keystroke-moves-the-changed-chunks-not' EXIT
for side in before:9f2810ef9dde101d3cbd64d84221cb98970eaab9 after:5b10ba533f687437d8799bb2514e1b3bc81b628f; do
  name=${side%%:*}; sha=${side#*:}
  git checkout -q --detach "$sha" || exit 1
  for mode in live profile; do
    flag=""; [ $mode = profile ] && flag=--profile
    echo "=== $name $mode $sha $(date -u +%H:%M:%S)"
    just perf-campaign --document chunks,2m --journey live $flag > "$D/$name-$mode.log" 2>&1
    echo "exit $?"
    last=$(ls -td out/reports/perf-campaign/*/ | head -1)
    rm -rf "$D/$name-$mode"; cp -r "$last" "$D/$name-$mode"
  done
done
