# CR-713 verification: VERIFIED
Head: 82a163c93cbda12413b4cf04a4f92ec71afcfbb1
carried from a784667: clean rebase, same tree c4fca9d3 at both, so every claim below holds; description: verify-description.md
open: none
All 14 claims of the specification pass at the head; C14 as amended by the owner's rule (a product bug found by a walk is fixed here).
The product fix acts in an embedded Studio in Chromium, and did not at the base ea03dd80.
Not judged (full pass, left to the closing's check): what the PR description must say. Absent from the posted body
today: one line per step (C3), log links (C7), visual and embed times (C13), full lists (C10, C11); see "Closing".

All claims are judged at a784667d4cc288ef5a87a063675587639adfa3df. Paths below: `work/` is this folder's parent path,
`CR` the CR worktree. PR 855 `headRefOid` is this SHA (draft, open); `git status --porcelain` in CR is empty.

## Claims

C1 PASS. `python work/verifier/counts.py <CR> ea03dd80 a784667d`:
- base ea03dd80: StRS paths 184, without "Tested by" 133, without "Accepted by" 119; EMBED-001 S1-S4 `tests=[]`.
- head: 184, 129, 119; EMBED-001 S1, S2, S3, S4 each `tests=['test/host-web/studioInChromium.test.ts']`, `accepts=['test/embed/editing.test.ts','test/host-web/studioInChromium.test.ts']`.
So 4 paths, 4 tested outside `test/integration/`, 4 accepted; 4 fewer without "Tested by", same without "Accepted by".

C2 PASS. `just requirements-chunks` (exit 0), then `npm run site` (exit 0, "Built static site"). Page `requirements/embed/StRS-MDOKFSTUDIO-EMBED-001/index.html`, chunk text: for each of S1-S4, "Tested by 1: test/host-web/studioInChromium.test.ts" and "Accepted by 2: test/embed/editing.test.ts, test/host-web/studioInChromium.test.ts". Site page: 4 "Tested by", 4 "Accepted by".

C3 PASS for the walks (every step has an assertion in each set); the PR table itself is the closing's. Read at the head; lines: P = `test/host-web/studioInChromium.test.ts`, K = `test/embed/editing.test.ts`.

| Path, step | P | K |
| --- | --- | --- |
| S1 created: text shown, nothing reported | 107-108 | 115-116 |
| S1 edit reported; second edit is a second report | 111-118 | 119-125 |
| S1 leave the block; Ctrl+Z reports the undone text, Ctrl+Y the redone | 120-124 | 127-131 |
| S2 new text on the open block: typing stays, notice offers Reload | 166-170 | 272-276 |
| S2 Reload: new text shown, editor closed, nothing reported | 174-177 | 279-281, 286 |
| S2 Ctrl+Z changes nothing, new text still shown | 178-181 | 283-287 |
| S3 limited: typed text reported before the call resolves | 203-205 | 203-205 |
| S3 editor closes, Edit button goes | 206-207 | 206-207 |
| S3 tick and comment each reported, comment names the user | 210-222 | 210-222 |
| S3 read-only: no Edit button; E, paragraph, checkbox change nothing; Comment unavailable | 225-236 | 226-240 |
| S4 dispose: typed text in the last report before it resolves | 258-260 | 302-304 |
| S4 no frame, no render worker, old `setText` brings nothing | 261-269 | 305-314 |
| S4 new Studio shows the saved text, an edit is reported | 272-278 | 317-323 |

C4 PASS. My own breaks in a detached scratch checkout of the head (never CR), rebuilt each time (`package:embed`, `bundle:web-host`, `embed-sample.mjs`), then both walk sets. Script `work/verifier/c4-run.sh <S1|S2|S3|S4|FIX>`, logs `work/scratch/c4-*.log`. Unbroken build first: 4/4 and 4/4 pass.

| Break | Test page | Packed |
| --- | --- | --- |
| S1 `store.undo` removed | S1 walk fails: timeout in `changesHeard` after Ctrl+Z; 3 pass | scenario 4 fails: same; 3 pass |
| S2 `touchesOpenEdit` returns false | S2 walk fails: waiting for `[data-studio-notice]`; 3 pass | scenario 7 fails: same; 3 pass |
| S3 `setMode` writes nothing first | S3 walk fails: "the text typed in the open block arrives in onChange before setMode resolves", actual `[]`; 3 pass | scenario 5 fails: "onChange is heard before setMode resolves"; 3 pass |
| S4 `dispose` writes nothing first | S4 walk fails: "the last onChange is the text typed and not yet saved, before dispose resolves", actual `[]`; 3 pass | scenario 11 fails: same; 3 pass |
| FIX the new line of `textControls.ts` removed | 4 of 4 fail (select all does not act: "First paragraph.First, edited.") | 4 of 4 fail, same |

C5 PASS. `not yet written` is asserted before the call's result (P 204, 259; K 204, 303). My runs: 5 in a row of the 8 walks on this loaded machine, 40/40 pass, 0 skipped, `setMode` and `dispose` "called before the autosave at try 1" all 20 times (`work/scratch/c5.log`). The 20 runs are the Coder's; I did not repeat 20.

C6 PASS. `git grep -nE "\.fill\(|\.blur\(|addRange|removeAllRanges|createRange|\.select\(\)|postMessage|dispatchEvent|\.clock\b|FakeTimers|addInitScript|Date\.now"` over the two test files and `sampleHarness.ts`. Hits, none in a walk's act: `Date.now` deadline of `noRenderWorkerLeft` (both files); `.select()` in K 169, the clipboard test (no path marker); `addInitScript` in the harness, which only logs `securitypolicyviolation`.

C7 PASS (the links in the PR are the closing's). Run 52253607648 at this head, `STUDIO_REQUIRE_CHROMIUM=1` in `ci-visual` and `ci-embed`.
- `visual` https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52253607648/job/161590740620 : `test:breakout`, the 4 test-page walks pass, tests 154, pass 154, skipped 0.
- `embed` https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52253607648/job/161590400336 : scenarios 4, 5, 7, 11 pass; tests 31, pass 30, skipped 1 (canvas on WebKit, not a walk).
- `package.json` `test:breakout` still lists `out/test/host-web/studioInChromium.test.js`.

C8 PASS. `embed` log: `npm run package:embed && node scripts/copilot-canvas.mjs --package && node scripts/embed-sample.mjs && node scripts/node-test.mjs embed ...`; the `.tgz` of 1.18.0 is packed and the sample built by Vite before the tests.

C9 PASS. CI artifact `reports-embed-attempt-1` (`05-modes/01-limited.png`, `02-read-only.png`, `11-dispose/01-disposed.png`, `02-new-studio.png`) and the 4 images of the CR's `evidence/`: all 8 opened. Limited mode with its comment; read-only without Edit button; empty container; new Studio. No user name, no home folder. Seen: the disabled Comment button looks enabled (the PR's known gap).

C10 PASS (the list in the PR is the closing's). Diff of both walk files read: every earlier assertion is still made, the same or stricter (exact report lists, "Reload reports nothing", not-yet-written asserts, order read around the call). One changed input: the read-only Comment check double-clicks the first word of the typed line, not "Second"; same assertion.

C11 PASS (the list in the PR is the closing's). `counts.py`: 26 embed SwRS, 96 scenarios, 0 without a test marker, base and head. The corrections match the scenario titles: 022 S1 to S7; 020 S1 to S3 (3 tests); 021 S1 removed from the reply test, still held by `test/session/modeGate.test.ts:93` and `:126`; 011 S4 added. Further: EMBED-001 S4 removed from `hostBridgeInChromium` (kept in `webPanel.test.ts`); render scenario 3 001 S4 to S1, with a new assertion.

C12 PASS. `just check` not run here (owed to CI and the Driver). `gh pr checks 855` at this head: every job that ran passes, `static`, `static-unit`, `static-windows`, `static-windows-unit` (the `just check` steps, `check-markers` and `requirements-lint` included) and `security` (detect-secrets); heavy jobs skipped. Driver's note: "before first push at a784667: just check: unit 1 fail (imageRetarget, passes alone, load flake), all other steps pass"; `static-unit` passes that step in CI. No baseline or allowlist file among the 20 changed files.

C13 PASS (the times in the PR are the closing's). CI green as above.

| Job | Spec's before, run 51917245573 | Base ea03dd80, run 52213039407 | Head, run 52253607648 | Three quarters of limit |
| --- | --- | --- | --- | --- |
| `visual` | 6 min 5 s | 8 min 22 s | 8 min 31 s | 9 min |
| `embed` | 2 min 42 s | 2 min 50 s | 2 min 45 s | 11 min 15 s |

`visual` is 29 s under its mark; the base already took 8 min 22 s.

C14 PASS as amended. `git diff --name-only ea03dd80 a784667d`: 0 files under `examples/`, `.github/`, `requirements/tiers/strs`, none of `package.json`, lock, `justfile`; `acceptance_exemption: true` as a field: 0 matches. `src/`: `textControls.ts` (the fix) and `editCommandKey.ts` (comment only), allowed by the owner's standing rule for a bug a walk found (relayed in my prompt).

## The product fix, real flow

Web host of each checkout in Chromium, real keys in a block and a table-cell text box (`work/verifier/keys-probe.cjs`; outputs and images in `work/verifier/evidence/`, `before-after.md`).
- Before (ea03dd80): Ctrl+Z, Ctrl+Y, Ctrl+Shift+Z, Ctrl+A, Ctrl+Shift+K change nothing, in both boxes.
- After (head): undo "charlie line typed" to "... type", redo back; cell "one two typed" to "one two", redo back; Ctrl+Shift+K on line 2 deletes that line only, Ctrl+Z restores it; Ctrl+A selects [0,40] and [0,13]. The application heard no Ctrl key.
- `keys-before-ctrl-a.png` (no selection), `keys-after-ctrl-a.png` (three lines selected): both opened, made-up content, no user name, no home folder.
- VS Code is not embedded: only the web host sets hidden controls or a mode (`src/host-web/webStudio.ts:154-155`, `:289`); `test/page/hostHandBack.test.ts` pins that in VS Code the key is only cancelled. The Copilot canvas uses the web host, so it gets the fix too.

## Closing (information, not judged here)

The posted body has a four-row summary, not a line per step (C3; the table above can serve); no log links (C7); no `visual` and `embed` times (C13; table above); the added or replaced assertions (C10) and corrected markers (C11) only in one line each. It says "No visual change" without a `No screenshot: <reason>` line. "CI green" is unchecked.
