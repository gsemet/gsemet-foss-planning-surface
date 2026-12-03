# CR-554 description pass 3

Head: 8f063e411fdf66f89cd288b07b8ab71e66342ed7 (`gh pr view 538 --json headRefOid` and `git rev-parse HEAD` in the worktree agree).
Checked: the posted body only (`gh pr view 538 --repo gsemet/chantier --json body`), against `work/verify.md` (VERIFIED at 8f063e4), `log CR-554` and `gh pr checks 538`. Nothing rerun.

- Renders: sections, table, mermaid flowchart (quoted labels), the `<details>` fold closed; no images.
- Summary's "almost six hours ... fifteen PRs": the spec's motivation (`03-change-spec.md` line 14: 5 h 50, fifteen CRs).
- Deliverables table: rows 1-3 = verify.md claims 1, 2, 4; "a CR joins" and the "Foreman's watcher, stack driver, paused or parallel" row = verify.md claim 3 and claim 11's `test_watch_stack.py` rows (`a third CR`, `the Foreman's watcher`, `a stack driver`, `a paused batch`, `a parallel batch`).
- Mermaid names exist at the head: `hub/watch_stack.py` `Look.read`/`Look.take`, `stack_upkeep.overdue_words`, `hub/watch_lines.py` `STACK_OVERDUE` and tails.
- Impactful choices: nothing recorded = claim 7; the look inside the existing `SEAT_CHECK_S` (= 10, `board/seats.py:12`) read = claim 10 and `watch_stack.py:34`; one shared wording = claim 5.
- Changes list = `git diff --name-only <base>...HEAD` (11 files: AGENTS.md, scenario README and run_scenario.py, two topics, declare/watch.py, hub/__init__.py, watch.py, watch_lines.py, watch_stack.py, stack_upkeep.py, tests/test_watch_stack.py); none unmentioned.
- Test plan: `just check` 3510 passed, 39 skipped = `work/gates/check-8f063e41.log` line 66; eval-dry-run 31 of 31 = gate log; review approved at 8a74b97 = log note; long gate pass at 8f063e4 = `work/gates/20261202-204239.log`; CI = `gh pr checks 538`: just check (macos, ubuntu, windows), just eval-dry-run, just scenario (ubuntu) all pass. Each names its SHA.
- Known gaps: the long gate's first failed run and its rerun are stated (log 19:42:06 fail, 20:01:58 pass); no UNVERIFIED claim in verify.md; no STALE mark.
- No chantier role as the doer of the work; "Chief of Staff", "Foreman" appear only as the product terms of the change. CR numbers and `work/verify.md` appear only under Internal references. No username or home folder.

VERIFIED
