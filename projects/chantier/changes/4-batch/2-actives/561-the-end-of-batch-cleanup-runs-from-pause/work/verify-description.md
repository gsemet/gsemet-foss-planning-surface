# CR-561 description pass

Head: 4fd8da44df36a2359c043e37bbce28e877529392 (`gh pr view 546 --json headRefOid` returns it)

Judged at 4fd8da4, on the posted body (`gh pr view 546 --json body`), against `git diff <CR-560 head>...HEAD`
and the evidence in `work/verifier/evidence/`.

- Summary, Deliverables table and flowchart: the code matches. `tidy.clean_merged` is shared by `endpause.end_of_batch`,
  `closing.pause` (check, clean outside the lock, check again, then pause) and `agents._stack_ended` (cleans, never pauses).
  `rails_release.merge_done` clears the agent only when `c.lease.ended` is set and logs `agent` with no id.
  The Verifier's rows are in verifier.md, the wrapper, roles.yaml and the three host files.
- Autonomous decisions: `agents` is in `FULL_OUTPUT` (cli.py); the missing-lease case stays held (`c.lease is not None`);
  the brief limit goes from 5,700 to 6,400 (diff of test_brief_bytes.py; 6,378 measured, in work/conflict-resolver/conflicts.md);
  `run_scenario.py` finds the `paused ` line, `remove_merged` and `dry_run.finish` remove a branch only if it exists,
  `hold_agent` is added to the direct unit; the SCORECARD J14 row has the new wording; `audit.cleanup_checks` reads the end state.
- Changes list: all 20 files of the diff are named; no other file changed.
- Test plan: `just check` 3590 passed, 39 skipped (after-head-just-check.txt); eval-dry-run 33 of 33 (after-head-eval-dry-run.txt);
  the new tests fail on the base (before-base-new-tests-fail.txt: 1 failed, ImportError on `tidy`); review rounds in events.jsonl
  (r1, r3, r4 approved; the conflict move approved at 4fd8da4); gate pass at 4fd8da4 (gate log 20261203-004910, `result: pass at 4fd8da44...`).
- CI: `gh pr checks 546` at the head: just check macOS, Ubuntu, Windows, eval-dry-run, scenario (ubuntu) all pass.
- Known gaps: match the host rows' `untested` mark and the unchanged Copilot tools (`execute`).
- No username or home folder in the body.

VERIFIED
