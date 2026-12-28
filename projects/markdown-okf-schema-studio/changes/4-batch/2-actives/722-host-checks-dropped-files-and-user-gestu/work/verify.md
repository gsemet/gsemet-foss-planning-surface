# CR-722 verification

Result: VERIFIED (C1 to C7), delta pass after the stack restack
Head: e3929611ab2657224b1090e5fe5c35025cee7f1e
open: none
Note: no local `just check` ran at e392961 (low memory); CI at that head is green (C7).
Note: the refusal notice is screen-reader only, as on the base (see "Observations").

## The delta (judged at e3929611)

Old: 954f4eea..d8d5c685. New: 2d9cffef..e3929611 (one commit, `git log --oneline 2d9cffef..HEAD`).

- CR patch: `git diff <base>..<head> -- . ":(exclude)CHANGELOG.md" ":(exclude)requirements/tiers/log.md"` for both pairs, then `cmp`: `identical` (427 lines, `scratch/old.diff`, `scratch/new.diff`).
- CHANGELOG: `git diff 2d9cffef e3929611 -- CHANGELOG.md` adds only the two CR-722 `fix` lines under `## Unreleased`; no base line removed.
- `requirements/tiers/log.md`: the same command shows only the 7 added lines of the CR-722 entry, with its blank lines. `git diff --check 2d9cffef HEAD`: no output.
- Base move on the drop path: `git diff 954f4eea 2d9cffef -G "isPathWithin|droppedFile|dropReferences|canonicalPath|dataTransfer|'drop'|dropFiles" --stat -- src test/integration test/session test/host-web` lists only `src/page/features/rawCopy.ts`. Its listener is `dragstart` (copy and drag out of the preview). The Explorer drop is handled by `fileDrop.ts`, which neither the base nor the CR changed.
- Head pushed: `git ls-remote` gives e3929611 for the CR branch and 2d9cffef for its base branch; `gh pr view 864` gives head e3929611, `MERGEABLE`, `CLEAN`, draft.

## Claims

C1 to C6 were judged at d8d5c685 on base 954f4eea, Windows 11, targeted files only.
"3 files" = `node scripts/node-test.mjs unit out/test/core/mapping/dropReferences.test.js out/test/session/dropFiles.requirements.test.js out/test/host-web/webHost.test.js`.

C1: VERIFIED, carried from d8d5c68: CR patch identical, base did not change the drop path. At d8d5c685, after `npm run compile`, 3 files: `tests 25, pass 25, fail 0`. On 954f4eea with the head's tests, `droppedFilePath resolves an encoded .. and refuses a network path` fails, `actual 'C:\\ws\\..\\..\\Users\\v\\notes\\secret.md'`. Existing cases unchanged (the diff only adds). Extra `node -e` probe: `%2E%2E`, `C:%2F..` give resolved drive paths; `localhost//server`, `%2F%2Fserver`, `%2F%3F%2FC:` give `undefined`. At e3929611, jobs `static-unit` and `static-windows-unit` of run 52361558836 pass.

C2: VERIFIED, carried from d8d5c68: same reason. `a path that leaves the workspace by an encoded .. is refused without a disk access` passes; on the base it fails, `actual [ { ok: true } ]`, `expected [ { ok: false, reason: 'Only files inside a workspace folder can be dropped.' } ]`.

C3: VERIFIED, carried from d8d5c68: same reason. `real path is outside is refused` and `a link to another workspace folder and a workspace folder that is a link are accepted` pass; both fail on the base. Real Windows junctions with the real `canonicalPath` and `isPathWithin` (`node -e`): junction leading outside `inside? false`; junction to a second folder `true`; workspace folder that is a junction `true`. `..drafts` round: with the base's `sessionDocuments.ts`, `tests 11, pass 10, fail 1` (`a name that starts with .. is inside the workspace, a .. segment is not`); passes at d8d5c685.

C4: VERIFIED, carried from d8d5c68: same reason. `a drop of a good file and a refused one writes only the good one` passes; fails on the base (reads `/w/notes/out.md`). No existing test or assertion changed.

C5: VERIFIED, carried from d8d5c68: CR patch identical, base changed neither the host drop path nor `fileDrop.ts`. `STUDIO_REAL_INPUT_SCENARIO=drop-files`, `npm run test:integration -- --trusted-only`, exit 0 on both runs. On 954f4eea the outside drop wrote `[Outside heading](../../../../../../studio-drop-outside-Ztcfwn/secret.md)`; on d8d5c685 `STEP done: drop-files (7087 ms)`, notice, unchanged source and both normal drops asserted. Images: `verifier/evidence/before-after.md`, looked at then, no user name or home path. The PR body now says what the drop does without the fix (read on the forge at e3929611: "Without the fix, a drop of such an address in a real VS Code window writes a link to the outside file, titled with its heading.").

C6: VERIFIED, carried from d8d5c68: CR patch identical; the heavy jobs were not started again at e3929611. `gh run view 52347446279` (workflow_dispatch, head d8d5c6856a85, attempt 2): `integration (1)`, `(2)`, `(3)` success. Its artifact's `drop-files/after-cream-4-outside.png` is byte-identical to `after-cream-3-image.png`. The run is `failure` through `acceptance (layout-width)` `preview-004-s1-wide-table`, which also fails on `main` at db8e5200 (run 52303464492).

C7: VERIFIED at e3929611. `gh pr checks 864 --watch` ended `wait-end exit=0` (`gates/verifier-ci-e392961.txt`); `gh run view 52361558836`: `headSha e3929611ab26…`, `event pull_request`, `conclusion success`. Pass: static (with `check-no-merge-commits`), static-unit, static-windows, static-windows-unit, security, embed, equality 1-4, visual 1-4, viewer-graph, visual-scope, report, checks. The other jobs are `skipping`. The `just check` half: Driver's note `before first push at d8d5c685: just check: pass`, on the head as rebased then. It was not run again at e3929611 (`conflict-resolver/conflicts.md`: "NOT RUN", low memory); CI ran at that head instead.

## Host matrix

- Windows: C1, job `static-windows-unit` pass at e3929611; real window runs of C5 (d8d5c685).
- Linux: C1 to C3 by job `static-unit` at e3929611; real window by C6 (d8d5c685). macOS: not run on any host; its rows rest on the same POSIX tests.
- Embedded Studio: its drop test passed at d8d5c685; job `embed` pass at e3929611.

## Spec 3.4 and 3.5

Carried from d8d5c68: same 10 files and same `--stat` (218 insertions, 23 deletions) on the new base; no user-gesture code change; EDIT-075 S3 row, `tiers/log.md` entry and CHANGELOG lines present; CI `static` pass at e3929611.

## Observations (no claim fails)

- The refusal notice reaches screen readers only (`.sphinx-preview-selection-status`, `src/core/preview/styles/editModeStyles.ts:88`), as for every drop refusal on the base. The PR body says so.
- The PR description was not judged in this pass. It still names 954f4ee and d8d5c68 as the proof heads of its images, gates and CI boxes.

## Cleanup

The CI watch (host background task) ended by itself, exit 0. No probe app or worktree created. Worktree clean at e3929611.
