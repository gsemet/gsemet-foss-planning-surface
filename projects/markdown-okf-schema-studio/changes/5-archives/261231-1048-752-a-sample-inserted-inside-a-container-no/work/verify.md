# CR-752 verification, third pass (restack on CR-750): VERIFIED

Head: 6294c2359dde3db525a77a947b25448bab5cdc67

- Move judged: b350ed5 (base 9108e58) to 6294c23 (base ccff1d1); code, page tests and docs are byte-identical.
- C1 to C8 run again at this head against the new base; C10 settled from the forge on PR 912.
- Not judged in this pass: the PR description as re-posted at 6294c23.

open: none

## The move

VERIFIED (6294c23): the restack changes nothing of CR-752's work.

- `git range-diff 9108e58b3..b350ed5eb ccff1d106..6294c2359`: second commit `=`; first commit `!` with context lines only (CHANGELOG, `requirements/tiers/log.md`).
- `git diff --stat b350ed5 6294c23 -- src test/page docs skills scripts justfile`: empty. The whole diff is CHANGELOG, `package-lock.json` (js-yaml 4.3.2 to 4.3.3), `requirements/tiers/log.md`, two CR-750 requirement files and its two `test/core/render` tests.
- Base move: `git diff --stat 9108e58b3 ccff1d106 -- src sphinx scripts justfile package.json`: empty.
- Interaction with CR-750: `git show --stat ccff1d106` is tests and requirements only (MYST-005 S11, PREVIEW-004 S5); it shares only `log.md` with CR-752. CR-752 changes nothing under `src/core` or `test/core` (`git diff --stat ccff1d106 HEAD -- src/core test/core`: empty). Both sets of tests pass together: CI static-unit at 6294c23.
- Resolved conflicts: `git diff --numstat ccff1d106 HEAD` is 1 added, 0 removed for CHANGELOG and 14 added, 0 removed for `log.md`, so both sides are kept. One `## 2026-12-30` heading, the CR-750 entry, a blank line, the CR-752 entry. `git diff --check`: clean; no conflict marker in CHANGELOG, `requirements`, `docs`, `src`, `test`.

## Claims C1 to C10

Probes: `verifier/build-at.js` transpiles the `git archive` of `src/` at ccff1d1 (new base) and at 6294c23; then `probe-c1-c7.js` and `probe-c8.js`. The C7 renderer is the worktree's `out/` (`src/core` is the same at both commits).

C1 VERIFIED (6294c23): `evidence/c1-c7-6294c23.txt`: 32 of 32 "base not after, head after".
C2 VERIFIED (6294c23): same file, "C2": the 17 sample actions, list item, same words selected.
C3 VERIFIED (6294c23): same file, "C3": the four nestings; `htmlTable` converts, `tableCaption` wraps.
C4 VERIFIED (6294c23): same file, "C4": the five places.
C5 VERIFIED (6294c23): same file, "C5": wrapping actions as on the base, Mermaid after the list.
C6 VERIFIED (6294c23): same file, "C6": `<br>`, `<div>`, underlined heading.
C7 VERIFIED (6294c23): same file, "C7": 40 of 40 "block unchanged, sample apart". The whole file is identical to the b350ed5 run (`diff` empty), 122 PASS, "failures: 0".
C8 VERIFIED (6294c23): `evidence/c8-6294c23.txt`, identical to the b350ed5 run: base cuts the item, head keeps the list whole, one replacement.
C9 VERIFIED (6294c23): carried from b350ed5: the test files of CR-752 and the raw copy code and tests are unchanged by the move; CI static-unit "check: unit passed" at 6294c23 (`evidence/ci-6294c23.txt`).
C10 VERIFIED (6294c23): `evidence/ci-6294c23.txt`: run 52942830647 `success` at headSha 6294c23, PR 912 head the same. static ("requirements-lint passed", "check: passed"), static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, visual 1 to 4, equality 1 to 4 pass; the real VS Code jobs are skipped on a pull request. `just check` was not run again on this machine at 6294c23: the last local pass is the Driver's note "before push at b350ed5eb", and CI covers its steps at this head (secrets: the `security` job).

## Carried findings

Target line under a list, quote, table or footnote (the first pass's code failure): VERIFIED, carried from b350ed5: `src/` and the page tests are byte-identical. The first pass's description items were proven fixed at b350ed5 (`verify-description.md`).

## Not run

No test suite, `just check`, lint or type check on this machine. No background task started.
