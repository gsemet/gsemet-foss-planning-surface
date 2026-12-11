# CR-620 verification

Head: 20e09d60b6152013dc374083c6e1fb53b607a977

Base `2b2a9bc` (origin/main). Every claim below is judged at `20e09d6` unless it names the base.
Windows 11, CPython 3.15.2, Chromium (Playwright). Probes in `work/verifier/` (`probe_live.py ws`,
`probe_live.py http`, `probe_ui.py [section]`, `probe_lib.py`), each on a fresh copy of
`docs/demo/` in `work/scratch/`, served by the head's own CLI; the copy is removed. `P:` below is a
`PASS` line printed by the probe. Pictures: `work/verifier/evidence/before-after.md`.

## Gates and CI (cited, not rerun)

- Long gate, `work/gates/20261211-075435.log`, first line: `gate CR-620 branch
  chantier/batch-35/cr-620-notifications-a-live-recent-activity-car head
  20e09d60b6152013dc374083c6e1fb53b607a977`; last: `result: pass at 20e09d6...`. `handoff CR-620`:
  `[x] long gate passed`.
- `gh pr checks 644` at `20e09d6`: 8 pass (`just check` macOS 1/2 and 2/2, ubuntu, windows 1/2 and
  2/2; `eval-dry-run` ubuntu and windows; `just scenario` ubuntu).

## New test

- At `20e09d6`: `pytest test_board_activity_client.py test_board_inbox_design.py` -> `6 passed`.
- At base `2b2a9bc` (the new test file copied into a detached base worktree, since removed):
  `5 failed` (all five cases of the new file). So "they fail on the previous code" holds.

## Live feed (`probe_live.py ws` and `http`, both `RESULT: 0 failed`)

- P: a record event (`note`) shows after about 1.5 s and a journal line after 0.2 s in the open
  card, no reload (a window marker is kept); newest first; markup in a note shows as text.
- P: HTTP long-poll link (`?transport=http`: no WebSocket, `/api/v1/poll` used); same results.
- P: first draw is the last 40 record events; a journal line written before the page opened is not
  shown.
- P: leaving the page ends the `events` subscription; coming back subscribes with
  `{"project":"shop-api","after":2}`; no line lost or doubled (44).
- P: the server restarted with the page open (socket reconnect and poll): lines written while it
  was down appear once, same document (49 of 49).
- P: project switch: another project's lines do not mix; a project with no batch says so.
- P: All projects: `project` and `events` of the three demo projects; each line carries its
  project; leave and reopen, then restart: no loss, no double (45, 47).

## Card behaviour (`probe_ui.py`; `RESULT: 0 failed` for each section's last run)

- Scroll hold, 1400px and 375px: P: `1 new line`, then `2 new lines`; scroll position, offset and
  first visible line unchanged; the button goes to the top and shows them; scrolling to the top by
  hand clears the count; no sideways scroll (page 375/375, list 301/301).
- Filter: P: by CR (any case), who, event text, project; tag names do not match; `No line matches
  the filter`; empty shows all; the kind chips do not filter the card; not in `localStorage`.
- Caret: P: position and selection kept across redraws; `round burst` typed at 500 ms per key
  while 8 to 9 lines arrived reads as typed, caret at 11, all those lines listed.
- Caret on another view (the redraw is shared): P: Configuration, an agent field, `abcdef` caret 3
  kept across three record changes (84 DOM mutations seen); a number field focused: no page error.
- French: P: heading, placeholder, label, `1 nouvelle ligne`, `2 nouvelles lignes`, `Aucune ligne
  ne correspond au filtre`, `Aucun batch ouvert : aucune ligne pour le moment`, `Aucune ligne pour
  le moment`, `2 autres projets ne sont pas affichés`. Event words are Home's (`eventLine`,
  unchanged), including its raw `ready` and `rounds`.
- Batch closing with the page open (`batch.json` and `events.jsonl` moved away): P: record lines go,
  journal lines stay, heading drops the id; the batch back: 40 record lines once (41 with the
  journal line); another batch id: heading follows, no double.
- The stated gap holds: scrolled down when the batch goes, the list says `No batch is open` and a
  new journal line waits behind `1 new line`; the button shows it.
