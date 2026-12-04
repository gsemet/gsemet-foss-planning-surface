Head: f5901816017944e90b3c1322176f7a9d5592e10a

# Verification of CR-535 (PR 514) at f590181

Worktree: `chantier.worktrees/batch-33-CR-535`, clean, `git rev-parse HEAD` = the SHA above. Base of
the CR's own diff: a11c696f (`git diff a11c696f HEAD`: 28 files, 1098 insertions, 137 deletions).
Evidence files: `work/verifier/evidence/` (`E/` below). Probe scripts: `work/verifier/*.py`.
No real forge call and no server of the user's: the throwaway board ran over a scratch repository
with `--port 0 --stop-idle` and a stub `gh` first on its PATH, was stopped with `server.stop`
(see claim 3.9), and the scratch folders were removed.

CI and gates (cited, not re-run): the brief's facts name `just check` ubuntu/macos/windows,
`just eval-dry-run` and `just scenario (ubuntu-latest)` green at f590181 (PR 514). The long gate is
waived for this CR (`gate: waived (O-11, stack): ... validated by CR-548`), so no gate log has a
first line to cite; none was run here.

## Part 1: the hypotheses

Method, all claims of this part (judged at f5901816017944e90b3c1322176f7a9d5592e10a).

1. At the head:
   `uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_hub_connectors.py skills/chantier/scripts/cli/tests/test_forge_hub.py skills/chantier/scripts/cli/tests/test_board_idle.py`
   -> `64 passed in 99.07s` (`E/head-hub-tests.log`).
2. On the code the head replaced: `git archive a11c696f` extracted into a throwaway tree under the
   CR's scratch folder (outside the repository), the head's 8 changed test files copied over it, and
   `PYTHONPATH=<throwaway>/skills/chantier/scripts/cli/src python -m pytest ...` on the same three
   files (the first line printed `chantier.__file__` = the throwaway tree's `src`, so the old code
   ran) -> `12 failed, 52 passed in 48.44s` (`E/old-a11c696f-hub-tests.log`).

