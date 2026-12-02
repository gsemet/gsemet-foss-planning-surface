Head: f5901816017944e90b3c1322176f7a9d5592e10a

Short description pass, second start (PR 514 body read from the forge with `gh pr view 514 --json body,title,headRefOid`; headRefOid = f5901816017944e90b3c1322176f7a9d5592e10a = `git rev-parse HEAD` in the worktree), judged against `git diff a11c696f..f5901816 --stat` (28 files) and reads of the files it names, and pr-template.md's audit.

The four failures of the first pass are fixed:
1. Test plan, Evidence box: now "the verification notes at `f590181`", no role word, no file name outside Internal references.
2. Changes: `collect_each` is now under `hub/interests.py` ("catches any exception of a provider and names it"; confirmed in the diff), no longer under `hub/cycle.py`.
3. Autonomous decisions: "the new `merged_into` and `merged_then` are in `watch_net.py` and `lines.py`" (merged_into is new in watch_net.py, merged_then in lines.py; `watch.run` is now in `watch_cmd.py`, confirmed in the diff).
4. Summary: "a session of the user's recorded each one by hand", no role term.

Audit, at f5901816:
- Sections in order: Summary, Deliverables (sequenceDiagram and before/after table), Blast radius (one grade, 2, explained), Autonomous decisions, Known gaps, then one `<details><summary>Details</summary>` with a blank line after `</summary>` and before `</details>`, holding Changes, Impacts, Test plan, Internal references; nothing after `</details>`. No Issues References (spec has no issue), no Human decisions (02-answers.md holds none that shapes the change; accepted in the first pass).
- No CR name, number, batch, round, order, .agents path or role word as doer outside Internal references (title included). "Coder reports" only in Internal references.
- Names exist in the diff: hub/cycle.py, interests.py, batch_prs.py (read_followed, merged_seen), schemas.py, journal.py (SKIPPED), state.py, lines.py (merged_then, STALE_CYCLES), watch_net.py (new; Net, merged_into), watch.py, watch_cmd.py (run), watch_lines.py (FORGE_CHECK, FORGE_NOT_MADE), feed.py (Board.prs), board/address.py (call_op with args), core/records.py (read_batch_json), watcher-lines.md, AGENTS.md, CONTRIBUTING.md, docs/forge-connectors.md, docs/web-board.md, scenario/run_scenario.py (three hub-line assertions, as the Known gaps says), and the tests named. `prs.get`, 30 s wait (`WAIT_S`), no retry, no batch id: as in watch_net.py and Board.prs. Net spacing `max(events.wake_every, 3 cycles)`: `Net.due`. Skipped/unclaimed/forge-error behaviour: `_rows`. `merged@1` payload unchanged: schemas.py changes only the duplicate-key lambda and docstrings.
- Nothing the diff does is left out; STATUS.md is now stated in Known gaps (spec asked for it).
- Test plan boxes, each true with its SHA: tests fail on the previous code (verify.md claim 1.1, a11c696f; the coder tried 0.15.1, r1.md lines 19-38); `just check` 3146 passed, 39 skipped and `just eval-dry-run` 26 of 26 (CR notes "before first push at f590181", verify.md section 5.1); evidence (verify.md); Review approved at f5901816 (CR note "r3 inspector APPROVE ... f5901816"); Verified (CR note "Verdict VERIFIED: f590181"); CI green (CR note "gh pr checks 514 at f590181").
- Known gaps complete against the notes (waived long gate, hub's recorded reads, no server, best-supported cause, no committed test for the unreadable batch.json in flight, STATUS.md, stale rows, H4 a).

Non-blocking wording note: the Autonomous decisions bullet "only a failed forge read tells no rows" speaks of the answer's error only; a refused ask (HTTP refusal) also tells no rows, as `_rows` shows. Not a claim of the diff that is false in its context.

VERIFIED
