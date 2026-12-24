# CR-671 verification, first pass: VERIFIED

Head: 9f63a4294f562760b942d5bdbbcbfb9170168385

open: none

Base of the before: 7d73b50fd81f29d8c802af00940552a810166f0f (origin/main, merge-base of the head).

## Conventions

All claims are judged at 9f63a42 unless they say otherwise. `<W>` is this work folder; commands run from
the CR worktree. "Probe N" is `fnm exec -- node --import ./scripts/register-myst-patches.mjs <W>/verifier/probes/N.js .`
with its whole output in `<W>/verifier/N.log`. Real window lines are in `<W>/verifier/window-run.txt`.
`git rev-parse HEAD` gave 9f63a4294f562760b942d5bdbbcbfb9170168385; `git status --short` is empty.

## 1. The reported sequence: saved on its passage (base refuses)

- `STUDIO_REAL_INPUT_SCENARIO=comment-draft fnm exec -- node out/test/integration/run-tests.js --trusted-only`
  (real VS Code window): `STEP done: real-input (7693 ms)`, `Exit code: 0`. The scenario asserts: another
  program writes the file while the second box is open, Save writes the comment on its passage and keeps
  the outside write. VS Code reported one change per write, `reason` null, not dirty.
- Base, same window, my cut of the scenario: `BEFORE alert after Save: The document changed meanwhile. Try again.`,
  `BEFORE document unchanged: true; Save buttons: 1`, `BEFORE second Save: boxes 1; written false`.
- Probe `probe`: `second comment: ok= true`, `copilot reply kept: true | threads: 2 | beta marked: true`.
- Probe `probe2`: picture with lines added above, one "Yes" cell among ten, five successive outside changes,
  passage changed then restored: all `SAVED`.

## 2. A rewritten passage: alert, Select again, save

- Real window, head: alert "This passage changed while you were writing. Your text is kept.", no Save,
  document unchanged, Select again, a box with the text on the new passage, saved (assertions of the run of claim 1).
- Probe `probe`: `save: false conflict= true ... unchanged: true`, `after Select again: true | remarks marked: true`.

## 3. Removed, or removed and written elsewhere: refused, document unchanged

- Probe `probe`, all `REFUSED conflict=true unchanged=true`: paragraph removed with its word in a new or in
  the previous paragraph; one-word paragraph removed with the word inside another; short paragraph replaced;
  block removed with a twin elsewhere; passage in a twin paragraph; list item; table row; quote; sentence;
  French short sentence; non-latin passage; code line; block comment; identical list items.
- Probe `probe2`: picture address changed, picture removed, "Yes" cell turned "No", row of the "Yes"
  removed, moved passage with no held text: all `REFUSED conflict=true unchanged=true`.
- The `XX` lines of `probe.log` are my probe's expectation, not failures: a passage that is a whole unique
  line, cut and pasted elsewhere ("Done.", "Setup"), is a move, and "Use beta." turned "Use gamma, not
  beta." is another word of the same paragraph changed. Both are accepted by the rule of spec part 1.

## 4. A change during the save

- Probe `probe3`: one change while planning: reply, resolve, reopen, delete, create all `ok=true` (create on
  "beta"). Unending changes (`x3`): reply, resolve, reopen, delete "The document changed meanwhile. Try
  again."; create `conflict=true`, "... can no longer be found for sure", nothing marked.

## 5. Typed text across a full page load, a removed thread, hidden comments

- Real window, head (run of claim 1): Refresh Preview with a comment typed, then the toolbar Refresh with a
  reply typed (`incrementalUpdates` off, full page load): text kept and saved. Thread removed by another
  program: "This thread was removed. Your reply was not sent.", Select again, saved as a new comment.
- My own window steps (`<W>/verifier/probes/mine.py`, run at 9f63a42, `STEP done: real-input (35182 ms)`,
  `Exit code: 0`, lines `MINE`):
  - box hidden by button and by setting: `box=0`, shown again `box=1 input=Hidden draft`, document unchanged;
  - Cancel on a refused box asks "Discard this comment?"; Keep editing keeps the text; a waiting text
    survives a full page load and fills the next box; Discard empties it; an ordinary empty box closes at once;
  - popover hidden and shown: `reply=Hidden reply`; Ctrl+Alt+M over a typed reply: `box=0 ... discard=1`,
    "Discard this reply?"; thread removed while hidden, then shown: alert, `reply buttons: 0`; thread posted
    again: `alert <none>; reply buttons: 1`, text kept.

## 6. Failure messages; no path, no raw error

- Real window, head: delete on a read-only comments file warns "Could not delete the thread: the comments
  file is read-only", file unchanged.
- Probe `probe4`: create, reply, resolve, reopen, delete, move, each with `EACCES`, `ENOSPC` and an uncoded
  error holding a path: "Could not <action>: <reason>" with the reasons of the part 6 table,
  `conflict=undefined`, `unchanged=true`, `raw logged=true`; denied picture: "Could not save the comment: a
  file could not be read".
