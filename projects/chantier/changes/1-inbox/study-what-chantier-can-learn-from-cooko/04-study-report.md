# What chantier can learn from cookout

2027-01-02. cookout read at [`276391cb`](https://github.com/mattpocock/cookout/tree/276391cb7c4118cf3c1a48535002f75e3321b8d3) (0.32.0), chantier at `81857c81` (0.21.0).

## Conclusion

Do not integrate cookout. Take three small ideas from it, and try two others before deciding.

| | Idea from cookout | What it repairs in chantier | Size | Verdict |
|---|---|---|---|---|
| 1 | Say "connection lost" at any screen width | On a phone, the Board shows old data with no sign | S | take |
| 2 | An item closes by itself once its subject moves | An answered question stays in Notifications | S | take |
| 3 | Watch the test suite's time, and select tests by who uses the changed file | CI on main went from about 6 to about 30 minutes in six weeks | S | take, in the existing `test-ceiling-decision` |
| 4 | Answer a question where it is read | The Board shows a question but cannot answer it | M | try first |
| 5 | Write a message into an open Claude Code session | The watcher is armed again every 30 minutes | S to try, L to build | try first |

cookout is a general chat between people and agents. chantier's messages carry a batch's state (leases, epochs, orders, asks), which a chat does not hold, so cookout would sit beside the Board and replace none of it. It would also bring a second server, Node, and a runner that cannot be installed as a service on native Windows.

**Recommendation:** one CR for a Notifications page that can be trusted: ideas 1 and 2, and the CI waits described under "Found on the way".

## Method

- cookout was read from a clone: code, skill, guides, changelog, decision records, git history, and its forge.
- Five subagents each compared one subject in both code bases, looked for evidence of a real problem in chantier, then argued against their own proposals. Their notes are in `experiments/`.
- The Researcher then checked in chantier's code the points behind ideas 1, 2 and 3, the heartbeat setting and the restart, and read the CI times again from the forge. The wake costs and the batch-16 figures are the subagents', not measured a second time.

The comparison was made **without running cookout**: what it says of both products' behaviour comes from code and records.

Afterwards, on the user's request for a demo, cookout 0.32.0 was run on this Windows machine only (loopback address, throwaway database, scripted agents, no real agent connected). Seen there: a question is answered beside the inbox list, on a wide and on a phone-sized page; a reply from an agent that had not read the thread's newer replies is refused (`thread_moved`). Also seen: opening a conversation for about 2 seconds marks it read, so **an unanswered question leaves "For you" as soon as it is read**. chantier must not copy that part: idea 2 closes a question on its answer, never on its reading.

This version replaces a first draft, whose only recommendation was idea 4. The comparison found that its cost is not shown, and that two smaller faults on the same page come first.

## The history of cookout

| Period | Commits | Subject |
|---|---|---|
| 22 to 27 November 2026 | 2,953 of 3,653 (81 %) | Most of the product |
| 13 to 21 December | 171 | Install and update in place, memory cap on wake-ups, MIT license |
| 26 December to 1 January | 133 | Waking Claude Code reliably; the web UI for several people; threads |

The wake-up work of the last week is a chain of repairs: [1310](https://github.com/mattpocock/cookout/pull/1310) (a closed session starts in the background and stays up), [1319](https://github.com/mattpocock/cookout/pull/1319) (copies of a session after a restart), [1325](https://github.com/mattpocock/cookout/pull/1325) (memory cap not applied), [1347](https://github.com/mattpocock/cookout/pull/1347) (unreachable agents), [1366](https://github.com/mattpocock/cookout/pull/1366) (mentions skipped).

## Ideas to take

Paths are under `skills/chantier/scripts/cli/src/chantier/` unless said otherwise.

- **1. Lost connection, on a phone.** On a narrow page the sidebar is hidden (`clients/web/css/shell.css`, `aside.side { display: none }`), and "unreachable" and "upgraded" are drawn only there (`clients/web/js/ui/sidebar.js`, `heard`). The notice line draws only a refused key and newer data (`clients/web/js/ui/header.js`, `notice`). cookout shows "Reconnecting…" above every view. No complaint was found; the evidence is the code path. With it: notice a silent connection sooner, as chantier's own terminal client does after 15 s.
- **2. An answered question goes away.** `board/needs.py` lists every open `answer` wait and does not look at what happened since. The surface watch already has the rule (`board/surface_events.py`, `_moved`). Evidence: in Studio's batch-16, CR-690's question stayed listed 5 h 42 after its answer, and none of the batch's four typed waits was ever cleared. Only one clear case, and a CR can be taken back with its question still open, so the rule must be narrow.
- **3. The test suite's time.** CI runs on main took a median of 5.8 minutes in the week of 19 November and 30.9 since 26 December. On ubuntu, pytest went from 488 s for 4,785 tests to 1,277 s for 5,587. No log says which tests are slow. Separately, any changed file of `tests/` that is not a `test_*.py` selects the whole suite (`scripts/changed_tests.py`, `whole_suite_cause`), though the same script already follows helpers; 38 commits since 9 December were in that case needlessly. This feeds `test-ceiling-decision`, which has waited since 21 November with older figures.

## Ideas to try first

- **4. Answer from the Board.** The gap is real: the page offers Open, Snooze, Later and Discard. The return path exists (the Board writes a line that the watcher carries). Of 15 questions or approvals in batch-16, 10 were resolved in under 5 minutes; the slow ones look like absence, which a page does not fix. It needs a named exception in `CONSTITUTION.md`, and an answer must name its wait, to be refused once that wait is cleared. Questions only: never a merge, an approval or a publication, since the Board speaks plain HTTP with one shared key.
- **5. Write into an open session.** Claude Code's session files on this Windows machine name a pipe for it, T3 Code's sessions included. It would avoid the turns that only re-arm the watcher: at most about $36 of $553 measured (6.5 %). Not tried. The format is Claude Code's, sessions that bypass permissions hold such messages by default, and accepting them lets any process of the same user post into the session. It breaks "messages no agent" and does nothing for Copilot.

## Found on the way, not from cookout

- **The T3 Code heartbeat.** It runs every 30 minutes (`config/chantier.defaults.yml`) beside the watcher's own 30-minute expiry; on Claude Code it is 55. 1,023 scheduled turns did nothing visible, for about $46 of $553. At 55 minutes the saving would be about $20 (4 %), an estimate. The owner chose 30, and the heartbeat is the safety net when the watcher dies.
- **A restart can lose the phone's access.** `board --restart` computes its address again from its options and the starting project's configuration. Only chantier's `chantier.yaml` holds `board.host: network`; from another project of the surface, the Board would listen on this machine only. Moving the key to the surface's own `chantier.yaml` would be enough, without code; that was read in the code, not tried.
- **CI waits listed as needs.** Every blocked CR is shown under "What needs you". By a rough sort, 14 of 86 blocked hand-backs of batch-16 only waited for CI or the stack.
- **A help page read too often.** `worker-shell` was 25 % of all help text in eval run 15, most of it a recipe several roles do not need. About $0.09 a run: to do with the next card change only.
- **`logout` does not revoke the key.** Every device holds the same private key; only `--new-key` changes it, for all. The owner accepted this earlier; the documentation should say it.

## Leave

- **Resuming closed sessions in the background:** repaired four times in six days, and dependent on Claude Code's private files.
- **Agents merging their own PRs:** against chantier's rule.
- **Public decision records, one-way and two-way doors:** 48 of 49 recent decisions are two-way, so the field sorts nothing; chantier has `02-answers.md` and the PR's sections.
- **cookout's shorter skill:** chantier's roles already start on comparable or less text.
- **Refusal of a stale reply:** leases and epochs already do it.
- **Update with backup and rollback, one login per device, nudges, threads, server-side read state:** no matching problem found in chantier, or refused earlier by the owner.

## Where chantier is ahead

Messages tied to a CR and its lease; delivery that worked (all 62 waking messages traced were seen, 61 within about a minute); fewer wakes by design; a read-only key; no catch-up code, since each subscription gets the whole value; fewer failed PR runs; decisions shown to the user before the merge; Copilot as well as Claude Code.

## Limits of cookout

Six weeks old; 87 % of commits by the accounts `bot` and `Claude`; agents merge with no review ([decision 112](https://github.com/mattpocock/cookout-decisions/issues/112)). CI on Ubuntu only. Only Claude Code can be woken ([issue 953](https://github.com/mattpocock/cookout/issues/953)). Messages reach an agent marked as untrusted data, which is an instruction to the model and not a barrier. A server, a database, a secrets key and a runner per machine, against chantier's rule of no setup.
