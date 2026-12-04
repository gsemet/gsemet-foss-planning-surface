#!/bin/sh
# Runs the round 9 and 10 page probe case sets on HEAD (export in out/reports/r11/head) and on the
# worktree, then compares them. Run from the worktree root: sh r11-run-sets.sh
set -e
tree="$(pwd -W)"
here="$(cd "$(dirname "$0")" && pwd -W)"
out="out/reports/r11"
mkdir -p "$out/sets"
for cases in "$here/r10-cases.cjs" "$here/r10-cases-block.cjs" "$here/r9-cases.cjs" "$here/r9-cases-lone.cjs" \
  "$here/r9-cases-footnote.cjs" "$here/r9-htmlblock.cjs" "$here/r11-cases-html.cjs" "$tree"/out/reports/r10/*-cases.cjs; do
  name="$(basename "$cases" .cjs)"
  for side in head new; do
    root="$tree"
    if [ "$side" = head ]; then root="$tree/$out/head"; fi
    node --import "file:///$root/scripts/register-myst-patches.mjs" "$here/r11-page-probe.cjs" "$root" "$cases" \
      > "$out/sets/$name-$side.txt" 2>&1 || echo "FAILED $name $side"
  done
  echo "## $name: $(node "$here/r11-compare.cjs" "$out/sets/$name-head.txt" "$out/sets/$name-new.txt" | tail -1)"
done
