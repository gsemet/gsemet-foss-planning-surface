#!/usr/bin/env bash
# CR-545 Verifier, second pass: the head's compiled tests of the changed test files, run in the head tree
# (usage: oldcode.sh head) or in out/verifier-oldcode (oldcode.sh old): f2fb635's sources and compiled
# out/src, with the head's compiled out/test.
V="$(cd "$(dirname "$0")" && pwd -W)"
HEAD_TREE="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545"
if [ "$1" = old ]; then RUN="$HEAD_TREE/out/verifier-oldcode"; else RUN="$HEAD_TREE"; fi
mkdir -p "$HEAD_TREE/out/verifier-pages" "$V/results"
export TEMP="$HEAD_TREE/out/verifier-pages" TMP="$HEAD_TREE/out/verifier-pages" STUDIO_REQUIRE_CHROMIUM=1
T="out/test"
cd "$RUN" && fnm exec -- node --import ./scripts/register-myst-patches.mjs --test \
  "$T/core/comments/inFilePlacement.test.js" "$T/core/export/htmlExport.test.js" "$T/core/mapping/rawCopy.test.js" \
  "$T/core/preview/commentStyles.test.js" "$T/core/render/commentMarkers.test.js" \
  "$T/page/commentInContainerInChromium.test.js" "$T/page/modules/commentDocumentThreads.test.js" \
  "$T/page/widthVerdictsInChromium.test.js" > "$V/results/tests-$1.txt" 2>&1
echo "$1 tests exit $?"
