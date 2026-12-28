#!/bin/sh
# c4-run.sh <S1|S2|S3|S4>: break the scratch checkout, rebuild, run the eight walks, restore it.
set -u
W="$(cd "$(dirname "$0")/.." && pwd -W)"
B="$W/scratch/b"
S="$1"
python "$W/verifier/c4-breaks.py" "$B" "$S" || exit 1
git -C "$B" diff --stat -- src
{ npm --prefix "$B" run package:embed && npm --prefix "$B" run bundle:web-host && node "$B/scripts/embed-sample.mjs"; } > "$W/scratch/c4-$S-build.log" 2>&1
echo "build exit $?"
export STUDIO_REQUIRE_CHROMIUM=1
node --test --test-reporter=spec "$B/out/test/host-web/studioInChromium.test.js" > "$W/scratch/c4-$S-page.log" 2>&1
echo "page exit $?"
node --test --test-reporter=spec "--test-name-pattern=autosave and one undo|mode at run time|never overwrites|dispose writes" "$B/out/test/embed/editing.test.js" > "$W/scratch/c4-$S-packed.log" 2>&1
echo "packed exit $?"
git -C "$B" checkout -- src
git -C "$B" status --porcelain -- src
for f in page packed; do
  echo "== $f"
  grep -E "^ℹ (tests|pass|fail|skipped)|^\s*✖|AssertionError|TimeoutError|Error \[|^\s+(message|actual|expected):" "$W/scratch/c4-$S-$f.log" | head -30
done
