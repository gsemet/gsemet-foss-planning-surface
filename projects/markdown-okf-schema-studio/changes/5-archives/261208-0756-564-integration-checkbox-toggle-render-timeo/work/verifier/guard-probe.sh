#!/usr/bin/env bash
# Runs the built guard against variants of the step's source, in the detached verification worktree.
# usage: guard-probe.sh <detached worktree> <base sha>
set -u
wt="$1"
base="$2"
step="test/integration/checkboxToggle.test.ts"
cd "$wt" || exit 1

run_guard() {
  echo "== $1"
  fnm exec -- node --test out/test/build/checkboxToggleRenderWait.test.js >guard.out 2>&1
  echo "exit $?"
  grep -E "AssertionError|^ℹ (pass|fail) " guard.out | head -4
  rm -f guard.out
  git checkout -q -- "$step"
}

git show "$base:$step" >"$step"
run_guard "base step ($base)"
sed -i 's/ && preview\.webviewReady;/;/; s/        && preview\.webviewReady;/        \&\& true;/' "$step"
run_guard "head step without webviewReady"
sed -i 's/&& preview\.shownRequestId === preview\.requestId$/\&\& true/' "$step"
run_guard "head step without shownRequestId === requestId"
sed -i 's/import { currentPreviewFrame, waitFor }/import { currentPreviewFrame, waitFor, waitForRender }/' "$step"
run_guard "head step that imports the harness waitForRender again"
run_guard "head step unchanged"
git status --short