| Hypothesis | Test (head) | At f590181 | At a11c696f (old code) | Reason of the old failure (from the log) |
|---|---|---|---|---|
| H2 one bad link | `test_h2_one_bad_link_leaves_the_other_prs_read_and_is_named[another repository / graphql error / not shown]` and `test_a_batch_in_two_repositories_is_read_one_call_per_repository` | pass | FAIL (4 cases) | `told == []`, one call holding both links where one per repository is asked, `merged@1` of the good PR missing |
| H2 `gh missing` (whole-forge failure) | same test, `[gh missing]` | pass | pass | expected: one call, one error named once, in both builds (the PR says a whole-forge failure still costs one call) |
| H3 one failure starves the cycle | `test_h3_one_failure_stops_neither_the_other_providers_nor_the_other_projects[error0-collect / error1-collect / error2-judge]` | pass | FAIL (3 cases) | `ChantierError` / `RuntimeError` escaped the cycle (`E       RuntimeError: a code fault`), so beta's merge was never read |
| H6 duplicate key | `test_h6_a_cr_back_with_a_new_pr_gets_a_merged_line_for_it` | pass | FAIL | `assert ['.../pull/9'] == ['.../pull/9', '.../pull/10']`: the new PR got no line |
| H1 unreadable `batch.json` | `test_h1_an_unreadable_batch_record_is_named_in_the_hub_entry[not JSON / refused]` | pass | FAIL (2 cases) | `KeyError: 'alpha'`: no hub entry at all, silent "no batch" |
| H5 journal and record of another build | `test_h5_a_journal_and_a_record_of_another_build_hide_no_merge` | pass | pass | cleared (no defect in either build) |
| H7 paused batch whose links are all ended CRs | `test_h7_a_paused_batch_whose_every_link_is_an_ended_crs_costs_no_call_and_no_error[merged / cancelled / abandoned]` | pass | pass | cleared |
| H7 hand-back with no PR recorded | `test_watch_confirm.py::test_h7_a_ready_hand_back_needs_a_pr_recorded` (`handback ready` refuses: "ready means a PR recorded (`chantier ship`)") | pass (`E/head-watch-tests.log`) | not run (file new) | cleared by the rails already there |
| H4(a) a raising sink is unsubscribed | `test_board_idle.py::test_h4a_a_sink_that_raises_is_unsubscribed_so_the_hub_no_longer_counts_it` | pass | pass | cleared |
| H4(b) a watcher not confirming the hub's server | `test_watch_confirm.py` stray-PID and restart tests | pass | n/a | `git merge-base --is-ancestor 3161c7fd a11c696f` true and `... 3161c7fd v0.15.1` false: fixed since 0.15.1 by `3161c7fd feat(board): one server per surface, a watcher that confirms the hub's server`, as the PR says; "proven at 0.15.1" is by reading (the tag has no test of it), which the PR states |

Claims (SHA f5901816017944e90b3c1322176f7a9d5592e10a):

- 1.1 H2, H3, H6 and H1: each named test passes at the head and fails on a11c696f for the stated reason. PROVEN by the two runs above.
- 1.2 H5 and H7: tests pass at both (cleared). H4(a): passes at both (cleared), H4(b): fixed since (3161c7fd). PROVEN.
- 1.3 The hub entry's `error` names an unreadable `batch.json` (`error.startswith("batch not read: batch.json cannot be read: ")`, H1 test), a bad link (`LINK.format("alpha", 11) in error`, H2 `[graphql error]`/`[not shown]`, and `GH_MISSING` text for `[gh missing]`), and a raising provider (`"raiser not read: " / "raiser not judged: " + str(error) in hub_entry(...)["error"]`, H3). All pass at the head.
- 1.4 One project's failure leaves the other's `merged@1`: `told(world, "beta") == [("merged@1", "CR-1")]` in the H1 and H3 tests (alpha fails, beta read); `told(world, "alpha") == [("merged@1","CR-1")]` in H3 (the batch provider's event stays when another provider raises). Pass at the head; the H3 cases fail on the old code.
- 1.5 The watcher counts an unreadable `batch.json` as a batch in flight (spec: "A batch record that cannot be read is reported, never read as no batch"). No test names it; I ran it: `python -I E/../flight_probe.py <scratch repo> <worktree>` -> `not valid JSON: watcher in_flight=True; read_followed -> raises ChantierError: batch.json cannot be read: ...is not valid JSON...; followed_batch -> None` (`E/head-flight-probe.log`). PROVEN (by probe, not by a committed test: a minor gap, see Notes).

## Part 3: `status` (real CLI, offline)

Command: `.venv/Scripts/python.exe work/verifier/status_probe.py <scratch> <worktree>` (SHA f5901816017944e90b3c1322176f7a9d5592e10a), which builds a scratch git repository, runs the head's real `chantier file`, `open`, `seat`/`foreman set`, sets the record (CR `ready`, PR `https://github.com/o/r/pull/7`), writes a `hub` entry in `chantier/server.json` with the PID of a live child process, and runs `chantier status` for each case. Output in full: `E/head-status-probe.log`. Excerpts:

- 3.1 (a) hub entry `merged` holds CR-101, journal has no `merged@1`:
  `forge hub: CR-101 https://github.com/o/r/pull/7 merged on the forge at 2026-12-01T10:00:00Z in the hub's last read, the journal has no merged line for it; for the steering session: check the forge, then order merged CR-101`
  Merged into another CR's branch: the sentence becomes `check the forge: not landed, tell the user, record nothing until CR-9 lands`. No line for a merged item whose PR is not the CR's recorded link, and none for an entry with no `merged` field (an older hub).
- 3.2 (b) the line is absent when the journal holds `merged@1` for the CR (case b1: only the `forge hub: PID ...` line), and when the record holds the CR `merged` (case b2); the control b0 (journal restored) shows the line again.
- 3.3 (c) the stale clause `; its last read of the forge is <t>, so a merge since then is not shown here`: present for `none running` (`... is none yet`), for an `idle` hub (`idle (no client subscribed); its last read of the forge is 2026-12-02T01:44:50Z, ...`), for an entry with no `read_at` (`... is none yet`), for a read 4 cycles (80 s) old (`last read 2026-12-02T01:43:38Z; its last read ... 2026-12-02T01:43:38Z, so a merge ...`); absent for a read 2 cycles old (c4b) and for a recent read (c5). The bound is `3 * cycle_s()` = 60 s (the probe prints `cycle_s = 20.0; stale bound = 60.0s`).
- 3.4 (d) an unreadable `batch.json`: `status` exits 2 with `error: <path>\batch.json is not valid JSON: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)` on stderr; "no batch" appears nowhere.
- 3.5 (e) `status` never calls `connectors.read`: `test_watch_confirm.py::test_status_names_a_merge_the_hub_read_and_the_journal_lacks_and_a_stale_read[*]` (10 cases: no hub, idle, no read yet, old read, recent read, missed, journal has it, record has it merged, another PR, into another CR) replaces `connectors.read` by a function that raises `AssertionError("status called the forge")` and passes; plus `grep -n connectors hub/lines.py commands/batch_status*.py status/*.py` finds nothing. The old-code run of `test_status_and_the_start_line_name_the_journal_the_hub_and_its_version` fails on a11c696f (no clause), passes at the head.
- 3.6 `STATUS.json`: no new field (the diff touches no `status/` file). `STATUS.md`: `hub/lines.watch_lines` is called only by `commands/batch_status.py` and `batch_status_since.py`, not by `status/write.py`, so STATUS.md does not carry the lines; the PR description does not say so (the spec asked it to), see Notes.

