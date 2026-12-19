#!/usr/bin/env bash
# Usage: repro.sh <project root> <label> <first run> <last run>
# Runs the host-web edit equality tests of shard 3 (math, comments, diagrams, docs/user/review-comments.md:
# the visual-4 job's share) in the given built checkout, one log per run in logs/ next to this script.
root=$1; label=$2; first=$3; last=$4
here=$(cd "$(dirname "$0")" && pwd)
cd "$root" || exit 2
export STUDIO_EQUALITY_SHARD=3 STUDIO_REQUIRE_CHROMIUM=1
for i in $(seq "$first" "$last"); do
  node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec \
    out/test/host-web/editEqualityInChromium.test.js > "$here/logs/$label-$i.log" 2>&1
  echo "$label run $i exit $?"
done
