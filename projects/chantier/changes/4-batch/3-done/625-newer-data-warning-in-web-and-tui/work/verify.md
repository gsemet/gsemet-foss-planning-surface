# CR-625 verification

Head: 0d41fc79128a0cff61da38de7b33908be02cdeed

PR https://github.com/gsemet/chantier/pull/650, base `6a0e121`. Every claim below is judged at
`0d41fc7` unless it says `6a0e121`. Probe scripts: `work/verifier/`. Images and pairs:
`work/verifier/evidence/before-after.md`. All runs were on throwaway checkouts (a clone of the head,
a detached worktree of the base) serving scratch surfaces made from `docs/demo/`, `HOME` and
`CHANTIER_CONFIG_HOME` redirected; they are removed. Keys are written `<key>`.

## 1. Gate and CI

SHA `0d41fc7`. Command: first and last line of `work/gates/20261211-154808.log`, and
`chantier handoff CR-625 --batch batch-35`.

```
gate CR-625 branch chantier/batch-35/cr-625-warn-on-data-from-a-newer-chantier-the-b head 0d41fc79128a0cff61da38de7b33908be02cdeed
result: pass at 0d41fc79128a0cff61da38de7b33908be02cdeed
handoff:   [x] long gate passed (gate CR-625 scenario --lease <n>; ...)
handoff: PR: https://github.com/gsemet/chantier/pull/650; head 0d41fc7
```

The log also warns that two scenario units ran over their time budget (`stack` 791.2 s > 750 s,
`surface-board` 837.9 s > 780 s); the gate passed.

Command: `gh pr view 650 --repo gsemet/chantier --json headRefOid,statusCheckRollup`: head
`0d41fc79...`; `just check` (ubuntu, macos 1/2 and 2/2, windows 1/2 and 2/2), `just scenario
(ubuntu-latest)` and `just eval-dry-run` (ubuntu, windows): all `SUCCESS`.

## 2. Before: the base shows nothing

SHA `6a0e121`. Command: `uv run --script flow.py <base> <surface> evidence before 0.18.0`.

```
board.get newer before the raise: (no `newer` field)
raised by hand: __version__ = "0.18.0"
90 s after the raise, banner (home, triage, config): None None None
triage controls after: {'#new disabled': False, 'cards draggable=true': 11, ...}
write after the raise (move to P4): 200 {"ok": true, ...}
```

`tui.py <base> <surface>` with the base build raised: no line with the newer words.

## 3. Build on disk raised: banner within a tick, no reload

SHA `0d41fc7`. Command: `uv run --script flow.py <head> <surface> evidence after 0.18.0`.

```
board.get newer before the raise: None
banner before the raise (home, triage, config): None None None
write before the raise (move to P4): 200 {"ok": true, "lines": ["triaged .../2-backlog/P4/typo-confirmation-email (P4)"], ...}
raised by hand: __version__ = "0.18.0"
banner on home page, no reload, after 46 s: Some data was written by a newer version of chantier. This board runs 0.17.0 and is read-only: update chantier and restart the board (chantier serve --restart). | this board's build on disk is now 0.18.0
banner on triage page, no reload, after 46 s: (the same)
board.get newer after: {'since': '2026-06-18T10:30:00Z', 'running': '0.17.0', 'cause': "this board's build on disk is now 0.18.0"}
write after the raise (move to P4): 409 "refused: data written by a newer chantier; this board (0.17.0) is read-only until it is restarted on the newer build (chantier serve --restart)"
phone banner: (the same)
fresh pages home (*, shop-api), inbox (shop-api, *), batch, triage, costs mobile-app, config, help: banner shown: True | dismiss buttons in notice: 0
french: Des données ont été écrites par une version plus récente de chantier. Ce board tourne en 0.17.0 et est en lecture seule : ...
version written back to 0.17.0, 75 s later: newer unchanged | banner still on the first page: True
browser errors: none
```

`pages.py` on a board holding a finding: `prs`, `history`, `dashboard` (`shop-api` and `*`):
`banner shown: True`. So the banner is on every page, cannot be dismissed, and stays once found.

## 4. Write controls disabled in the web client

SHA `0d41fc7`, same `flow.py` run.

```
triage controls after: {'#new disabled': True, 'cards draggable=true': 0, 'cards draggable=false': 11, 'selbar buttons': {the seven moves, 'Group', 'Label…': 'disabled', '✕': 'enabled'}, 'ungroup (enabled/disabled)': (0, 3), 'declare-batch disabled': [True]}
journal rescan disabled after: True
open editor Save disabled after: True
pending config Save disabled after: [True]
config controls after: {'enabled': 0, 'disabled': 574}      (before: enabled 412, disabled 162)
panel Edit button disabled (freshly loaded page): True
```

