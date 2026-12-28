#!/bin/sh
# runs20.sh <CR worktree>: build at its head, then run the eight walks 20 times in a row.
set -u
W="$(cd "$(dirname "$0")/.." && pwd -W)"
CR="$1"
OUT="$W/scratch/c5-20.log"
{ npm --prefix "$CR" run package:embed && npm --prefix "$CR" run bundle:web-host && (cd "$CR" && node scripts/embed-sample.mjs); } > "$W/scratch/c5-20-build.log" 2>&1 || { echo "build failed"; exit 1; }
export STUDIO_REQUIRE_CHROMIUM=1
echo "head $(git -C "$CR" rev-parse HEAD)" > "$OUT"
cd "$CR" || exit 1
i=1
while [ "$i" -le 20 ]; do
  echo "===== run $i" >> "$OUT"
  node --test --test-reporter=spec out/test/host-web/studioInChromium.test.js >> "$OUT" 2>&1
  p=$?
  node --test --test-reporter=spec "--test-name-pattern=autosave and one undo|mode at run time|never overwrites|dispose writes" out/test/embed/editing.test.js >> "$OUT" 2>&1
  k=$?
  echo "run $i: page exit $p, packed exit $k"
  i=$((i + 1))
done
echo "passes: $(grep -c '^ℹ pass 4$' "$OUT") of 40 files with 4 passes"
echo "fail lines: $(grep -c '^ℹ fail [1-9]' "$OUT")"
echo "skipped lines: $(grep -c '^ℹ skipped [1-9]' "$OUT")"
echo "calls at try 1: $(grep -c 'was called before the autosave at try 1$' "$OUT") of 80"
echo "calls at a later try: $(grep 'was called before the autosave at try' "$OUT" | grep -vc 'at try 1$')"
