# CR-534 conflicts

Restack: `git rebase --onto chantier/batch-11/cr-530-the-heavy-ci-finishes-faster-integration ca022902`
(base head 0efe2ffd). Result: 6975d6b2 (was bf83f676) and 2c9cc9e7 (was 598724b4). No merge commit.

## Conflicted hunks

1. `requirements/tiers/log.md`, commit 1 (bf83f676): base side held the CR-535 entry, CR-534 side the
   "`just check` runs its steps at the same time" entry, both under `## 2026-12-02`. Kept both. The
   file's rule (`project.guidelines.md`, "Log headings": newest first) puts the CR-534 entry on top,
   then CR-535, then CR-530 (unchanged, below).
2. `requirements/tiers/log.md`, commit 2 (598724b4): base side held CR-535, CR-534 side the "visual
   jobs run on a pull request only in their scope" entry. Kept both, the newer CR-534 entry on top of
   the first CR-534 entry. Final order under `## 2026-12-02`: CR-534 visual jobs, CR-534 `just check`,
   CR-535, CR-530.

No generated block conflicted; `just requirements-update` was not needed.

## Auto-merged, read for coherence

`justfile`, `CONTRIBUTING.md`, `AGENTS.md`: CR-530's text (`ci-integration [PART]`, `ci-stress [REPEAT]
[SHARD]`, the legs) and CR-534's text (parallel `check`, `ci-visual-scope`, the scope paragraph) sit in
different lines and agree; checked in `git diff 0efe2ffd HEAD`.

## Semantic conflict found by the gate (no git conflict) and fixed

The first `just check` failed in `unit`: `test/build/visualScope.test.ts` ("the scope list covers every
repository file that the visual stage imports") reported `scripts/drawio-bundle.mjs (imported by
esbuild.mjs)`. CR-535 (already on the base) added a draw.io bundle that `esbuild.mjs` imports; CR-534's
list `scripts/visual-scope-paths.txt` did not know it. Added to the list, next to the Excalidraw
bundle entries: `scripts/drawio-bundle.mjs`, `scripts/drawio-notices.txt` (read by `esbuild.mjs`) and
`vendor/drawio/` (read by the bundle). `scripts/update-drawio-viewer.mjs` is a maintenance tool the
stage does not read, so it is not listed. This edit is in the worktree, NOT committed (my role does not
commit): the rebase's commit 2c9cc9e7 lacks it, and CR-534's driver must commit it (it belongs with
`ci: run the visual jobs ...`).

## Fast gate

Command as run, in the worktree: `just check`.
First run: exit 1, `unit` FAILED (the visualScope test above), the other 14 steps passed.
Second run, after the list edit: exit 0, `check: passed`, all 15 steps passed, total wall time 189.7 s.
