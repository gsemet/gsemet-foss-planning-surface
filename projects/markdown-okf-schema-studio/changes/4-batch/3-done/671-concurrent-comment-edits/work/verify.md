# CR-671 verification, delta pass after a restack: VERIFIED

Head: a81680c210d9d3a0f6c8b78d6ed835f66553d860

open: none

Before: 7441aa373828c167455659ba49f16908f033bb1f (new base, CR-675). Previous pass: 9f63a42 on 7d73b50.
Aggregate CI job `checks` still queued when written; the jobs it needs all pass (claim 9).
No heavy run at a81680c is listed (claim 13).

## Conventions

A claim says the SHA it is judged at. `<W>` is this work folder; commands run from the CR worktree.
"Probe N" is `fnm exec -- node --import ./scripts/register-myst-patches.mjs <W>/verifier/probes/N.js .`
with its whole output in `<W>/verifier/N.log`. Real window lines are in `<W>/verifier/window-run.txt`.
`git rev-parse HEAD` gave a81680c210d9d3a0f6c8b78d6ed835f66553d860; `git status --short` is empty.

## 0. The restack left the CR's patch as it was (a81680c)

- `git diff <base> <head> | grep -E '^[+-]' | grep -vE '^(\+\+\+|---) ' | git hash-object --stdin` for
  7d73b50..9f63a42 and for 7441aa3..a81680c: `old 10cda2fa8073eb91710405bf982dd99d5312070a`,
  `new 10cda2fa8073eb91710405bf982dd99d5312070a`. `git diff 7441aa3 a81680c --check`: clean.
