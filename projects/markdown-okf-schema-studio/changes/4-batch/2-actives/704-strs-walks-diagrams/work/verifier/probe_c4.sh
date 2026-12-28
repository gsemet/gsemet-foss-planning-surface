#!/usr/bin/env bash
# C4 probe, one case: the DIAG-004 S1 walk with the watch of included files removed from the built
# session (ignored build output, restored afterwards), then the same walk restored.
# Usage: bash probe_c4.sh <worktree> <backup folder>
set -uo pipefail
repo=$1 backup=$2
built="$repo/out/src/session/features/plantUml.js"
mkdir -p "$backup" && cp -p "$built" "$backup/plantUml.js" || exit 2
trap 'cp -p "$backup/plantUml.js" "$built"; cmp -s "$backup/plantUml.js" "$built" && echo "restored: identical"' EXIT
walk() {
    echo "== $1"
    ( cd "$repo" && STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec \
        --test-name-pattern="includes a file follows" out/test/walks/diagrams.test.js 2>&1 ) \
        | grep -E "✔|✖|ℹ (pass|fail|skipped)|Error|imed out|included" | head -n 14
}
line='preview.plantUml.includeWatch.remember(manager.canonicalPath(answer.watch));'
[ "$(grep -cF "$line" "$built")" = 1 ] || { echo "the line to break is not there once" >&2; exit 2; }
sed -i "s|$line|;|" "$built"
walk "broken: includeWatch.remember removed"
cp -p "$backup/plantUml.js" "$built"
walk "restored"
