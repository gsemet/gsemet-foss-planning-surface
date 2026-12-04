Head: a4b692d6a971f29e86ee66862f9f993b4dc2ec74

# Verification of CR-535 (PR 514) at a4b692d, after the restack move f590181..6d3e09b..a4b692d

Worktree `chantier.worktrees/batch-33-CR-535`, clean, `git rev-parse HEAD` = the SHA above, equal to the
remote branch (`git ls-remote origin <branch>` -> `a4b692d6a971`). The previous judgment (f590181, VERIFIED)
is kept whole in `work/verifier/verify-f590181.md`; its evidence in `work/verifier/evidence/` (`E/` below).
New evidence at this head is named `E/a4b692d-*`. The paths in them have the home folder replaced by `<home>`.

## What the move changed (the delta)

- The CR's own patch: `git range-diff a11c696f..f590181 9eba7e33..HEAD` -> one commit pair `f5901816 ! a4b692d6`;
  the only changed hunk is in `skills/chantier/references/topics/watcher-lines.md`: two neighbour lines
  now read "host row (`$CHANTIER host run-watcher`)" instead of "host row `run-watcher`" (CR-5xx wording
  merged in by the conflict resolution); the CR's own bullet ("A `watch: forge check: ...` line ...") is
  intact (`grep -n "forge check" skills/chantier/references/topics/watcher-lines.md` -> line 4). Every code
  and test hunk of the CR is identical.
- The new base (9eba7e33, CR-533) against the old (a11c696f): `git diff --name-only a11c696f 9eba7e33` = 110 files
  (web client, cost, help, roles data, cards); none under `hub/`, `board/` or the CR's test files; the one the
  CR's `status` lines touch is `commands/batch_status.py` (the neighbour changed `record_costs`: `group_usd`),
  which the CR does not edit.
