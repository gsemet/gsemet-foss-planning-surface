# CR-748 verification (delta pass after a stack move)

Result: VERIFIED for C1 to C9; C10 UNVERIFIED (CI still running at this head)
Head: fd79289163f0a402931036377d5a7f430778c0b7
Base: 68d5de919fd3f5b1fc4f3d3c511b9c22f09c9450 (old: head a740de45f, base cea3e07f6)
open:
- C10 UNVERIFIED (local check and CI): PR 904 checks pending at fd79289, no `just check` at this head
Evidence: `verifier/evidence/` (unchanged: the results at the new head and base are identical)

## The move

- `git rev-parse HEAD` and `gh pr view 904 --json headRefOid`: fd79289163f0a402931036377d5a7f430778c0b7; `git status --porcelain` empty.
- `git range-diff 27cd6f6..a740de4 68d5de9..fd79289`: the CR's commit differs in context only (`CHANGELOG.md`, `requirements/tiers/log.md`, `confLocator.test.ts`).
- The added and removed lines of `git diff cea3e07f6 a740de45f` and `git diff 68d5de919 fd7928916` are identical (`diff` exit 0); same `--numstat` for all 26 files.
- The base changed, among the CR's files: `CHANGELOG.md`, `log.md`, TRUST-008 (one `tested_in_files` entry), `confLocator.ts` (the fallback candidates are now statted together) and its test. So C6 is judged again.
- `git grep` finds no conflict marker; the log entry sits under `## 2026-12-29`, the changelog line under `## Unreleased` next to the CR-722 line.

## Probe at the new head and base

`verifier/evidence/build.js` transpiled `fd79289:src` and `68d5de9:src` into scratch; `probe.js` ran on real files with each. `diff` of each result with `verifier/evidence/after.txt` and `before.txt`: no difference (exit 0 both). C1 to C7 were therefore seen again, not only carried.

## Claims

C1 VERIFIED (fd79289): resource reads below `..drafts` are read; `../..`, `D:/`, `%2e%2e` and the leaving junction stay refused (probe, identical to `after.txt`).

C2 VERIFIED (fd79289): restricted reads give `hidden-path`; the parent of a home `..home` is too broad (probe, identical).

C3 VERIFIED (fd79289): links and wikilinks into `..drafts` open; leaving links stay blocked (probe, identical).

C4 VERIFIED (fd79289): frontmatter links, set and default roots; controls give E10 or are ignored (probe, identical).

C5 VERIFIED (fd79289): stem `..top` found; a stem only inside `..drafts` not found (probe, identical).

C6 VERIFIED (fd79289): `conf.py` lookup, judged again because the base changed `confLocator.ts`.
- probe at 68d5de9 `none`, at fd79289 `<fx>/ws/conf.py` and `<fx>/ws2/docs/conf.py`; both controls `none`.
- `node --test <scratch build of fd79289>/test/core/myst/confLocator.test.js`: 12 tests, 12 pass, the base's concurrent fallback test and the CR's two-dot test included. Run under the card's way out: the CR adds a case to this file and the base changed its source.

C7 VERIFIED (fd79289): `..drafts/include.md` renders again; the controls stay ignored (probe, identical).

C8 VERIFIED (fd79289 for the unchanged assertions): `git diff --numstat 68d5de919 fd7928916 -- test`: seven files, 0 lines removed in each.
- `confLocator.test.ts` passes at fd79289 (C6).
- the other six files pass: carried from a740de4: the CR's patch is identical and the base did not change them. CI's unit and `static` jobs had not finished at fd79289.

C9 VERIFIED (fd79289): `git grep -n -F 'startsWith("..")' HEAD -- src` finds no line (exit 1). With `'` or a backtick: only `isWithin.ts:10` and `plantUmlIncludes.ts:598`, both with the separator, and `uri.ts:40` (`"../"`). The base's `src` changes add no containment check.

C10 UNVERIFIED (fd79289): local check and CI.
- `gh pr checks 904` at 2026-12-29T14:49Z, run 52544626488 (started 14:45:46Z): `embed`, `security`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `viewer-graph`, `visual-scope` pending; heavy and release jobs skipped. No check had failed or passed.
- Last look before the verdict: `visual-scope` pass; the others pending, now with `visual` to `visual-4` and `equality (1-4)`; none failed.
- `just check`: last pass noted `before first push at a740de45f: just check: pass`, the old head. Not rerun.
- To close: CI of PR 904 green at fd79289.

## Not judged

The PR description (not part of this pass). `chantier log CR-748` (`ship` at 14:46:01Z) reports that its lines 42 and 53 to 55 still name a740de4. No images, so no look.
