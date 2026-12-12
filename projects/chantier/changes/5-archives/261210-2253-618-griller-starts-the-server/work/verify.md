# CR-618 verification

Head: af4b81835e824027caef39d64289c1916acded94

PR: https://github.com/gsemet/chantier/pull/642 (draft, base `main` at cd0e3b22). Every claim below is
judged at `af4b818` unless it names another SHA. Probes ran on a throwaway external planning surface
with its own bare remote, under `work/scratch/verifier/` (removed afterwards), never on the real
surface. Paths are written with `~`. `V/` is `work/verifier/`, `E/` is `work/verifier/evidence/`.

## 1. With no server, `seat` names the command, and it starts a server with no seat that publishes

- `seat` as a session with no seat, no server (`E/after-seat-and-watch.log`, same line in the first run with `--after 0`):

```
seat sess-c env unknown title "" link unknown
transcript uuid-chief
writer: not running: writes to the surface are refused (...)
watch (no seat): for an isolated Griller, on the user's yes, in the background: uvx --from "<head>" chantier --skill "<head>/skills/chantier" --project "<scratch>/projects/demo" watch --no-seat --after 4 --stream
```

- First run (no seat at all, `seat none`): the printed command, run as is as a host background task
  (`E/after-1-griller-watcher.log`):

```
watch: demo from cursor 0 for project, session:uuid-griller; started the board (PID 23692)
board: watches the planning files
```

- `server.json` `server` entry then held `"stop_idle": 1800, "seatless": true`; no `seat.json` was
  written; the lock folder held `uuid-griller.lock` and `uuid-griller.noseat`.
- `file "A Griller idea"`, then `01-intent.md` and `02-answers.md`, with no git command: the bare
  remote got commit `5038f46` holding `01-intent.md`, `02-answers.md`, `intake/request.md`
  (`E/after-5-git.log`: `5038f46 parent fa1d629 chantier: demo: 3 files`).

## 2. A seat holder takes the server over (watcher, then `serve --seat`)

- Run 1. `seat take sess-c` as `uuid-chief`, `03-change-spec.md` written just before, then its
  `watch --after 1 --stream` (`E/after-2-chief-watcher-takes-over.log`):

```
watch: demo from cursor 1 for project, session:uuid-chief; started the board (PID 21432); took over the server a seatless watcher started (PID 23692)
```

  `server` entry: `"seated": true`, no `seatless`. One serve process chain remained. The Griller's
  watcher (`E/after-1-griller-watcher.log`):

```
watch: a Chief of Staff's session took over the surface server of demo (PID 21432); still watching
watch: demo told up to cursor 1; still watching (... watch --no-seat --after 1 --stream)
```

  The late file reached the remote as `3ece4cd` on top of `5038f46`.
- Run 2. Seat naming `sess-c`, no server: the Griller's covered start gave a seatless server
  (PID 55976). Then `serve --seat sess-c --forge-always` (`E/after-4-serve-seat-takes-over.log`):

```
board on http://127.0.0.1:51861/?k=<key> over <scratch>/v/s; took over the server a seatless watcher started (PID 55976)
```

  Entry: `"forge": "always", "seated": true`, PID 64620; 55976 gone. The Griller's watcher printed
  the take-over line once (`E/after-3-griller-watcher-run2.log`).
- No commit lost, no force push (`E/after-5-git.log`): the successive values of the surface's
  `origin/main` (`f1ff353`, `fa1d629`, `5038f46`, `3ece4cd`, `4d57fa1`) are each the child of the
  one before in the bare remote's log, so no update was forced; the local commit `aa228d0` of the
  induced conflict was kept (`## main...origin/main [ahead 1, behind 1]`).

## 3. What the watcher tells

- Run 2, with `seat.json` moved aside for it: a commit pushed from a second clone (`4d57fa1`) plus a
  local edit gave `sync-conflict@1` (source `writer`, written with no seat) and the Griller was told:
  `writer saw a conflict with the remote on projects/demo/changes/1-inbox/a-griller-idea/02-answers.md; ...`;
  later `writer late: 0 paths and 1 commits not pushed since 23:36; ...`
  (`E/after-3-griller-watcher-run2.log`).
- Other lines, the end of a problem, the two ends, the restart rule with a seat held or free:
  `uv run --no-sync pytest -q .../test_watch_seatless.py .../test_writer_commands.py` at `af4b818`:
  `74 passed in 11.62s`.

## 4. Negative cases, and before

- Live writer: `seat` printed no `watch (no seat)` line, with the seat free and with it held. The
  seat holder's own session got none (it gets `watch: not running`).
- Stopped writer and older board: no line (`test_writer_commands.py` cases `stopped`, `older-board`,
  in the 74 passed above).
- `watch --no-seat --once` (`E/after-seat-and-watch.log`):
  `error: watch: --no-seat and --once do not go together`, `[exit 1]`.
- `watch --no-seat` with no session key, exit 1, no `server` entry: `error: watch: this run has no
  session key (the host gave no session id), so no watcher can be told apart for demo; no server
  started; ended (`help griller-offline`): for an isolated Griller, go on locally`.
- Foreman's session refused, dev-build rule, a server started by hand not taken over: cases of
  `test_watch_seatless.py`, in the 74 passed above.
- Before, base `cd0e3b2` (`E/before-seat-and-watch.log`): `chantier: error: unrecognized arguments:
  --no-seat`, `[exit 2]`; `watch --help` holds 0 matches of `--no-seat` (head: 2); `seat` in the
  same state prints no `watch (no seat)` line.