- `git range-diff 7d73b50..9f63a42 7441aa3..a81680c`: one commit, `!` for the context of
  `requirements/tiers/log.md` only (the CR-675 entry now precedes the CR's). So the claims below are carried:
  what the base changed alone touches none.

## 1. The reported sequence: saved on its passage (base refuses)

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

- `STUDIO_REAL_INPUT_SCENARIO=comment-draft fnm exec -- node out/test/integration/run-tests.js --trusted-only`
  (real VS Code window): `STEP done: real-input (7693 ms)`, `Exit code: 0`. The scenario asserts: another
  program writes the file while the second box is open, Save writes the comment on its passage and keeps
  the outside write. VS Code reported one change per write, `reason` null, not dirty.
- Base 7d73b50, same window, my cut of the scenario: `BEFORE alert after Save: The document changed meanwhile. Try again.`,
  `BEFORE document unchanged: true; Save buttons: 1`, `BEFORE second Save: boxes 1; written false`.
- Probe `probe`: `second comment: ok= true`, `copilot reply kept: true | threads: 2 | beta marked: true`.
- Probe `probe2`: picture with lines added above, one "Yes" cell among ten, five successive outside changes,
  passage changed then restored: all `SAVED`.

## 2. A rewritten passage: alert, Select again, save

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

- Real window: alert "This passage changed while you were writing. Your text is kept.", no Save,
  document unchanged, Select again, a box with the text on the new passage, saved (assertions of the run of claim 1).
- Probe `probe`: `save: false conflict= true ... unchanged: true`, `after Select again: true | remarks marked: true`.

## 3. Removed, or removed and written elsewhere: refused, document unchanged

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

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

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

- Probe `probe3`: one change while planning: reply, resolve, reopen, delete, create all `ok=true` (create on
  "beta"). Unending changes (`x3`): reply, resolve, reopen, delete "The document changed meanwhile. Try
  again."; create `conflict=true`, "... can no longer be found for sure", nothing marked.

## 5. Typed text across a full page load, a removed thread, hidden comments

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

- Real window (run of claim 1): Refresh Preview with a comment typed, then the toolbar Refresh with a
  reply typed (`incrementalUpdates` off, full page load): text kept and saved. Thread removed by another
  program: "This thread was removed. Your reply was not sent.", Select again, saved as a new comment.
- My own window steps (`<W>/verifier/probes/mine.py`, `STEP done: real-input (35182 ms)`,
  `Exit code: 0`, lines `MINE`):
  - box hidden by button and by setting: `box=0`, shown again `box=1 input=Hidden draft`, document unchanged;
  - Cancel on a refused box asks "Discard this comment?"; Keep editing keeps the text; a waiting text
    survives a full page load and fills the next box; Discard empties it; an ordinary empty box closes at once;
  - popover hidden and shown: `reply=Hidden reply`; Ctrl+Alt+M over a typed reply: `box=0 ... discard=1`,
    "Discard this reply?"; thread removed while hidden, then shown: alert, `reply buttons: 0`; thread posted
    again: `alert <none>; reply buttons: 1`, text kept.

## 6. Failure messages; no path, no raw error

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

- Real window: delete on a read-only comments file warns "Could not delete the thread: the comments
  file is read-only", file unchanged.
- Probe `probe4`: create, reply, resolve, reopen, delete, move, each with `EACCES`, `ENOSPC` and an uncoded
  error holding a path: "Could not <action>: <reason>" with the reasons of the part 6 table,
  `conflict=undefined`, `unchanged=true`, `raw logged=true`; denied picture: "Could not save the comment: a
  file could not be read".
- Probe `probe2`: errors of the comments file give "read-only", "in use by another program", "the disk is
  full", "an unexpected error occurred"; an entry left in the file is told with the short reason; a reply to
  a removed thread answers `conflict: true` with its alert. No warning or alert holds a path or a code.

## 7. The Copilot canvas in Chromium

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

`fnm exec -- node scripts/copilot-canvas.mjs` after the bundle, then
`fnm exec -- node --import ./scripts/register-myst-patches.mjs <W>/verifier/probes/canvas.js . <scratch>`
(`canvas.log`):

- Copilot writes just before the save: `save status 200`, "Saved.", both kept, 1 notification; second save
  while the screen still shows the old text: 200, Copilot's change still there, both remarks, 2 notifications.
- Same line: `409`, the draft message and pause of today, `file untouched: true`, 0 notifications.
- Box open while Copilot writes and the canvas refreshes: text kept, saved, both kept, no alert.
- Copilot replies just before the writer's reply is saved: `both replies kept: true`.

## 8. Requirements and documents (spec part 7)

Judged at a81680c for the log, the only file whose context moved; the rest carried from 9f63a42: identical lines.

- `git diff 7441aa3 a81680c -- requirements/tiers/log.md`: the CR's entry "A comment typed while the document
  changes is kept: SwRS-MDOKFSTUDIO-REVIEW-084 and 085 added" is added once, under `## 2026-12-23`, after the
  CR-675 entry, with a blank line before its heading and before the next entry. Nothing of CR-675 removed.
- carried from 9f63a42: StRS-REVIEW-002: the old sentence replaced and one added, both word for word as part 7;
  `approved_at` and `verified.at` 2026-12-23; no other body text changed (the rest is the derived list of
  REVIEW-084 and 085). StRS-DELIV-006: constraint, diagram and path S2 say the edit is applied again. Every
  SwRS part 7 names is changed; REVIEW-084 and 085 are new, `proposed`; review-comments doc, canvas doc and
  both skill copies (identical), glossary "Kept text", CHANGELOG under Unreleased.

## 9. Behaviours proved by the forge's checks at a81680c

`gh pr view 793 --json headRefOid,mergeable,isDraft`: a81680c210d9d3a0f6c8b78d6ed835f66553d860, `MERGEABLE`,
draft. `gh pr checks 793` (run 51530325672): `static`, `static-unit`, `static-windows`,
`static-windows-unit`, `security`, `embed`, `viewer-graph`, `visual` 1 to 4, `visual-scope`, `equality` 1 to 4,
`report` pass. `checks`: pending (queued, no runner yet); it only requires the results of the jobs above
(`ci.yml`, job `checks`). `integration`, `acceptance`, `perf`, `stress`, `gallery`, `release-check`,
`toc-loop`: skipping, so not green and not cited as proof.

The unit jobs' tests carry what I did not probe by hand: the four ways to open a box after Select again, two
waiting texts, frames on a picture through a reload, a reload between Save and its answer
(`test/page/modules/commentKeptText.test.ts`), `setText` in the embedded Studio
(`test/host-web/webStudio.test.ts`), one undo per comment (`test/session/`), canvas recovery and bounded
retries (`test/node-services/copilotCanvas.test.ts`).

## 10. Each new test fails on the previous code

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

Head `test/` on the base code (detached checkout of 7d73b50, `tsc -p .`, then `node --test` on
`session/{concurrentComments,commentBoxes,commentFailureMessages}`, `node-services/copilotCanvas`,
`host-web/webStudio`): `tests 23, pass 9, fail 14`. The 9 passing tests are old canvas tests; all 10 new
canvas tests fail on behaviour. The session and host-web files fail to load (modules new in this change), so
their single tests are not judged one by one; the reported sequence itself fails on the base (claim 1).
Exceptions, all on behaviour that does not change: the canvas resource-refresh test of `test/embed/` passes
on the previous code (coder note r1-f, not rerun), and so do by nature the "target moved" case and the
reason table (not run alone).

## 11. Look

carried from 9f63a42: no image new or changed since that pass.

Opened each image once. `refused-box.png`, `box-again.png`, `thread-gone.png`, `before-refused-box.png`,
`before-thread-gone.png`: preview only, VS Code dark, made-up text, no user name, no home folder.
`refused-box.png` and `thread-gone.png` follow variant A of mocks 01 and 02: order of elements, buttons,
place of the alert. Pairs and captions: `<W>/verifier/evidence/before-after.md`.

## 12. Speed

carried from 9f63a42: the CR's added and removed lines are identical (claim 0).

- `node <W>/scratch/perf/save-time.js out 7 1`: unchanged 978 ms, appended elsewhere 935 ms,
  paragraph above 1096 ms, all `ok true`. Consistent with the coder's head figures (988, 1075, 1086). The
  base figures of the pull request are the coder's and were not measured again.
- Budgets of REVIEW-051: job `perf` of the heavy run 51479423810 at 9f63a42: success.

## 13. Gate and heavy run (a81680c)

- No long gate in the project's rules. `handoff CR-671` holds "before first push at 9f63a42: just check:
  release-tests (2) and unit (1 timeout, 1 file over 1800 s) failed under 100% CPU load, each failing file
  rerun alone: pass; every other step pass"; its CI counterparts at a81680c are claim 9.
- `gh run list --branch <CR branch>`: 51530325672 `pull_request` at a81680c (queued, claim 9); heavy run
  51479423810 `workflow_dispatch` at 9f63a42 completed `success`. None with `heavy=true` at a81680c.

## Notes for the Driver (no effect on the result)

- The base now holds CR-675, which changes `src/page/features/scrollCore.ts` and `src/page/runtime.ts`, both
  also changed by this CR (no textual conflict). The real-window claims (1, 2, 5, 6) were judged on the old
  base, and the PR's checks skip `integration` and `acceptance` at a81680c.
- Read `checks` again before counting the PR's CI as green.
