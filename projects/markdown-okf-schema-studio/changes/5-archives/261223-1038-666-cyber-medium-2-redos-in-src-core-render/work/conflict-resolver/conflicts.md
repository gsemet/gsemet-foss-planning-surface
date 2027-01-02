# CR-666 restack onto 46d72ceb (CR-662 branch)
Result: done, 2 of 2 commits, head 171635fc898bc93ad0f36a8fe37198883a602761 (old 2d261f649), no merge commit, tree clean, not pushed.
Fast gate: `fnm exec --using=24 -- just check` -> passed (exit 0, total 1005.8 s, tree still clean). Log: just-check.log.
open: none

## CHANGELOG.md, commit 1 of 2 (9c92c0ca -> 728e09a6)
Both added lines kept under Unreleased: the base's CR-661 line first, then CR-666's.

## CHANGELOG.md, commit 2 of 2 (2d261f64 -> 171635fc)
CR-661's line kept; CR-666's line takes this commit's text (adds `PR #783`), once.

## Auto-merged, checked
- requirements/tiers/log.md: CR-666's 2026-12-23 entry stands above the base's 2026-12-22 entries (CR-661's DIAG-003 entry kept).

---

# Earlier record: CR-666 rebase onto b98e0f31 (CR-665 head)
Result: done, 2 of 2 commits, head bf80f5b7120f74caaf52425dd44cb1b64b098d2b, no merge commit, tree clean, not pushed.
Fast gate: `just check` -> FAILED (release-tests 10 tests, security 1 test), both from this machine's setup; the other 16 steps passed (unit 1204 s).
- release-tests: `Could not read shim file.` (scoop `node` shim); security: es-toolkit `1.52.0` installed, `1.54.0` expected.
After `fnm exec --using=24 -- npm ci`, rerun of the two: `fnm exec --using=24 -- just release-tests security` -> passed (894 and 179, 0 failed).
The full `just check` was not rerun after that; unit and compile ran with es-toolkit 1.52.0 installed (security recompiled with 1.54.0).
open: none

## CHANGELOG.md, commit 1 of 2 (9c92c0ca)
Both added lines kept under Unreleased: CR-665's first, then CR-666's.

## CHANGELOG.md, commit 2 of 2 (2d261f64)
CR-665's line kept; CR-666's line takes this commit's text (adds `PR #783`), once.

## Auto-merged, checked
- src/core/comments/inFileSource.ts: CR-665's changes (copyData, picturesOnly, outermostComments) and ours (noteWrapped reads detailsCloses) are both there; no `detailsClose` call or definition remains in the worktree (node_modules and out excluded).
- requirements/tiers/log.md: CR-666's 2026-12-23 entry above CR-665's 2026-12-22; `requirements_log.py --check` passed.