- So: the claims whose proof runs the hub, the watcher, `status` or the suite are judged again at this head;
  the "fails on the old code" half of the table is carried (the old code and the CR's patch are unchanged).

## Gates and CI (cited, not re-run)

`gh pr checks 514` at a4b692d: `just check (ubuntu-latest) pass`, `just check (macos-latest) pass`,
`just eval-dry-run (ubuntu-latest) pass`; `just check (windows-latest)` and `just scenario (ubuntu-latest)` pending
when read. The long gate is waived for this CR (`gate: waived (O-11, stack): run no long gate; validated by
CR-548`): no gate log to cite, none run here. `just check` on Windows was run here (claim 5.1).

## Part 1: the hypotheses

1.1 (a4b692d) The hub tests pass at the head (the same three files as before):
`uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_hub_connectors.py skills/chantier/scripts/cli/tests/test_forge_hub.py skills/chantier/scripts/cli/tests/test_board_idle.py`
-> `64 passed in 52.86s`, `exit 0` (`E/a4b692d-hub-tests.log`). These hold the H1, H2, H3, H4(a), H5, H6 and H7
cases named in the table of the f590181 judgment.

1.2 (carried from f590181: the CR's patch and the old code are unchanged, `range-diff` above) H2 (4 cases), H3 (3),
H6 (1) and H1 (2) FAIL on the code the head replaced (a11c696f): `12 failed, 52 passed` with the head's 8 changed test
files over `git archive a11c696f` (`E/old-a11c696f-hub-tests.log`, whose first line printed `chantier.__file__` = the
throwaway tree), each for the stated reason (`told == []`, `RuntimeError: a code fault` escaping the cycle,
`['.../pull/9'] == ['.../pull/9', '.../pull/10']`, `KeyError: 'alpha'`). H5 and H7 pass in both builds (cleared); H4(a)
passes in both (cleared); H4(b) was fixed since 0.15.1 by `3161c7fd`
(`git merge-base --is-ancestor 3161c7fd a11c696f` true, `... v0.15.1` false).

1.3 (carried from f590181, the code of `hub/cycle.py` and the tests unchanged by the move: `range-diff` above, and the
tests of 1.1 and 4.1 pass at the head) The hub entry's `error` names an unreadable `batch.json`, a bad link and a raising
provider; one project's or provider's failure leaves the others' `merged@1`.

1.4 (a4b692d) The watcher counts an unreadable `batch.json` as a batch in flight: carried from f590181 (probe
`work/verifier/flight_probe.py`, `E/head-flight-probe.log`: `not valid JSON: watcher in_flight=True; read_followed ->
raises ChantierError: batch.json cannot be read ...; followed_batch -> None`); the code (`hub/watch.py`, `batch_prs.py`)
is unchanged by the move (`git range-diff`: identical hunks). A minor gap stays (no committed test), see N3.

## Part 2: the watcher's net

2.1 (a4b692d) The watch tests pass at the head:
`uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_watch_confirm.py skills/chantier/scripts/cli/tests/test_watch_foreman.py skills/chantier/scripts/cli/tests/test_watch_board.py skills/chantier/scripts/cli/tests/test_watch_events.py`
-> `117 passed in 25.86s`, `exit 0` (`E/a4b692d-watch-tests.log`). They hold the net's cases of f590181 (2.1 to 2.5 there): the
`IDLE`-end line before the end line, `forge check not made:` with its reasons, the gated asks at `still watching` and
wake moments (8 cases), no call at `EVENTS`/`SEAT`/`END`/`--once` (a fake that raises "the net asked"), a merge told once,
and no journal write by the watcher.

2.2 (a4b692d) Real run, offline, `work/verifier/watch_probe.py` at this head (a scratch repository, the head's `chantier serve
--port 0 --stop-idle`, a stub `gh.cmd` first on PATH, no network, the head's `chantier watch --stream --after 0` with
`CHANTIER_HUB_TEST_TIMES=1:1:7200`), `E/a4b692d-watch-probe.log`:
- forge failing: `watch: forge check not made: the forge read failed: gh api graphql: gh: stub forge is down`, printed at each
  `still watching` telling, the watcher running on;
- forge answering the PR merged: `watch: forge check: CR-101 https://github.com/o/r/pull/7 merged on the forge at
  2026-12-01T10:00:00Z into main, not recorded: check the forge, then order merged CR-101 --epoch <n>` before the
  `still watching` line; the journal then holds `2 merged@1 board CR-101 ...` (written by the server's `prs.get`, as the spec
  says, none by the watcher), and the watcher tells it once more as `forge saw merged: CR-101 ... for the steering session:
  order merged CR-101`;
- the stub `gh` log shows three calls, all to the stub (`fail`, `fail`, `merged`), no real forge;
- the board stopped by its own `server.stop` (`{"ok":true,"status":200,"data":{"stopping":true,...}}`), `server entry after
  stop: None`, `address no longer answers: URLError`, `serve exit: 0`.
Difference from the f590181 run, noted: at this run the hub made no read after the stub flipped to `merged` (its entry at the
end still carries the last failure: `read_at: null`, `merged: []`), where at f590181 it made one and showed `merged: [...]`.
The hub's reads are paced by `PushLoop.observed()` (`board/api/push.py`, not in the move's diff) and the machine was running
`just check` and two pytest runs at the same time; the net's own claim does not depend on it (it asks the server, not the hub).
The hub entry's `merged` field written at a read and cleared with the batch is proved by the hub tests of claim 1.1 (pass at
the head), not by this run.

Not exercised by a real run (as at f590181): the `IDLE` end of a batch with an open CR (cannot occur in a real flow), `SEAT`,
`END`, `--once`: covered by the committed tests of 2.1.

## Part 3: `status`

3.1 (a4b692d) Real CLI, offline, `.venv/Scripts/python.exe -I work/verifier/status_probe.py <scratch> <worktree>` (a scratch
git repository, the head's `chantier file`, `open`, `seat`, `foreman set`; a `hub` entry in `server.json` with a live child's
PID), `E/a4b692d-status-probe.log` (exit 0, `cycle_s = 20.0; stale bound = 60.0s`):
- (a) the hub's `merged` list holds CR-101 and the journal has no `merged@1`: `forge hub: CR-101
  https://github.com/o/r/pull/7 merged on the forge at 2026-12-01T10:00:00Z in the hub's last read, the journal has no merged
  line for it; for the steering session: check the forge, then order merged CR-101`; merged into another CR: `... check the
  forge: not landed, tell the user, record nothing until CR-9 lands`; no line for a PR that is not the CR's recorded link (a3)
  nor for an entry with no `merged` field (a4);
- (b) no line when the journal holds `merged@1` (b1) nor when the record holds the CR merged (b2); control b0 (journal
  restored): the line is back;
- (c) `; its last read of the forge is <t>, so a merge since then is not shown here` with no hub (`none yet`), an idle hub, an
  entry with no `read_at` (`none yet`) and a read 4 cycles old; absent with a read 2 cycles old (c4b) and a recent one (c5);
- (d) an unreadable `batch.json`: `status` exits 2, `error: <home>\...\batch.json is not valid JSON: Expecting property
  name enclosed in double quotes ...`, "no batch" nowhere.

3.2 (a4b692d) `status` makes no forge call: `test_watch_confirm.py::test_status_names_a_merge_the_hub_read_and_the_journal_lacks_and_a_stale_read[*]`
(10 cases, `connectors.read` replaced by a function that raises `AssertionError("status called the forge")`) are in the 117
passed of 2.1; and in the full run of 5.1.

3.3 (carried from f590181: `status/` untouched by the CR, `git diff 9eba7e33 HEAD --name-only | grep status/` empty)
`STATUS.json` has no new field; `STATUS.md` does not carry the lines (`hub/lines.watch_lines` is called only by
`commands/batch_status.py` and `batch_status_since.py`).

## Part 4: documents, and what stays published

4.1 (a4b692d) `merged@1`'s payload and `schemas.json` are unchanged: `git diff 9eba7e33 HEAD --name-only | grep -c schemas.json`
-> `0`; `git diff 9eba7e33 HEAD -- .../hub/schemas.py` changes only the docstring and `merged@1`'s duplicate-key lambda
(`("merged", batch, cr, pr, bool(landed_with))`). No file under `board/api` or `board/prs.py` in the diff (`git diff --name-only
9eba7e33 HEAD | grep -E "board/api|prs.py"` -> empty); the only `hub/batch_prs.py` hit is the CR's own.

4.2 (a4b692d) The card sentence is in `references/topics/watcher-lines.md` (line 4, `grep -n "forge check"`), after the move's
neighbour rewording (see the delta). The spec named `watcher-lines-p2.md`, which no longer exists since `cb81bc15` joined the pages.

4.3 (a4b692d) No sentence left that says one query per project: `grep -rniE "one query per project|sit in one repository"
--include=*.md --include=*.py --include=*.json . --exclude-dir=.venv --exclude-dir=node_modules` -> no output.

## Short check run here

5.1 (a4b692d) `just check` on Windows in the worktree: ruff `All checks passed!`, mypy `Success: no issues found in 572 source
files`, `uv lock --check` ok, biome `Checked 189 files`, `3214 passed, 39 skipped in 450.27s (0:07:30)`, `release-notes:
docs/release-notes/2026-11-23-v0.15.1/release-notes.md ok`, `exit 0` (`E/a4b692d-just-check.log`). The count is higher than
f590181's 3146 because the new base brought tests, not because of this CR.

## Notes (not blocking)

- N1 and N2, N4 of f590181 stand (see `verifier/verify-f590181.md`): the description's `STATUS.md` sentence is checked by the
  description pass, and the net's spacing is `max(events.wake_every, 3 cycles)`, declared in the PR.
- N3 No committed test for an unreadable `batch.json` counted in flight (proved by the probe of claim 1.4).
- N5 The probe's watcher left its lock files held after the run (a `chantier watch` of mine, not stopped by name); the scratch
  folder `work/scratch/w4` was removed once the locks were released.

## Verdict

The move changed one hunk of the CR (a card line's neighbours); every behaviour claim holds again at
a4b692d6a971f29e86ee66862f9f993b4dc2ec74 (hub 64 passed, watcher 117 passed, `status` and watcher probes, `just check` 3214
passed), and the claims about the old code are carried from f590181.

VERIFIED
