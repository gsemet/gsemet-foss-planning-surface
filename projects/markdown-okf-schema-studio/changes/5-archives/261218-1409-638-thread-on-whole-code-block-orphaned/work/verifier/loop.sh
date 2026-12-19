#!/bin/sh
# usage: loop.sh <worktree> <label> <n> <logdir>
cd "$1" || exit 2
p=0; f=0
for i in $(seq 1 "$3"); do
  if STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/host-web/hostBridgeInChromium.test.js > "$4/$2-run-$i.log" 2>&1; then p=$((p+1)); else f=$((f+1)); fi
done
echo "$2: runs=$3 pass=$p fail=$f"