- In-project projects get no line: `hub/autostart.py` `no_seat_line` starts with
  `if not repo.external or holds_seat(transcript): return []` (code read).

## 5. Cards, host rows, docs, rules (spec areas 1, 3, 4, 5)

`git diff origin/main...HEAD` (41 files, +1244/-184), read for `griller-skill.md`,
`topics/{griller-offline,seat,board,watcher}.md`, the three host JSON files, the three
`docs/proofs/*.md`, `docs/web-board.md`, `AGENTS.md`: `griller` added to each `run-watcher` row and
no `run-board` row, marks unchanged, Copilot's row and T3 Code's background way say there is no pull
path, the offer, its refusal cases, take-over, end and restart are in the topic, no `sync now` for
the Griller. The structure tests of the same file (`test_only_the_watcher_row_is_opened_to_the_griller`,
`test_the_cards_and_the_rules_name_the_seatless_watcher`) are in the 74 passed.

## 6. Gates and CI

- Long gate: `work/gates/20261210-231215.log`, first line `gate CR-618 branch
  chantier/batch-35/cr-618-an-isolated-griller-starts-the-surface-s head
  af4b81835e824027caef39d64289c1916acded94`; `result: pass at af4b818...`, wall time 830.1 s.
  `handoff CR-618`: `[x] long gate passed`, rounds 3 of 3. Its transcript's `seatless_griller` step:
  8 checks, all `[x]` (published once, one server after the take-over, no commit rewritten).
- Fast gate, run by me at `af4b818`: `just check-changed origin/main`, exit 0,
  `4254 passed, 39 skipped in 313.15s`, release notes ok (`V/check-changed-af4b818.log`).
- Forge checks at head, read after the probes: `just check` ubuntu, windows 1/2 and 2/2, macOS 1/2,
  `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: pass; `just check
  (macos-latest, 2/2)`: still pending.

## 7. PR description as posted

- Posted body equals `work/pr-body.md` (`diff`, only a trailing newline); head still `af4b818`.
- Summary, Deliverables, Changes, Impacts: match the diff and claims 1 to 4.
- Autonomous decisions: writer audience is `writer/surface.py` `_heard` (seat or watcher, seatless
  included), seen live in claim 3; the `seatless` and `seated` marks and `.noseat` file seen in
  claims 1 and 2; a seat of any project, tested in `test_watch_seatless.py`; issue claim:
  `hub/watch_seatless.py` `self.griller = None`, and `hub/watch.py` `_take_over` returns False for an
  issue Griller, which raises `no_server()` with none found (code read).
- Known gaps: stated truthfully. No real host session was run here either. The three proof pages
  add "unproved on this host" lines for the take-over wake (diff). 120 s is `board/restart.py`
  `WAIT_S = 120.0`. A seatless watcher counts as a watcher for the writer only
  (`test_a_seatless_watcher_is_a_watcher_for_the_writer_only`), so a Griller turned Chief of Staff
  is told `watch: not running`. The start line's restart clause is `hub/watch.py` line 213
  (`autostart.board_clause`), which the seatless watcher inherits (code read).
- Human decisions: match `02-answers.md` and the specification's decision table.
- Blast radius, Internal references: consistent with the diff and the record. No `issue:` line in
  `STATUS.md`. No image in the PR.
- Test plan, "Local gates" box: claim 6. "Review: approved at `af4b818` (carried from `08f2999`:
  same tree)": `log CR-618` holds `move d1e0944..08f2999 (conflict) inspector approved at
  08f2999dfa60...`; `git rev-parse 08f2999^{tree} af4b818^{tree}` both print
  `1e3aa211341253f8117e3cbdd1e87f423e02c4b2`.

## Not proved here, for the Driver

- The specification's manual check (acceptance examples 3 and 5 with real agent sessions, asked
  before the PR is called ready) was not run and was not asked of this pass. It stays owed; the PR
  body declares it as UNVERIFIED.

## Observations (no claim fails on them)

- At a take-over during a conflict, the new server's writer appends a new `sync-conflict@1` (journal
  seq 2, then 3), so the Griller's watcher tells the same episode twice; the topic asks the agent to
  say it once per episode.
- The conflict line the Griller receives is addressed "for the Chief of Staff".

## 8. Description pass on the posted body (judged at af4b818)

- `gh pr view 642 --json headRefOid,body,title,baseRefName`: head `af4b81835e824027caef39d64289c1916acded94`,
  base `main`, draft. The body piped to `diff --strip-trailing-cr - work/pr-body.md` differs by one
  trailing empty line only.
- It renders: headings, lists, one closed code fence, one `<details>` fold with its blank lines; no image,
  no empty section, no `STALE` mark, no path or username.
- The two wording lines of the first pass are applied ("and the size limit of the Griller's brief";
  "4254 passed, 39 skipped"). The other claims are those of claim 7, at the same head.
- "CI green" box, `gh pr checks 642`: `just check` ubuntu, windows 1/2 and 2/2, macOS 1/2,
  `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: pass;
  `just check (macos-latest, 2/2)`: pending, as the box says. `AGENTS.md`: macOS never fails the run.
- "Review" box: `log CR-618` holds `move d1e0944..08f2999 (conflict) inspector approved at
  08f2999dfa60...`; `git rev-parse "08f2999^{tree}" "af4b818^{tree}"` prints
  `1e3aa211341253f8117e3cbdd1e87f423e02c4b2` twice.

VERIFIED
