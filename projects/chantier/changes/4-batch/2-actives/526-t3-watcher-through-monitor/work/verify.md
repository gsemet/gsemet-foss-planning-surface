# CR-526: verification

Head: 051ad381e35cfb28befa8cd6fa4b84b5fd3ce231

Base: f2035acc62817e1493614558232ac25e625118bc (origin/main). PR 495: head 051ad38, base main, draft.
First judgment. Windows. Nothing was carried from the stopped verifier: its logs are in
`verifier/stale-18eb1e0/` and prove nothing here; its scripts were rerun at this head.

Notation: `<work>` = this folder; `<head>` = the CR's worktree; `<base>` = a detached worktree at
f2035acc (`<work>/scratch/b`, removed after); `PY` = `<head>/.venv/Scripts/python.exe`; evidence
files are in `<work>/verifier/evidence/`. To rerun: `git worktree add --detach <base> f2035acc`,
`git init <work>/scratch/h`.

## Gates (cited, not rerun)

- `<work>/gates/just-check-051ad38.log`: first line `051ad381e35cfb28befa8cd6fa4b84b5fd3ce231`,
  `2970 passed, 19 skipped in 136.19s`, release notes `ok`.
- `<work>/gates/eval-dry-run-051ad38.log`: first line the same SHA, `dry run: 26 of 26 cases as expected`.
- `$CHANTIER handoff CR-526`: `after r3 at 051ad38: just check: pass (2970 passed, 19 skipped)`,
  `after r3 at 051ad38: just eval-dry-run: pass (26 of 26)`, `gate: waived (O-44, cr)`,
  `[-] long gate waived`. No `scenario` run. CI (Linux, macOS) is the Driver's: not read.

## Claim 1: `chantier host run-watcher`, base and head. PROVEN (051ad38)

