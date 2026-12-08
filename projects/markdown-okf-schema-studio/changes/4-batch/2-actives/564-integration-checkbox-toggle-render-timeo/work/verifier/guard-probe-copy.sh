#!/usr/bin/env bash
# Runs the built guard against variants of the step's source, on a copy outside the worktree
# (the guard reads <three levels above itself>/test/integration/checkboxToggle.test.ts).
# usage: guard-probe-copy.sh <worktree> <base sha> <empty folder>
set -u
wt="$1"
base="$2"
copy="$3"
step="test/integration/checkboxToggle.test.ts"
mkdir -p "$copy/out/test/build" "$copy/test/integration"
cp "$wt/out/test/build/checkboxToggleRenderWait.test.js" "$copy/out/test/build/"

head_step() { git -C "$wt" show "HEAD:$step" >"$copy/$step"; }
run_guard() {
  echo "== $1"
  (cd "$copy" && fnm exec --using="$(cat "$wt/.nvmrc")" -- node --test out/test/build/checkboxToggleRenderWait.test.js >guard.out 2>&1)
  echo "exit $?"
  grep -E "AssertionError|^ℹ (pass|fail) " "$copy/guard.out" | head -4
  rm -f "$copy/guard.out"
}

git -C "$wt" show "$base:$step" >"$copy/$step"
run_guard "base step ($base)"
head_step; sed -i 's/&& preview\.webviewReady;/\&\& true;/' "$copy/$step"
run_guard "head step without webviewReady"
head_step; sed -i 's/&& preview\.shownRequestId === preview\.requestId$/\&\& true/' "$copy/$step"
run_guard "head step without shownRequestId === requestId"
head_step; sed -i 's/import { currentPreviewFrame, waitFor }/import { currentPreviewFrame, waitFor, waitForRender }/' "$copy/$step"
run_guard "head step that imports the harness waitForRender again"
head_step
run_guard "head step unchanged"