- Limits: P: a fresh page after 45 more events shows exactly 40, `CAP-44` to `CAP-05`; the model
  keeps 2000 lines in all, oldest first dropped (`capped` evaluated in the page); a 400-letter word
  wraps at 375px.
- More than 15 projects: P: 15: no line; 16 and 17 added with the page open: `1 more project is not
  shown`, `2 more projects are not shown`; 15 `project` and 15 `events` subscriptions, none refused.
- Refused project (the page's subscription rewritten to an unknown project): P: over WebSocket it
  is dropped and the others go on; over HTTP the poll answers 404 and no line shows (the stated
  gap; a limit of the unchanged transport, not counted as a failed claim).
- Scopes: P: each scope keeps its own lines; leaving Notifications on All projects ends every
  `events` and `project` subscription (only `board` stays).
- Details: `node`, `details()` of `model/activity.js`: pause -> reason, note; take -> result, r4,
  reason, PR; what `eventLine` already says (gate result, round, order note) is not said twice.
- No `setTimeout`, `setInterval`, `localStorage` or `pref(` in the three new files (count 0 each).
- No page error in any run.

## Found beyond the claims

- GitLab (record PR links turned into MR links): on the project, `CR-141 MR !12 pushed` / `MR !12
  poussée`; on All projects the same line reads `PR !12 pushed` (the words follow the shown
  project's forge, none on All). The spec asks `eventLine`'s words, so not a failed claim; stated
  in the description's Known gaps.
- Input method (`Input.imeSetComposition`, emulated): without a line, `round` commits; a line
  arriving mid-composition empties the field's uncommitted `ro` (the redraw replaces the field).
  No real input method tried. Stated in the description's Known gaps.
- Not the CR's: a board sometimes does not exit after `server.stop` (port closed, process stays),
  4 of 5 at base `2b2a9bc`, 3 of 5 at head: `work/verifier/server-stop-hang.md`. Worth an inbox item.

## Docs and screenshots

- `DESIGN.md` "The Inbox page" has `### Recent activity` and the corrected sentence ("The list
  reads only ..."); the spec's server-unchanged: `git diff --stat 2b2a9bc..HEAD` (15 files) has no
  `board/` or `hub/` file.
- Before and after, four pairs, and the new-lines count (after): captured with
  `docs-screenshots-pr` and the probe; each opened: no username, no home folder. Before has no
  card; after shows it, with the note line `chief-of-staff CR-145 note · the user: the express
  date must not promise Sunday`. The PR's two docs pictures opened: same, pass.

## PR description (PR 644 as posted, head `20e09d6`, draft): description pass

No behaviour probe rerun.

- Head: `gh pr view 644 --json headRefOid` -> `20e09d60b6152013dc374083c6e1fb53b607a977`, equal to
  `git rev-parse HEAD`; `gh pr checks 644` -> 8 pass.
- Renders: the forge's `body_html` shows the sections, both tables, the task list and the Details
  fold; the 10 image links answer 200.
- Images: the 10 downloaded have the same SHA-256 as `work/verifier/evidence/` (`before/` 4,
  `after/` 4 pairs' halves and the two `new-lines-*`); each opened again: no username, no home
  folder (only the demo's `/home/demo/...`). The downloads are removed.
- Matches the diff (`git diff origin/main...HEAD`, 15 files): every claimed change is there, none
  delivered is left out. Facts have their proof above. The Known gaps include the one
  `UNVERIFIED` claim and the GitLab and input-method findings.
- Checked boxes: tests (above), local gate (gate log), evidence (`before-after.md`), Review (`log
  CR-620`: `r2 inspector approved at 2b2a9bc7...`, `r2 approved at 2b2a9bc, committed as
  20e09d60`), Verified (`verdict result=VERIFIED head=20e09d6...`), CI (8 pass).
- Decisions: the Human one is the spec's D2; the Autonomous ones match `work/coder/r1.md` and the
  diff. No `issue:` line in the CR folder, so no ticket.
- The six Wording lines of the pass before the post are applied in the posted body. No new one.

VERIFIED