The Griller's send button was not driven: the web client draws no Grill button as shipped
(`GRILL_BUTTON = false`, `js/panel/griller.js`); the server's refusal of `griller.send` is in 6.

## 5. `chantier live`

SHA `0d41fc7`. Command: `uv run --script tui.py <head> <surface> [image]` (`chantier live --once`).

```
newer data: Some data was written by a newer version of chantier. This board runs 0.17.0 and is read-only: update
chantier and restart the board (chantier serve --restart). Cause: this board's build on disk is now 0.18.0
chantier live  /home/demo/planning-surface
```

The TUI's own check (TUI build 0.17.0, board 0.18.0, the board's `newer` null):

```
newer data: Some data was written by a newer version of chantier. This chantier live runs 0.17.0: update chantier and
restart chantier live.
```

## 6. Read-only: what is refused, what stays

SHA `0d41fc7`. Command: `python ops_probe.py <surface> 0.17.0` under a finding.

```
ops the server names in welcome: 28 | covered here: True | not covered: []
refused, HTTP and WebSocket, private key, 409 with the exact line: backlog.new, backlog.move, backlog.labels,
  backlog.group, backlog.ungroup, backlog.file, journal.rescan, config.put, griller.send, cli.run
backlog.next_batch: 409 (it is a write of write_api.WRITES)
cli.run text: refused: data written by a newer chantier; this board (0.17.0) is read-only: restart it on the server's machine (chantier serve --restart there)
surface HEAD and status unchanged by the refused calls: True
not refused: board.get, project.state, project.tree, project.file, costs.get, costs.recompute, prs.get,
  dashboard.get, history.get, seats.register, journal.get, config.get, writer.sync, griller.get, griller.stop, griller.end
public key: board.get 200 with `newer`; backlog.move 403 (read-only key). No key: backlog.move 401.
```

(`project.file`, `dashboard.get` and `history.get` answered 404 or 400 for the probe's empty
arguments, not the newer refusal.) `server.stop` is allowed: it stopped boards holding a finding
(section 7).

## 7. `serve --restart` ends it

SHA `0d41fc7`. Command: `uv run --script restart.py <head> <surface> <marker> 0.18.0`, with
`chantier serve --restart` run from the scratch surface only.

```
before: PID 23188 | version 0.17.0 | port 53976 | newer: None
write before the raise: 200
banner after 61 s: ... | #new disabled: True
write while the finding holds: 409 "refused: data written by a newer chantier; this board (0.17.0) is read-only until it is restarted on the newer build (chantier serve --restart)"
board stopped: chantier 0.17.0 (PID 23188, <scratch head clone>)
after serve --restart: PID 68084 (another: True) | version 0.18.0 | port 53976
newer: None
the same page, no reload: banner: None | #new disabled: False
write after the restart: 200
a fresh page: banner: None
```

## 8. Same version, a defaults key added: nothing

SHA `0d41fc7`. Command: `python same.py <head> <surface>`, then `tui.py`.

```
added to config/chantier.defaults.yml: probe_added_key: true
75 s later: board PID 68084 version 0.18.0 | newer: None
write (move to P4): 200    write (move back): 200    config.get: 200
live --once: lines with the newer words: []
```

## 9. Other causes

SHA `0d41fc7`. Command: `uv run --script clients.py <surface> ws|http|batch`.

```
no finding: public key chantier-live/99.0.0; private key curl/99.0.0, chantier-live/0.18.0, chantier-live/0.1.0, chantier-live/99.x; no key chantier-remote/99.0.0 (401)
WebSocket, private key, hello chantier-live/99.0.0 -> newer cause 'a client runs chantier-live/99.0.0', write 409
HTTP, private key, User-Agent chantier-remote/99.0.0 -> newer cause 'a client runs chantier-remote/99.0.0', write 409
batch.json version 99.0.0 -> newer cause 'batch.json was written by chantier 99.0.0', write 409
```

`python summary_first.py <surface> <old PID>` (a CR item's `summary.json` given `schema` 99 with no
client connected):

```
first direct write (move to P4): 200
newer: {..., 'cause': 'rate-limit-public-api/summary.json: schema 99, this build reads 1'}
next write (move back): 409 "refused: data written by a newer chantier; this board (0.18.0) is read-only until it is restarted on the newer build (chantier serve --restart)"
```

This also proves the PR's decision that the first direct write passes once.

The journal line `v`, the closed batch's record, `waits.json` and `issues.json` were not driven on a
live board; the new test cases for them were run (section 10).

## 10. Tests, documents and the PR's other statements

- SHA `0d41fc7`. `uv run --directory <worktree> --locked --group dev pytest -q -p no:cacheprovider
  skills/chantier/scripts/cli/tests/test_newer_data.py`: `43 passed in 1.43s` (cases `journal`,
  `batch record`, `history`, `waits`, `issues`, `summary`, among others).
