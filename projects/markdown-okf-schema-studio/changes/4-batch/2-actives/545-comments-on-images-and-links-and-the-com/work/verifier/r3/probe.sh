#!/usr/bin/env bash
# CR-545 Verifier, third pass. usage: probe.sh <head|base> <cases name>
# Real drag, Comment, Save (r2/select2.cjs), then layout boxes of source and written pages (r2/pixels.cjs).
V="$(cd "$(dirname "$0")" && pwd -W)"
R2="$(cd "$V/../r2" && pwd -W)"
WT="$(cygpath -m "$HOME")/Projets/markdown-okf-schema-studio.worktrees"
if [ "$1" = head ]; then ROOT="$WT/batch-11-CR-545"; else ROOT="$WT/verify-545-base"; fi
OUT="$WT/batch-11-CR-545/out/verifier-tmp"
mkdir -p "$WT/batch-11-CR-545/out/verifier-pages" "$OUT" "$V/results"
export TEMP="$WT/batch-11-CR-545/out/verifier-pages" TMP="$WT/batch-11-CR-545/out/verifier-pages"
cd "$ROOT" || exit 1
fnm exec -- node --import ./scripts/register-myst-patches.mjs "$R2/select2.cjs" "$ROOT" "$V/$2.cjs" "$OUT/$2-$1.json" > "$OUT/$2-$1.txt" 2>&1
echo "select $1 $2 exit $?"
fnm exec -- node --import ./scripts/register-myst-patches.mjs "$R2/pixels.cjs" "$ROOT" "$OUT/$2-$1.json" "." "$OUT/pixels-$1" > "$OUT/pixels-$2-$1.txt" 2>&1
echo "pixels $1 $2 exit $?"
# Published copies hold <home> in place of the home folder.
for f in "$2-$1.json" "$2-$1.txt" "pixels-$2-$1.txt"; do
  fnm exec -- node "$V/scrub.cjs" "$OUT/$f" "$V/results/$f"
done
