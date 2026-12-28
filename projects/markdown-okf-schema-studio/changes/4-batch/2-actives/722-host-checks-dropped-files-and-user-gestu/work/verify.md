# CR-722 verification

Result: VERIFIED (C1 to C7)
Head: d8d5c6856a85dcd51b154a221c2e05193121d848
open: none
Owed to the PR description (not judged in this pass): the sentence of C5 on the behaviour without the fix.
Note: the refusal notice is screen-reader only, as on the base (see "Observations").

## Claims

Judged at d8d5c685; base 954f4eea. Host: Windows 11. Targeted files only, no full suite.
"3 files" = `node scripts/node-test.mjs unit out/test/core/mapping/dropReferences.test.js out/test/session/dropFiles.requirements.test.js out/test/host-web/webHost.test.js`.

C1: VERIFIED at d8d5c685. Head, after `npm run compile`, 3 files: `tests 25, pass 25, fail 0`. Base (detached worktree of 954f4eea with the head's test files): `droppedFilePath resolves an encoded .. and refuses a network path` fails, `actual 'C:\\ws\\..\\..\\Users\\v\\notes\\secret.md'`. The diff only adds to `dropReferences.test.ts`, so the existing cases are unchanged. Linux: job `static-unit` of run 52347123894 at d8d5c685, `check: unit passed (381.2 s)`. Extra probe of `droppedFilePath` (`node -e` on `out/`): `%2E%2E`, `c%3A/…%2F..`, `C:%2F..` give resolved drive paths; `localhost//server`, `%2F%2Fserver`, `%2F%5Cserver`, `%2F%3F%2FC:` give `undefined`.

C2: VERIFIED at d8d5c685. Head: `a path that leaves the workspace by an encoded .. is refused without a disk access` passes (notice, no read, source unchanged, no lookup). Base: fails, `actual [ { ok: true } ]`, `expected [ { ok: false, reason: 'Only files inside a workspace folder can be dropped.' } ]`.

C3: VERIFIED at d8d5c685. Head: `real path is outside is refused` and `a link to another workspace folder and a workspace folder that is a link are accepted` pass. Base: both fail (`ok: true`; reads `/w/notes/linked.md` instead of `/w2/target.md`). Real Windows junctions with the real `canonicalPath` and `isPathWithin` (`node -e`, in `out/junction-probe`, removed): junction leading outside `inside? false`; junction to a second folder `true`; workspace folder that is a junction `true`.
Round 2 (`..drafts`): head's `dropReferences.ts` and `sourceEdits.ts` with the base's `sessionDocuments.ts`: `tests 11, pass 10, fail 1`, the failure is `a name that starts with .. is inside the workspace, a .. segment is not` (`Only files inside a workspace folder can be dropped.`). It passes at the head. `isPathWithin` probe: `/w/..drafts/a.md` true; `/w/../o.md`, `/x`, other drive false.

C4: VERIFIED at d8d5c685. Head: `a drop of a good file and a refused one writes only the good one` passes; base: fails (reads `/w/notes/out.md`). `git diff 954f4eea..HEAD`: no existing test or assertion changed; the fixture gains `paths.canonicalPath`, `workspace.folders`, their `links`/`folders` options and a `lookups` record.

C5: VERIFIED at d8d5c685 (test behaviour; the PR's sentence is owed, below). One run each, `STUDIO_REAL_INPUT_SCENARIO=drop-files`, `npm run test:integration -- --trusted-only`, exit 0.
Base, tag `before`: `drop-files BEFORE state (not failing): ["notice after the outside drop: got \"\", wanted \"Only files inside a workspace folder can be dropped.\"","source after the outside drop: got \"First paragraph of the page.\\n\\n[Getting started](The%20Guide.md)\\n\\nSecond paragraph of the page.\\n\\n[Outside heading](../../../../../../studio-drop-outside-Ztcfwn/secret.md)\\n\\n![logo](../img/logo.png) [plain](plain.md)\\n\", wanted \"First paragraph of the page.\\n\\n[Getting started](The%20Guide.md)\\n\\nSecond paragraph of the page.\\n\\n![logo](../img/logo.png) [plain](plain.md)\\n\""]`.
So VS Code does accept the unresolved path as inside the folder: the untested point of spec section 2 is settled.
Head, tag `after`: `STEP done: drop-files (7087 ms)`, assertions enforced (notice text, unchanged source, both normal drops). Images: `verifier/evidence/before-after.md`; both looked at, no user name or home path.
The PR body does not say this yet. Sentence to add: "Without the fix, the same drop in a real VS Code window writes a link to the outside file, titled with its heading."

C6: VERIFIED at d8d5c685. `gh run view 52347446279` (workflow_dispatch, head d8d5c6856a85, attempt 2): `integration (1)`, `integration (2)`, `integration (3)` success. Its artifact `e2e-integration-1-attempt-1` holds `drop-files/after-cream-4-outside.png` (Linux), byte-identical to `after-cream-3-image.png` (`cmp`): the third drop changed nothing on screen. Looked at: no user name.
The run as a whole is `failure`: `acceptance (layout-width)`, `preview-004-s1-wide-table`, `Timed out waiting for the rendered Studio webview`, on both attempts. Not this CR's: the same test fails with the same error on `main` at db8e5200, run 52303464492 (job 161756027140), before this branch; the next `main` run that finished green, adea5c41 (52320283788), passed. `report` and `checks` fail as a consequence.

C7: VERIFIED at d8d5c685. Driver's note `before first push at d8d5c685: just check: pass` (log `out/just-check.log` ends `check: passed`; it names no SHA). `gh pr checks 864` at head `d8d5c6856a85…`: every job run is `pass` (static, static-unit, static-windows, static-windows-unit, security, embed, equality 1-4, visual 1-4, viewer-graph, checks, report); the rest are `skipping`. The head sits on its stack base (`merge-base` = 954f4eea, the base branch's tip).

## Host matrix (d8d5c685)

- Windows: C1, job `static-windows-unit` pass, and the real window runs of C5.
- Linux: C1 to C3 by job `static-unit`; real window by C6. macOS: not run on any host; its rows rest on the same POSIX tests.
- Embedded Studio: `a dropped project file stays inside the workspace folder by its real path too` passes (3 files), job `embed` pass.

## Spec 3.4 and 3.5 (d8d5c685)

`git diff --stat 954f4eea...HEAD`: 10 files; no change to `hostRequests.ts` or `htmlExport.ts` (no user-gesture code change). EDIT-075 S3 row, `tiers/log.md` dated 2026-12-28 and the CHANGELOG `fix` lines are in the diff; CI `static` pass.

## Observations (no claim fails)

- "The existing notice shows" (spec 3.3, PR "Impacts") reaches screen readers only: `.sphinx-preview-selection-status` is 1 px and clipped (`src/core/preview/styles/editModeStyles.ts:88`). A sighted writer whose whole drop is refused sees nothing happen. True of every drop refusal on the base too; a candidate for the backlog. The one visible change of this CR (a file behind a link that leaves the workspace) is therefore refused silently on screen.
- The seven other `startsWith("..")` copies listed in `coder/r2.md` were not studied.

## Cleanup

The dependency junction in the base worktree was unlinked first, then the detached worktree `out/vb` removed (`node_modules` intact). No `Code` process left; no background task running. Worktree clean at d8d5c685.