## Part 2: the watcher's net

Committed tests (head, `E/head-watch-tests.log`: `117 passed in 115.52s` on `test_watch_confirm.py test_watch_foreman.py test_watch_board.py test_watch_events.py`), all with the fake `Board`:

- 2.1 `test_the_net_tells_at_the_idle_end_a_merge_the_record_lacks_or_why_it_could_not_ask[merged / into a CR / record has it / no row / closed / no server / timeout / refused / forge / skipped / unclaimed]`: an `IDLE` end whose `prs.get` row is `why: merged` prints `watch: forge check: CR-1 <pr> merged on the forge at t into main, not recorded: check the forge, then order merged CR-1 --epoch <n>` before `watch: no event for ...` (the test asserts `out[-1]` is the end line and the check lines are told once); `into a CR` words `into CR-2's branch, not recorded: check the forge: not landed, ...`; no server / 30 s timeout / refusal (`bad key`) / forge `error` print one `watch: forge check not made: <why>`; no row, closed batch and `record has it` print nothing. Chief of Staff's watcher (`Watch(found, 0, __version__, board=board)`).
- 2.2 Foreman's watcher: `test_the_foremans_watcher_tells_a_merge_its_net_finds_at_once_and_not_again_at_its_end` (the net asks at the first wake, `board.asked == [wake, idle]`, the merge told once, the end line is the Foreman's "the Foreman's watcher ended"). The Foreman's `IDLE` end with a merged row has no dedicated case; the code path (`Watch.lines`) is shared with the Chief of Staff's and is not role-specific (read in `hub/watch.py`).
- 2.3 `test_a_wake_asks_only_while_the_hubs_read_is_stale_and_never_tells_a_merge_twice[stream|plain x no hub|idle|recent read|old read]` (8 cases): asks at 60 s, 120 s, 180 s (no sooner than the spacing, none at the start) when there is no hub, the hub is idle, or its read is old; asks never when the read is recent; the merge is told once (`sum(...) == 1`), a plain watcher holds the line (`w.net.take()`).
- 2.4 `test_the_net_asks_nothing_at_an_events_end_a_seat_end_an_end_or_in_once`: `FakeBoard.prs` and `Board.prs` replaced by a function that raises `AssertionError("the net asked")`; `w.lines(EVENTS|SEAT|END)` and `chantier watch --once --after 0` (exit 0) never call it.
- 2.5 The watcher appends nothing to the journal and reads no forge or journal file: `grep -n "append\|connectors.read\|journal.read\|read_text" hub/watch_net.py` finds only the docstring word `appends nothing`; `journal.merged_events` is a pure function (read in `hub/journal.py`).

Real run (offline, SHA f5901816017944e90b3c1322176f7a9d5592e10a), `work/verifier/watch_probe.py`, output `E/head-watch-probe.log`:
a scratch repository (batch running, CR-101 `ready`, PR recorded not merged), the head's real `chantier serve --port 0 --stop-idle` on it, a stub `gh.cmd` first on PATH (mode file: `fail`, then `merged`, no network), and the head's real `chantier watch --stream --after 0` with `CHANTIER_HUB_TEST_TIMES=1:1:7200`.