- "They fail on the previous code": the same test file and `conftest.py` on `6a0e121`:
  `ImportError: cannot import name 'newer_data' from 'chantier.core'`.
- `git diff --stat 6a0e121..0d41fc7`: `AGENTS.md`, `docs/server-api.md`, `board-restart.md`,
  `DESIGN.md` ("The newer-data notice") changed, as the specification asks.
- "No file format changes": no `SCHEMA` or `VERSION` constant changes in the source diff (the one
  match is the new `_VERSION_LINE` regex).
- "Command-line runs set it too, with no effect": `git grep "newer_data\.found()"` finds only
  `board/api/ops.py:306` and `board/overview.py:79`.
- "Two test ceilings raised": `test_help_topics.py`, `367_800` to `368_000` and `688_300` to
  `688_500`.
- Known gap, shortcuts: `markdown-editor.js` (Ctrl/Cmd+S) and `griller.js` (Ctrl/Cmd+Enter) call
  save and send without the frozen check; only the buttons are disabled. The server refuses both
  ops (section 6).
- Review box "approved at `0d41fc7` (carried from `d9d8f9d`)": `git range-diff d7c924c7..d9d8f9d
  6a0e121..0d41fc7` gives `1: d9d8f9d3 = 1: 0d41fc79` (identical); the log notes `r1 inspector
  approved at d7c924c7` and `r1 approved at d7c924c7, committed as d9d8f9d`.

## 11. The PR description, as posted (description pass)

SHA `0d41fc7`. Command: `gh pr view 650 --repo gsemet/chantier --json headRefOid,body`: head
`0d41fc79...`. Changed since the full verification: the Test plan boxes, one Known gaps bullet and
the five pairs in Deliverables; the rest was judged there.

- Renders: `gh api repos/gsemet/chantier/pulls/650` as HTML: 10 sections, 5 tables, the fold, 11
  images. Each image downloads (200, image/png) and has the SHA-256 of the evidence file of the same
  name. No flow was rerun.
- Look: the 11 downloaded images, each opened: made-up `/home/demo/...` paths only, no username, no
  home folder.
- Deliverables: the five pairs of `before-after.md` and the own-older image, captioned `6a0e121` and
  `0d41fc7`; no pair is listed as not captured.
- Known gaps, web tests: `test_newer_data.py` lines 219-226 only read the web client's files
  (markup, translation keys, `DESIGN.md`, the refreshed field); no `playwright` or `node` run in
  `tests/`. The browser check at `0d41fc7` is sections 3 and 4.
- Test plan, all six boxes checked: new tests (section 10), `just scenario` (section 1), before and
  after (`before-after.md`), Review (section 10, `chantier log CR-625`: `r1 inspector approved at
  d7c924c7`, `committed as d9d8f9d`), Verified (verdict in the log at `0d41fc7`), CI (`gh pr checks
  650`: the 8 jobs, macOS 2/2 included, `pass`).
- No wording change left; the three of the earlier pass are applied.

## Outside this CR: a board can fail to end on `server.stop` (Windows), already on the base

Not a failure of this CR; for the steering session. One scratch board at `0d41fc7` (PID 63100) did
not end after `serve --restart` sent `server.stop`: `error: board not restarted: chantier serve
0.18.0 (PID 63100) is still stopping after 120 s (its writer's last cycle)`. Cause: on Windows,
CPython 3.15's `_ProactorBasePipeTransport._call_connection_lost` raises `ConnectionResetError` at
`shutdown` and skips the server's detach, so uvicorn's shutdown waits for ever in
`Server.wait_closed`; the writer keeps cycling. It needs a client that reset its connection.

SHA `6a0e121`. Command: `python reset_stop.py <surface>` (100 reset connections, then
`server.stop`) and `python -m asyncio pstree <PID>` on the base board:

```
server.stop: 200 {"stopping": true, "pid": 21112}
server entry gone after 60 s: False | pid 21112
... Server.shutdown app.py:82 > Server.shutdown server.py:297 > wait_for > _wait_tasks_to_complete > Server.wait_closed base_events.py:418
```

`board/app.py` and `uv.lock` are unchanged by this CR (`git diff` of both is empty). CR-624 of this
batch ("the board's process ends within a bounded time", from its branch name) may cover it; not
checked. The message's "(its writer's last cycle)" is wrong in this case.

## Background tasks

All stopped and gone: boards 59320, 26648, 23188, 68084, 46844, 54412, 55352 ended with their own
`server.stop`; 63100 and 21112 (the hung ones) were stopped as host background tasks by id
(`tasklist`: no such process, ports silent). The scratch clones, the base worktree and the scratch
surfaces are removed; the CR's worktree is clean at the head.

VERIFIED
