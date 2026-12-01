#!/usr/bin/env bash
# CR-525 probe, from a clean state. Run from the root of a worktree of the recorded commit, after
# `just dev`:
#   bash <CR folder>/work/coder/probe/run.sh                      the record's run
#   bash <CR folder>/work/coder/probe/run.sh --extra <file.json>  with more sources
# --extra: [{ "id", "group": "fail"|"drawn", "kind"?, "expect"?, "source" }]; give an absolute path.
# Writes only under the git-ignored out/cr525/. The whole probe runs twice (about two minutes each);
# each invocation also draws the whole corpus twice itself (R5).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
if [ ! -f package.json ] || [ ! -f scripts/register-myst-patches.mjs ]; then
  echo "run this from the root of the worktree" >&2
  exit 2
fi
files="results.json analysis.json summary.txt counts.json coverage.json mismatches.txt twins.txt outside.json repeat-and-export.json candidates.tsv pictures.jsonl.gz"

rm -rf out/cr525/src out/cr525/page out/cr525/results out/cr525/results-b
mkdir -p out/cr525/src out/cr525/page
cp "$here/probe.ts" "$here/corpus.ts" out/cr525/src/
npx --no-install tsc --ignoreConfig --noEmit --strict --skipLibCheck --target es2022 --module commonjs \
  --moduleResolution bundler --lib es2022,dom,dom.iterable --types node \
  out/cr525/src/probe.ts out/cr525/src/corpus.ts > out/cr525/tsc.log 2>&1
echo "type check of the probe: exit $?"
npx --no-install esbuild out/cr525/src/probe.ts --bundle --platform=node --packages=external \
  --outfile=out/cr525/page/probe.js --log-level=warning || exit 1

for name in results results-b; do
  node --import ./scripts/register-myst-patches.mjs out/cr525/page/probe.js --out "out/cr525/$name" "$@" > "out/cr525/$name.log" 2>&1
  status=$?
  echo "probe into out/cr525/$name: exit $status ($(tail -n 1 "out/cr525/$name.log"))"
  [ "$status" -eq 0 ] || exit "$status"
  python -I -B "$here/../analysis/candidates.py" "out/cr525/$name" "out/cr525/$name/candidates.tsv" > "out/cr525/$name/candidates-totals.txt" || exit 1
  python -I -B "$here/../analysis/pack.py" "out/cr525/$name" "out/cr525/$name/pictures.jsonl.gz" || exit 1
done

for file in $files; do
  if cmp -s "out/cr525/results/$file" "out/cr525/results-b/$file"; then echo "both invocations: same $file"
  else echo "both invocations: DIFFERENT $file"; fi
done
if [ "$#" -eq 0 ]; then
  for file in $files; do
    if cmp -s "out/cr525/results/$file" "$here/../out/$file"; then echo "against the record: same $file"
    else echo "against the record: DIFFERENT $file"; fi
  done
fi
cat out/cr525/results/candidates-totals.txt
git status --porcelain
