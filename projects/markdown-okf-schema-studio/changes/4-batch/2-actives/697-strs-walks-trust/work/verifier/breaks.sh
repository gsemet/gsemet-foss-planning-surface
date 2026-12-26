#!/usr/bin/env bash
# Verifier: one temporary break per remaining bench walk (C4). Each file is restored right after its run.
# Usage: bash breaks.sh <worktree> <log folder>
set -u
W="$1"
LOGS="$2"
cd "$W" || exit 1

run() {
  local name="$1" file="$2" expression="$3"
  sed -i "$expression" "$file"
  if git diff --quiet -- "$file"; then echo "$name: the break did not apply"; return; fi
  git diff -U0 -- "$file" | grep -E '^[-+][^-+]' | cut -c1-160 > "$LOGS/verifier-$name.diff"
  if npm run compile > "$LOGS/verifier-$name.log" 2>&1 && npm run bundle >> "$LOGS/verifier-$name.log" 2>&1; then
    STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks >> "$LOGS/verifier-$name.log" 2>&1
    echo "$name: test:walks exit $?"
  else
    echo "$name: build failed"
  fi
  git restore -- "$file"
}

run break3-002S1 src/session/features/rendering.ts 's/^\(\s*\)this\.setResourceRoots(preview, localResourceRoots);/\1localResourceRoots.splice(0, localResourceRoots.length, ...(bundleRoot === undefined ? [] : [bundleRoot]));\n\1this.setResourceRoots(preview, localResourceRoots);/'
run break4-003S1 src/core/security/html-sanitizer.ts 's/^\(\s*\)if (tagName === "script") {/\1if (tagName === "script-kept") {/'
run break5-004S1 src/session/features/hostRequests.ts 's/return this\.manager\.host\.ui\.writeClipboard(message\.text)\.then(/return Promise.resolve().then(/'
run break6-005S1 src/core/preview/previewToolbar.ts 's/aria-label="Refresh preview" title="Refresh preview"/aria-label="Refresh Sphinx preview" title="Refresh preview"/'
run break7-007S1 src/session/features/rendering.ts 's/^\(\s*\)this\.setResourceRoots(preview, localResourceRoots);/\1void fetch("http:\/\/127.0.0.1:59998").catch(() => undefined);\n\1this.setResourceRoots(preview, localResourceRoots);/'

npm run compile > "$LOGS/verifier-rebuild.log" 2>&1 && npm run bundle >> "$LOGS/verifier-rebuild.log" 2>&1
echo "rebuild exit $?"
git status --short
echo "status done"