- Probe `probe2`: errors of the comments file give "read-only", "in use by another program", "the disk is
  full", "an unexpected error occurred"; an entry left in the file is told with the short reason; a reply to
  a removed thread answers `conflict: true` with its alert. No warning or alert holds a path or a code.

## 7. The Copilot canvas in Chromium

`fnm exec -- node scripts/copilot-canvas.mjs` after the bundle, then
`fnm exec -- node --import ./scripts/register-myst-patches.mjs <W>/verifier/probes/canvas.js . <scratch>`
(`canvas.log`):

- Copilot writes just before the save: `save status 200`, "Saved.", both kept, 1 notification; second save
  while the screen still shows the old text: 200, Copilot's change still there, both remarks, 2 notifications.
- Same line: `409`, the draft message and pause of today, `file untouched: true`, 0 notifications.
- Box open while Copilot writes and the canvas refreshes: text kept, saved, both kept, no alert.
- Copilot replies just before the writer's reply is saved: `both replies kept: true`.

## 8. Requirements and documents (spec part 7)

`git diff origin/main...HEAD -- requirements docs CHANGELOG.md .agents/glossary skills`:

- StRS-REVIEW-002: the old sentence replaced and one added, both word for word as part 7; `approved_at` and
  `verified.at` 2026-12-23; no other body text changed (the rest is the derived list of REVIEW-084 and 085).
- StRS-DELIV-006: constraint, diagram and path S2 say the edit is applied again.
- Every SwRS part 7 names is changed; REVIEW-084 and 085 are new, `proposed`; dated entry in `log.md`;
  review-comments doc, canvas doc and both skill copies (identical), glossary "Kept text", CHANGELOG under
  Unreleased.

## 9. Behaviours proved by the forge's checks at 9f63a42

`gh pr checks 793`: `static`, `static-windows`, `embed`, `security`, `viewer-graph`, `visual` 1 to 4,
`checks` pass (head of the PR 9f63a42, `MERGEABLE`, draft). Their tests carry what I did not probe by hand:
the four ways to open a box after Select again, two waiting texts, frames on a picture through a reload, a
reload between Save and its answer (`test/page/modules/commentKeptText.test.ts`), `setText` in the embedded
Studio (`test/host-web/webStudio.test.ts`), one undo per comment (`test/session/`), canvas recovery and
bounded retries (`test/node-services/copilotCanvas.test.ts`).

## 10. Each new test fails on the previous code

Head `test/` on the base code (detached checkout, `tsc -p .`, then `node --test` on
`session/{concurrentComments,commentBoxes,commentFailureMessages}`, `node-services/copilotCanvas`,
`host-web/webStudio`): `tests 23, pass 9, fail 14`. The 9 passing tests are old canvas tests; all 10 new
canvas tests fail on behaviour. The session and host-web files fail to load (modules new in this change), so
their single tests are not judged one by one; the reported sequence itself fails on the base (claim 1).
Exceptions, all on behaviour that does not change: the canvas resource-refresh test of `test/embed/` passes
on the previous code (coder note r1-f, not rerun), and so do by nature the "target moved" case and the
reason table (not run alone).

## 11. Look

Opened each image once. `refused-box.png`, `box-again.png`, `thread-gone.png`, `before-refused-box.png`,
`before-thread-gone.png`: preview only, VS Code dark, made-up text, no user name, no home folder.
`refused-box.png` and `thread-gone.png` follow variant A of mocks 01 and 02: order of elements, buttons,
place of the alert. Pairs and captions: `<W>/verifier/evidence/before-after.md`.

## 12. Speed

- `node <W>/scratch/perf/save-time.js out 7 1` at the head: unchanged 978 ms, appended elsewhere 935 ms,
  paragraph above 1096 ms, all `ok true`. Consistent with the coder's head figures (988, 1075, 1086). The
  base figures of the pull request are the coder's and were not measured again.
- Budgets of REVIEW-051: job `perf` of the heavy run: success.

## 13. Gate and heavy run

- No long gate in the project's rules. Note of `handoff CR-671`: "before first push at 9f63a42: just check:
  release-tests (2) and unit (1 timeout, 1 file over 1800 s) failed under 100% CPU load, each failing file
  rerun alone: pass; every other step pass". `just preflight` itself has no recorded pass; its CI
  counterparts pass at the head (claim 9).
- Heavy run 51479423810 at 9f63a42, read at the end of this pass: `in_progress`, only `visual-2` still
  running; integration 1 to 3, acceptance, perf, stress 1 and 2, static, security, embed and the other visual
  jobs success. Its result is the Driver's to judge.

## Notes for the Driver (no effect on the result)

- PR body, test plan: "New or changed tests (they fail on the previous code)" leaves out the exceptions of
  claim 10. "CI green" is unchecked and the PR's checks are now green. The new real-window test also passed
  at 9f63a42 in this pass, not only before the rebase.
- The speed figures of the PR body were measured on round 1 code (claim 12 measures the head).
