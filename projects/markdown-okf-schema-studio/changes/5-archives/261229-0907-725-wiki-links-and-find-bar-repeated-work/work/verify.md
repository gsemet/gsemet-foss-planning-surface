# CR-725 verification

Result: VERIFIED (delta pass after a stack restack with a conflict)
Head: 5eb9a89dacbbced4ddcb2c5cb07a79a984af1fbd
open: C11, **UNVERIFIED:** PR 873 CI at this head is still queued or running (only `visual-scope` has passed), and `just check` has not passed as one run. Read `gh pr checks 873` before relying on this head.

## Delta judged

Judged at `5eb9a89dacbbced4ddcb2c5cb07a79a984af1fbd` (written `5eb9a89` below), new base `5719cf5d` (CR-730); before this, `c104449` on `c83b861`, VERIFIED.
`git rev-parse HEAD`, `gh pr view 873` -> both `5eb9a89...`, `baseRefOid 5719cf5d...`, `mergeable MERGEABLE`; `git status --porcelain` empty.

- `git range-diff c83b8613..c104449c 5719cf5d..5eb9a89d`: commits 1 and 3 `=`; commit 2 `!` only in the context lines of `CHANGELOG.md`.
- `git diff --name-only c104449c 5eb9a89d`: `CHANGELOG.md`, `requirements/tiers/log.md`, `SwRS-...-EDIT-049.md`, `src/page/features/{blankLines,blankRunHosts}.ts`, `test/page/{blankRunSearch,runtimeBlankLinesContainers}.test.ts`: the files of the base commit `5719cf5d`. So every source, test and `package.json` file of the CR has the content approved at `c104449`.
- Files changed by both: `CHANGELOG.md` and `requirements/tiers/log.md`. The added and removed lines of the CR on them are the same before and after (`diff` of `git diff -U0`: `same`; numstat `1 0` and `9 0` both times, so no line of CR-730 is removed).
- `git grep` for conflict markers at `5eb9a89d`: no match (exit 1); `git diff --check 5719cf5d 5eb9a89d`: exit 0.

## Claims

No test, measure, suite or gate was run in this pass: the CR's patch did not change, and what the base changed alone touches no claim. Proof commands and outputs of the carried claims are those recorded for `c104449`; evidence in `<work>/verifier/evidence/`.

C1: met, carried from c104449: CR patch unchanged. 20 wiki links, 10,001 files, median of 7: before 170.5 ms, after 37.6 ms, recomputed from the raw samples of `<work>/coder/measure/c1-*` (Coder's figures, not measured again).
C2: met, carried from c104449: CR patch unchanged. `c2-find-bar.cjs`, 2,032,661 characters, medians: next characters 220.4/222.1 -> 64.5/65.8 ms, search after an edit 220.6/225.4 -> 94.5/99.4 ms, first 200.8/205.5 -> 190.1/189.9 ms, Enter about unchanged when paused (`c2-enter-paused-*.txt`).
C3: met, carried from c104449: CR patch unchanged. `node scripts/node-test.mjs verifier out/test/session/wikiSearchKept.requirements.test.js` -> 7 pass after, 1 pass 6 fail on `c83b861`; real window `real-window-*.txt`.
C4: met, carried from c104449: CR patch unchanged. Same run, the click, unwatched name, stale path, overtaken, failed and bound tests pass; real window: a kept path deleted without report is searched again.
C5: met, carried from c104449: CR patch unchanged. `out/test/page/findBarReadsInChromium.test.js` with `STUDIO_REQUIRE_CHROMIUM=1` -> 6 pass after, 2 pass 4 fail on `c83b861`; real window: blocks read after are 42 for the first character, 0 for the next ones and options, 1 after one paragraph edit.
C6: met, carried from c104449: CR patch unchanged. "the matches are those of the page as it is after each change" passes; the watched attributes cover every input of `isSkipped`.
C7: met, carried from c104449: CR patch unchanged. PR CI job `visual` (162103699358): `Replace after lines were added above the match sends its new lines and changes it only` passed.
C8: met, carried from c104449: CR patch unchanged. "a closed bar watches nothing, and opening it again finds the new text" passes after, fails before; real window: reopened bar finds the new text (`1 of 1`).
C9: met, carried from c104449: CR patch unchanged. Targeted find bar and links tests: `tests 108, pass 108, fail 0, skipped 0`; the only edits to existing tests are one assertion message, one fake line and one added test.
C10: met, carried from c104449: CR patch unchanged. Heavy run `52406928360` success at `c104449ca...`, job `integration (1)`: `STEP done: find-in-preview (6746 ms)`, `Exit code: 0`. `gh run list --branch <CR branch>` shows no heavy run at `5eb9a89`.
C11: **UNVERIFIED** (5eb9a89). `gh pr checks 873`, read twice: `visual-scope` pass; static, static-unit, static-windows, static-windows-unit, visual 1 to 4, equality 1 to 4, security, embed and viewer-graph `pending` (run `52418277797`, `queued`); heavy jobs skipped on a pull request. No Driver's `before first push at 5eb9a89` note. At the earlier head `c104449` every required job passed, and `just check` failed on this machine in `release-tests` (1) and `unit` (17), in files outside the diff (`<work>/gates/just-check-r4b.log`).

## Other points of the specification

- New Chromium test file in `test:breakout` and in `test/build/test_workflows.py`: carried from c104449: neither `package.json` nor that test changed since.
- CHANGELOG (5eb9a89): the CR's one `perf:` line under Unreleased, above the CR-730 line. Requirements: the CR's `tiers/log.md` entry is kept beside CR-730's; CR-730 changes EDIT-049, the CR PREVIEW-042, 054 and 058, so no file of a requirement is shared.
- Images: none. Before and after: `verifier/evidence/before-after.md`, carried from c104449.
- PR description: not judged in this pass.
- No background task started; no file of the worktree changed.