Command: `PY <work>/verifier/host_rows_compare.py <head> <base> <work>/scratch/h <work>/verifier/evidence`
(runs `PY -m chantier host run-watcher` with `CHANTIER_HOST` t3code, claude, copilot and each
tree's `src` on `PYTHONPATH`). Full outputs: `host-run-watcher-base-head.txt`, `host-rows-compare.log`.

T3 Code, base: two means (`Run the printed ... verbatim in a background shell (no --stream ...)`,
`... also run the printed watch --once command at each user message.`). Head, exit 0:

```text
run-watcher: Run the watcher (untested)
  Use the first way below whose tool is in this session's own tool list; with none, the last.
  While a batch runs or is paused and your heartbeat is not armed, keep one 30-minute `schedule_task` (...) and its `scheduledTaskId`.
  Its prompt runs `$CHANTIER status`, starts the watcher by this row on its `watch: not running` line, and deletes the task when no batch runs or is paused.
  Delete it with `delete_scheduled_task` when you arm your heartbeat, at your `final` (Foreman) and at the batch's close: never two tasks of yours at once.
  This path was never tried for real here.
  way: Monitor (untested)
    (3 lines: add ` --stream`, 30 minutes; run again at expiry while a batch runs or is paused; none: next message)
    This path was never tried for real here.
  way: a background command (untested)
    (3 lines: as is, ends after each block; `watch --once` at each user message; on the 2 h line with no batch, next message)
    This path was never tried for real here.
```

Claude Code, lines 1 and 3, base then head:

```text
- `Monitor`, with no timeout, running the command ... as is (it ends with `--stream`).
+ `Monitor`, with its longest timeout (30 minutes), running the command ... as is (it ends with `--stream`).
- On the `no event for <name> in 2 h` line, start again at once as printed, nothing told.
+ At the monitor's expiry, arm it again with the last `still watching` command (else the first) while a batch runs or is paused, else at the user's next message.
```

Other rows and hosts:

```text
t3code: rows base=50 head=50 same capabilities in same order=True printed blocks that differ=['run-watcher']
claude: rows base=50 head=50 same capabilities in same order=True printed blocks that differ=['run-watcher']
copilot: rows base=50 head=50 same capabilities in same order=True printed blocks that differ=[]
t3code.json: changed rows/fields={'run-watcher': ['means', 'ways']} other top-level keys changed=[] rows with ways=['run-watcher']
  run-watcher: head means lengths=[91, 156, 154, 153] mark=untested roles=['foreman', 'chief-of-staff']
    way 'Monitor' mark=untested lengths=[150, 141, 119]
    way 'a background command' mark=untested lengths=[115, 125, 124]
claude-code.json: changed rows/fields={'run-watcher': ['means']} other top-level keys changed=[] rows with ways=[]
  run-watcher: changed means indexes (1-based)=[1, 3]
copilot.json: changed rows/fields={} other top-level keys changed=[] rows with ways=[]
```

The steering brief (`brief chief-of-staff` on t3code) shows the 2-line row at base and the row with
both ways at head (`ways-briefs-lines.log`). `brief foreman` was not run (it needs a batch).

## Claim 2: the watcher's lines. PROVEN by real isolated runs and in-process (051ad38)

Command: `PY <work>/verifier/live_watch.py <head> <base> <work>/scratch <work>/verifier/evidence head`
(then `base`): a scratch git repository and configuration folder per tree, its own board
(`serve --ui none --host 127.0.0.1 --port 0`), compressed test times (`CHANTIER_HUB_TEST_TIMES=0.5:1:8`,
`events.wake_every: 20s`), fake session ids, hosts t3code, claude, copilot. Logs `watch-lines-head.log`,
`watch-lines-base.log`.

Head, t3code (`$C` = the printed uvx command):

```text
$ chantier next            -> watch: not running: for the Chief of Staff, start in the background: $C watch --after 0; ...
$ watch --after 0 --stream -> watch: no seat ... then start again: $C watch --after 0 --stream
$ watch --after 0          -> watch: no seat ... then start again: $C watch --after 0
$ watch --after 0 --stream -> board wrote (move): x; ...
                              watch: p-head (no batch) told up to cursor 1; still watching (if this watcher stops, start again: $C watch --after 1 --stream)
                              watch: no event for p-head (no batch) in 2 h; ended, ... start again in the background now: $C watch --after 1 --stream
$ watch --after 1          -> watch: no event ... start again in the background now: $C watch --after 1
$ watch --after 1 (event)  -> watch: p-head (no batch) still running: ... $C watch --after 2
```

Base against head: `python -I <work>/verifier/diff_logs.py` (`watch-lines-diff.log`):

```text
t3code section A: lines base=16 head=16 2 line(s) differ   (only an added ` --stream`: True, x2)
claude section A: lines base=16 head=16 IDENTICAL
copilot section A: lines base=15 head=15 2 line(s) differ  (only an added ` --stream`: True, x2)
t3code section B: lines base=31 head=31 2 line(s) differ   (only an added ` --stream`: True, x2)
claude section B: lines base=31 head=31 IDENTICAL
copilot section B: lines base=30 head=30 2 line(s) differ  (only an added ` --stream`: True, x2)
```

The differing lines are all from `--stream` runs. Copilot's plain lines are unchanged; a Copilot
watcher run with `--stream` (its row never asks it) now keeps the flag, as spec section 3 says
("whatever the host").

Refusal, stray-server, no-transcript, Foreman and told lines, not reached by the live run, in-process
(`PY <work>/verifier/ways_and_lines.py <head> <base> <work>/scratch <work>/verifier/evidence`, then
`diff_logs.py`):

```text
in-process base t3code stream=True: 0 of 8 restart lines end with --stream
in-process head t3code stream=True: 8 of 8 restart lines end with --stream
in-process head t3code stream=False: 0 of 7 restart lines end with --stream
in-process head claude stream=True: 8 of 8 restart lines end with --stream
in-process head claude stream=False: 7 of 7 restart lines end with --stream
in-process claude, base == head: True
```

Isolation: `server.json holds no server entry after section A: no board was started`; my boards'
PIDs (head 12144 and launcher 22464; base 17972 and 22452) `still running: False` after the runs
(12144 was later reused by an unrelated `fnm.exe`, untouched). The machine's live board, read only,
before and after: `PID 20176, version 0.15.1, port 8765`.

## Claim 3: bad way refused; a way added with no code change. PROVEN (051ad38)

Command: `PY <work>/verifier/ways_and_lines.py ...` runs `chantier --skill <copy of the host files>
host run-watcher` (`ways-briefs-lines.log`).

A third object put between the two shipped ways prints between them, exit 0:
`way: Monitor (untested)`, `way: IsDaemon command (untested)`, `way: a background command (untested)`.

Refusals, each exit 2:

```text
error: host rows: t3code.json: row 38 (`run-watcher`), way 2 is not readable: KeyError('means')
error: host rows: t3code.json: row 38 (`run-watcher`), way 3 is not readable: KeyError('tool')
error: host rows: t3code.json: row 38 (`run-watcher`), way 1 is not readable: KeyError('mark')
error: host rows: t3code.json: row 38 (`run-watcher`), way 2 has mark `tried`: one of proved, untested
error: host rows: t3code.json: row 38 (`run-watcher`), way 2 is not readable: TypeError("string indices must be integers, not 'str'")
error: host rows: t3code.json: row 38 (`run-watcher`), way 1 is not readable: TypeError("'int' object is not iterable")
error: host rows: t3code.json: row 38 (`run-watcher`): `ways` is not a list        (an object; null)
```

A way marked `proved` prints no untested sentence under it, the other way keeps it (exit 0,
`way-proved.log`: way 1 of a copy of `t3code.json` set to `proved`).

## Claim 4: the tests fail on base and pass at head. PROVEN, with the guards named (051ad38)

Files: `test_brief_bytes.py`, `test_host_rows.py`, `test_watch_foreman.py`, `test_watch_stream.py`,
`test_watcher_autostart.py` under `skills/chantier/scripts/cli/tests/`; run with `PY -m pytest -q -p no:cacheprovider`.

- Head tests, head code (`head-tests-on-head.log`): `112 passed in 19.22s`, exit 0.
- Head tests copied into `<base>`, base code on `PYTHONPATH` (`head-tests-on-base.log`):
  `5 failed, 82 passed, 1 error`: `test_host_rows.py` ImportError (`HostWay`);
  `test_a_streaming_watcher_tells_each_block...[0.0]` and `[30.0]`;
  `test_a_streaming_watcher_keeps_stream_in_its_commands_on_any_host[t3code-]`;
  `test_the_foremans_watcher_tells_its_batchs_three_kinds...[running]` and `[paused]`.
- Head `test_host_rows.py` and head `src`, base host data (`head-hostrows-on-base-data.log`):
  `2 failed, 23 passed`: `test_the_t3code_watcher_row_names_its_task_and_its_ways`,
  `test_the_claude_watcher_row_names_the_timeout_and_the_re_arm`.
- Passing on base by design (guards of unchanged behaviour): the claude case of the new stream test,
  the t3code case added to `test_the_watcher_command_streams_on_claude_code_only`.
- `test_brief_bytes.py` only raises two ceilings: the base file on head code (`old-brief-ceilings-on-head.log`):
  `2 failed, 16 passed`: `assert 24476 <= 24400` (chief-of-staff), `assert 22692 <= 22600` (foreman).

## Claim 5: spec sections 4, 5, 6 and the unchanged paths. PROVEN (051ad38)

Commands and whole outputs: `spec-sentences.log`.

- `git diff --stat f2035acc..HEAD -- .../hub/watch_lines.py agents com.github.copilot .../hosts/copilot.json .../topics/watcher-pull.md`: empty, exit 0.
- `git grep -i 'no timeout' f2035acc -- skills/chantier/references docs/proofs agents com.github.copilot README.md`:
  `docs/proofs/claude-code.md:245`, `hosts/claude-code.json:519`. The same on `HEAD`: no output, exit 1.
- `topics/watcher.md:6`: `with no flag added but the one the host row's way names`; the "does not wake
  the session" sentence stays.
- `topics/watcher-lines-p2.md:3`: `The line says "start again in the background now": when the host row
  run-watcher says, with no batch running or paused, to start it at the user's next message, the host row wins ...`
- `topics/host-heartbeat-t3code.md:11`: the paragraph (never armed beside the heartbeat; armed at a
  pause, not at the Foreman's `final`; deleted when the heartbeat is armed again; its wake restarts the watcher).
- `topics/batch-close-p1.md:4`: `Then delete your own scheduled task that the host row run-watcher armed, if any ($CHANTIER host run-watcher).`
- `topics/retro.md:3`: `... and, as the Foreman, delete your own scheduled task that the host row run-watcher armed, if any, before you send final`.
- `README.md:275`, under `## Install`, after the T3 Code block: `chantier fits Claude Code best, notably thanks to its Monitor tool, ...`.
- `docs/proofs/t3code.md` `## run-watcher`: row and ways untested; probe (Claude provider, Windows,
  2026-12-01); `Not seen: the watcher itself under Monitor, a 30-minute expiry, macOS, Linux, Claude Code
  outside T3 Code`; background command and 2-hour stop; scheduled task seen at 55 minutes,
  `delete_scheduled_task was not run`; `### Adding a way`.
- `docs/proofs/claude-code.md` `## run-watcher`: `30 minutes at most`; where seen; the probe; `not seen
  with the watcher itself, on macOS, on Linux, or on Claude Code outside T3 Code`; the expiry rule, untried.
- The probe's statements match `intake/trial-result.md`; "5 by default" matches answer t3-watcher-Q10
  (`02-answers.md`), the 2-hour stop `intake/request.md`.
- `git diff f2035acc..HEAD -- .../topics/watcher-events-p2.md` (the rebase's conflict file): only the CR's
  one sentence differs from main, so main's text is kept.
- `git diff f2035acc..HEAD -- .../hub/watch.py .../hub/autostart.py`: the printed command's form and a
  docstring only; no change to when a watcher ends or what it records.

## Claim 6: the PR's description

- Posted body (`gh pr view 495 --json body`) equals `<work>/pr-body.md` (`diff`: one trailing empty line
  only); `headRefOid` = 051ad381e35cfb28befa8cd6fa4b84b5fd3ce231.
- Holds at the head: the `ways` snippet and "one JSON object, no code change" (claim 3); the Claude row
  sentence and the before/after row texts as instructions (claim 1); the restart lines with `--stream`
  (claim 2); the raised ceilings 24400->24500 and 22600->22700, "two existing test expectations changed"
  (`git diff` of the tests: one in `test_watch_foreman.py`, one in `test_watch_stream.py`); "at the
  monitor's expiry"; the deferring cards; "the two instructions still say to start at once"
  (`git grep`: `watcher-lines-p2.md:5`, `chief-of-staff/SKILL.md:23`); "the watcher's own lifetime and
  the record do not" change; the local gates line.
- UNVERIFIED, to be read as what the instructions say, not as seen behaviour: the Summary's "An agent
  that has the Monitor tool now keeps the watcher running through it, and a 30-minute scheduled task
  covers ...", the "After" column, and every behaviour sentence of Impacts ("is woken by each event
  without restarting the watcher", "also woken every 30 minutes", the Claude Code re-arm). Nothing was
  run under `Monitor` or `schedule_task` here. The Known gaps' **UNVERIFIED** bullet covers the watcher
  under `Monitor`, its expiry and the task's deletion.
- To narrow (suggested): that bullet does not name the 30-minute task as the row words it, never run
  either; only a 55-minute task was seen firing and restarting a watcher (`docs/proofs/t3code.md`).
- "Other hosts do not change": true of their rows and of the lines their rows lead to; the reworded card
  sentences are host-agnostic and a Copilot watcher run with `--stream` keeps the flag (claim 2).
- Test plan: "New or changed tests" and "Evidence before/after" are proven here (claims 4, 1).
  `<CR folder>/evidence/host-run-watcher.txt` was captured at 29db946 with uncommitted changes, not at
  051ad38 as the unchecked line says: this run's `host-run-watcher-base-head.txt` is the capture at 051ad38.

## Observations (no claim failed)

- A way's `means` given as a string is not refused (printed character by character), as a row's `means`
  already does at base; the shipped files are held by the tests' bounds.
- `batch-close-p1.md`: "Never without the yes." now follows the new task-deletion sentence.
- `retro.md` does not repeat the spec's remark that the Chief of Staff in direct mode arms its own task
  at that pause; the row and the heartbeat paragraph say it.

## State left

Worktree clean at 051ad38 (`git status --porcelain`: empty). `<base>` removed (`git worktree remove
--force`, exit 0) and the scratch folders deleted. One stuck `cat` of my own shell command was stopped
by its PID (24004). No process naming this CR folder or `verify526` runs.

VERIFIED

---

## Second pass: the posted description alone, at 051ad38 (its verdict ends the file)

The verdict above is the first judgment's. Claims 1 to 5 are carried from 051ad38: the same head, no
gate or behaviour proof rerun. `<cr>` = the CR folder; `<ev>` = `<work>/verifier/evidence`.

### D1: posted body, head, CI, rendering. PROVEN (051ad38)

- `gh pr view 495 --repo gsemet/chantier --json body` against `<work>/pr-body.md` (`diff`, CR and
  trailing blank lines removed): identical. Kept: `<work>/verifier/pr-body-posted-pass2.md`.
- `gh pr view 495 ... --json headRefOid,isDraft,baseRefName,statusCheckRollup`:
  `051ad381e35cfb28befa8cd6fa4b84b5fd3ce231`, `main`, draft `true`; `just check (ubuntu-latest)`,
  `(macos-latest)`, `(windows-latest)`, `just scenario (ubuntu-latest)`,
  `just eval-dry-run (ubuntu-latest)`: all `SUCCESS`. `git rev-parse origin/main` after a fetch:
  `f2035acc62817e1493614558232ac25e625118bc`.
- `gh api repos/gsemet/chantier/pulls/495 -H "Accept: application/vnd.github.html+json"`
  (`<ev>/pr-body-pass2.html`): the ten `h2` sections in the template's order, one `details`, one
  table, 6 checkboxes all checked, the mermaid block recognised, no image, no `@`. No internal
  reference or role as the doer before `## Internal references`; the work files it names exist.

### D2: Summary, Deliverables, Blast radius, Impacts, Changes. PROVEN but for the remarks below (051ad38)

- Summary, narrowed to "The instructions now have ...": the rows of claim 1; its "before" half:
  `intake/request.md` and the base row.
- Claude Code block: lines 1 and 3 of `<cr>/evidence/host-run-watcher.txt`, shortened as said.
  `sha256sum` of it and of `<ev>/host-run-watcher-base-head.txt`: both `2b9ccedc...`; it names
  `base f2035acc` and `head 051ad381`.
- Restart command block: `<ev>/watch-lines-base.log:74` (t3code, `--stream` run, base)
  `... still watching (if this watcher stops, start again: ... watch --after 1)`; at head (claim 2)
  `... watch --after 1 --stream`.
- Table, ways snippet, mermaid names (`HostRow.ways`, `Watch.stream`, `watch_command(streaming)`),
  Blast radius, Impacts, Changes: `git diff origin/main...HEAD` (23 files: `src/`, cards, host data,
  docs, tests). `hub/watch.py` and `autostart.py` change the printed command and docstrings only.

### D3: Autonomous and Human decisions. PROVEN (051ad38)

- `work/coder/r1.md` to `r3.md` and spec section 5: the two figures (diff of `test_brief_bytes.py`),
  "at the monitor's expiry" for "at the monitor's end", the deferring cards, `--stream` on the "then
  start again" lines, the non-list `ways`, the two changed expectations.
- `02-answers.md` Q1 to Q10, Q15, Q16: the nine bullets match; "the Foreman deletes its own at its
  final report" is the specification's Goal, approved by answer 17.

### D4: Known gaps. PROVEN (051ad38)

- UNVERIFIED and probe bullets: `docs/proofs/t3code.md` `## run-watcher` (probe, Windows, Claude
  provider; task seen at 55 minutes; `delete_scheduled_task` not run).
- Two instructions: `git grep -n "watch: not running" HEAD -- skills agents com.github.copilot
  ':!skills/chantier/scripts'`: the two that start at once with no host-row deferral and for any
  command are `topics/watcher-lines-p2.md:5` and `skills/chief-of-staff/SKILL.md:23`.
- String `means` (new bullet): `PY -I <work>/verifier/pass2.py <head> <cr>/work/scratch <ev>`
  (`pass2-string-means.log`). Way 2 set to `"do it"` prints `d`, `o`, ` `, `i`, `t`, exit 0; a
  row's own `means` as a string does the same at base and head; with a shipped way's `means` a
  string, `test_every_way_has_a_tool_its_means_and_a_mark[t3code]` fails: `assert 9 <= 4`.
- Long gate: `gate: waived (O-44, cr)`, answer 18; CI scenario `SUCCESS` (D1).

### D5: Test plan. ONE CLAIM FAILED (051ad38)

- **FAILED**: "New or changed tests (they fail on the previous code, at `051ad38`)". Some pass on
  the previous code. Same `pass2.py` run (`pass2-guards-on-base.log`), base `f2035acc` code
  (`chantier.__file__` under `<scratch>/b2`) with the head's test files, exit 0:

  ```text
  PASSED test_watch_stream.py::test_a_streaming_watcher_keeps_stream_in_its_commands_on_any_host[claude- --stream]
  PASSED test_watcher_autostart.py::test_the_watcher_command_streams_on_claude_code_only[t3code-False]
  PASSED test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[chief-of-staff]
  PASSED test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[foreman]
  4 passed in 3.57s
  ```

  Claim 4 above already names the first two as guards of unchanged behaviour. To narrow, for
  example: "the tests of the new behaviour fail on the previous code (`f2035ac`); the guards of
  unchanged behaviour (Claude Code's restart commands, T3 Code's first start line) and the two
  raised brief size limits pass there".
- Local gates: `work/gates/just-check-051ad38.log` and `eval-dry-run-051ad38.log`, first lines the
  head's SHA; `2970 passed, 19 skipped`; `dry run: 26 of 26 cases as expected`.
- Evidence: D2, and claim 2 (`watch-lines-base.log` and `-head.log` name their SHAs).
- Review: `$CHANTIER log CR-526`: `r3 approved at 29db946451d2..., committed as 051ad381e35c...`.
- Verified: the first pass's verdict, recorded at 051ad38. CI green: D1.

### Remarks, not counted as failures (to fix in the same edit if wished)

- Impacts, "a T3 Code session is also woken every 30 minutes by the scheduled task or the `Monitor`
  expiry": not so for a session with an armed heartbeat and no `Monitor` (it has no watcher's task;
  its heartbeat runs at 15 minutes by default, `topics/host-heartbeat-t3code.md`). The Deliverables
  table and Human decisions give the heartbeat exception.
- Changes, "means of 1 to 4 lines": the tests hold that count; the CLI prints a way of 0 or of 5
  lines, exit 0 (`pass2-string-means.log`).
- Outside the description: the follow-up `1-inbox/long-gate-after-any-cr-leaves` names only
  `any-cr-leaves-a-batch`, though answer 18 puts this change's Windows run off to it too.

### State left

`pr-body.md` and the PR untouched. Worktree at 051ad38, `git status --porcelain` empty. No worktree
created; the trees `pass2.py` extracted are removed (`scratch left: []`).

NOT VERIFIED

---

## Third pass: the description as posted again, at 051ad38 (its verdict ends the file)

The two verdicts above are the earlier passes'. Claims 1 to 5 and the unchanged text of D2 to D5 are
carried from 051ad38: the same head, no gate or behaviour proof rerun. Judged here: the posted body
and the three edits.

### E1: posted body, head, CI, rendering. PROVEN (051ad38)

- `git rev-parse HEAD`: `051ad381e35cfb28befa8cd6fa4b84b5fd3ce231`; `git status --porcelain`: empty.
- `gh pr view 495 --repo gsemet/chantier --json body --jq .body` (kept:
  `<work>/verifier/pr-body-posted-pass3.md`) against `<work>/pr-body.md` (`diff`, CR and trailing
  blank lines removed): no output, `diff exit 0`.
- The same against `<work>/verifier/pr-body-posted-pass2.md`: three lines differ, `79c79` (Changes,
  `HostWay`), `99c99` (Impacts), `103c103` (Test plan). Nothing else changed.
- `gh pr view 495 ... --json headRefOid,isDraft,baseRefName,state,statusCheckRollup`: head
  `051ad38...`, `main`, draft `true`, `OPEN`; the five checks of D1 all `SUCCESS`.
  `git rev-parse origin/main` after a fetch: `f2035acc62817e1493614558232ac25e625118bc`.
- `gh api repos/gsemet/chantier/pulls/495 -H "Accept: application/vnd.github.html+json"`
  (`<ev>/pr-body-pass3.html`) against `pr-body-pass2.html`: the same counts (`h2` 10, `details` 1,
  `table` 1, checkboxes 6, checked 6, `img` 0, `li` 31, `p` 10), the ten sections in order, the three
  edited paragraphs render whole, no `@` mention, no `STALE`. `grep -i -E "gaeta|C:/Users"` on the
  posted body: nothing, exit 1.

### E2: Test plan, "New or changed tests". PROVEN (051ad38; base f2035ac)

- `git diff f2035acc..HEAD -- skills/chantier/scripts/cli/tests tests`: 5 files. New or changed:
  `test_host_rows.py` (ways, their refusals, the two shipped watcher rows),
  `test_watch_stream.py` (the streaming test's two cases, the new two-host test),
  `test_watch_foreman.py` (one assert, two cases), `test_watcher_autostart.py` (the `t3code-False`
  case), `test_brief_bytes.py` (two ceilings).
- Head tests on base code (`<ev>/head-tests-on-base.log`): `5 failed, 82 passed, 1 error`: the
  streaming test `[0.0]`, `[30.0]` and `[t3code-]`, the Foreman's `[running]` and `[paused]`, and
  `ImportError: cannot import name 'HostWay'` for the whole of `test_host_rows.py`. With head `src`
  and base data (`head-hostrows-on-base-data.log`): `2 failed, 23 passed`, the two shipped rows.
- Head on head (`head-tests-on-head.log`): `112 passed`. 112 - 25 (`test_host_rows.py`) = 87 =
  5 + 82. Of the 82 passing on base, the new or changed cases are the four of
  `pass2-guards-on-base.log` (`4 passed`): the streaming test `[claude- --stream]`,
  `test_the_watcher_command_streams_on_claude_code_only[t3code-False]`, and the brief size test
  `[chief-of-staff]` and `[foreman]`. These are the ones the item names: the first checks Claude
  Code's restart commands, the second asserts no `--stream` on T3 Code's
  `start in the background: ...;` line, the last two carry the raised limits.

### E3: Impacts, the T3 Code wakes. PROVEN as what the instructions say (051ad38)

- `references/hosts/t3code.json`, row `run-watcher`: "While a batch runs or is paused and your
  heartbeat is not armed, keep one 30-minute `schedule_task` ..."; way `Monitor`: "its longest
  timeout (30 minutes); each block (`... still watching`) wakes you", "At its expiry, while a batch
  runs or is paused, run again the command ...".
- `references/topics/host-heartbeat-t3code.md:11-12`: "The watcher's scheduled task (host row
  `run-watcher`) is another task, never armed beside the heartbeat."
- The new sentence carries the heartbeat exception that the second pass's remark asked for. Not seen
  for real: Known gaps' **UNVERIFIED** bullet says so, unchanged.

### E4: Changes, the `HostWay` parenthesis. PROVEN (051ad38)

- `test_host_rows.py`: `MIN_MEANS, MAX_MEANS, MAX_LINE = 2, 4, 160`, `MIN_WAY_MEANS = 1`;
  `test_every_way_has_a_tool_its_means_and_a_mark`, over `HOSTS = ("claude", "copilot", "t3code")`
  (`plugin_files.py:27`), asserts `MIN_WAY_MEANS <= len(w.means) <= MAX_MEANS`; it passes at head
  (E2) and fails on a shipped way's `means` made a string (D4's `pass2-string-means.log`).
- The sentence no longer says the CLI enforces the count, which it does not (same log).

### State left

`pr-body.md` and the PR untouched. Worktree clean at 051ad38. No worktree or scratch tree created.

VERIFIED