- 2.6 With the stub forge failing, the watcher printed (at each `still watching` telling, hub read absent/stale) `watch: forge check not made: the forge read failed: gh api graphql: gh: stub forge is down`, then ran on (3 times in 12 s, the 3 s spacing).
- 2.7 After the stub answered the PR merged, the watcher printed `watch: forge check: CR-101 https://github.com/o/r/pull/7 merged on the forge at 2026-12-01T10:00:00Z into main, not recorded: check the forge, then order merged CR-101 --epoch <n>` before its `still watching` line. The server's own `prs.get` then left one `merged@1` line (journal: `2 merged@1 board CR-101`), source `board`, none from the watcher; the watcher told it once more as `forge saw merged: CR-101 ...; for the steering session: order merged CR-101`, as the spec says (the consequence of `prs.get`, accepted). The hub entry then held `merged: [{batch, cr: CR-101, pr, merged_at, into_cr: null, landed_with: null}]`.
- 2.8 The stub `gh` log (`calls.log`) shows 4 forge calls in 25 s, all to the stub; no real `gh` or network call.
- 2.9 The board was stopped by its own stop: `POST /api/v1/call/server.stop` with the key in the header (key not written anywhere) -> `{"ok":true,"status":200,"data":{"stopping":true,"pid":31912},...}`; afterwards `server entry after stop: None`, `address no longer answers: URLError`, `serve exit: 0`. The scratch folders were then removed (`ls work/scratch` shows only the Driver's earlier `ch.sh`, `check.log`, `evaldry.log`).

Not exercised by a real run: the `IDLE` end (a merged row of an open CR cannot exist at an `IDLE` end of a real flow: an open CR with a recorded PR makes the batch followed, so the watcher never reaches `IDLE`; the spec still asks for the net there, and the unit test covers it), `SEAT`, `END` and `--once` (covered by 2.4).

## Part 4 and no published change

- 4.1 `merged@1`'s payload and `schemas.json` unchanged: `git diff a11c696f HEAD -- skills/chantier/scripts/cli/src/chantier/hub/schemas.json | wc -l` -> `0`; `git diff a11c696f HEAD --name-only | grep -c schemas.json` -> `0`; `git diff a11c696f HEAD -- .../hub/schemas.py` changes only the docstring and `merged@1`'s duplicate-key lambda (`("merged", batch, cr, pr, bool(landed_with))`), not `Merged1`. No new journal type, no new op, no `board/api` change in the file list.
- 4.2 The card sentence: `skills/chantier/references/topics/watcher-lines.md` gains one bullet (the spec named `watcher-lines-p2.md`, which no longer exists since `cb81bc15` joined the pages; `ls references/topics | grep watcher-lines` -> `watcher-lines.md`): "A `watch: forge check: ...` line ... act on a missed merge as on `forge saw merged` ..., and tell the user a `watch: forge check not made: ...` once, in one line."
- 4.3 Docs say per repository where the code reads per repository: `AGENTS.md` ("one query per repository of each project ... (a query whose error names one of them made again for each alone)"), `CONTRIBUTING.md` ("one query per repository of each project"), `docs/forge-connectors.md` (the budget paragraph; "A project's PRs must sit in one repository" replaced by the per-repository and link-by-link rule), `docs/web-board.md` (once per batch, CR **and PR**, and the watcher's check). `grep -rniE "one query per project|sit in one repository|nothing is read and the hub" --include=*.md --include=*.py --include=*.json .` finds nothing left (outside `.venv`).
- 4.4 `hub/state.py` and `hub/watch.py` module docstrings carry the `merged` field and the net (seen in `git diff`).

## Short check run here

- 5.1 `just check` at f5901816017944e90b3c1322176f7a9d5592e10a: see the result line below (`E/head-just-check.log`).

`just check` (Windows, the worktree, f5901816017944e90b3c1322176f7a9d5592e10a): ruff `All checks passed!`, `3146 passed, 39 skipped in 217.96s`, `release-notes: docs/release-notes/2026-11-23-v0.15.1/release-notes.md ok`, `exit 0`. This matches the Driver's figure in the PR (3146 passed, 39 skipped).

## Notes (not blocking)

- N1 The PR description does not say whether `STATUS.md` carries the new `status` lines, which the spec asked for (3.6 answers it: it does not). One sentence to add.
- N2 The net waits `max(events.wake_every, 3 cycles)` between checks, where the spec says `events.wake_every`: declared in the PR's "Autonomous decisions", and tested (2.3).
- N3 No committed test for the watcher counting an unreadable `batch.json` as in flight (claim 1.5, proved here by a probe).
- N4 The "Test plan" boxes of the PR for evidence and verification are open, as expected before this verdict.

## Verdict

All four parts hold at f5901816017944e90b3c1322176f7a9d5592e10a; the notes above are not blocking.

VERIFIED
