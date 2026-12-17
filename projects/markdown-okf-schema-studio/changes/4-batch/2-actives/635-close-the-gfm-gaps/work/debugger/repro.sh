#!/usr/bin/env bash
# Usage: repro.sh <project root> <label> <repetitions>
# Runs the host-web edit equality case "change the frontmatter" of shard 3 (math, comments, diagrams)
# in the given built checkout, <repetitions> times, one log per run next to this script (logs/).
root=$1; label=$2; n=$3
here=$(cd "$(dirname "$0")" && pwd)
cd "$root" || exit 2
export STUDIO_EQUALITY_SHARD=3 STUDIO_REQUIRE_CHROMIUM=1
for i in $(seq 1 "$n"); do
  node --import ./scripts/register-myst-patches.mjs --test --test-name-pattern="an edited Studio is the loaded Studio|change the frontmatter" \
    --test-reporter=spec out/test/host-web/editEqualityInChromium.test.js > "$here/logs/$label-$i.log" 2>&1
  echo "$label run $i exit $?"
done
