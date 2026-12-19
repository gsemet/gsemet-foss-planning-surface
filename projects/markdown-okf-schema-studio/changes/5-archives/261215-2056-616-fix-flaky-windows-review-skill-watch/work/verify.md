Head: 7c9bf0392cb776f670a805279751fa7bfcdcc7a1

Verdict: VERIFIED

Machine load: kept light by the owner's order. No load loop, no burner, no parallel runs; everything below is sequential. The spec's "200 under load" criterion is REPLACED by the forced-order proof plus a few dozen sequential runs; CI (static-windows) judges the rest. Old load logs (load-c1/c2, load-200-cut-by-restart) are from the earlier verifier at a66db6d; not used as proof.
Worktree at 7c9bf039, `git status` clean. Evidence in verifier/evidence/ (prefix h2-* = this pass, at 7c9bf039).

## 1. Forced order (judged at 7c9bf039)
- Throwaway copies checked against origin/main (f6d3fa31), `diff --strip-trailing-cr`:
  - verifier/watch_forced.py = f6d3fa31 watch.py + one line `time.sleep(1)` after the first `write_atomic(entry, ...)` (pause 1 s after the state entry).
  - verifier/test_prefix_forced.py = `git show f6d3fa31:test/build/test_review_skill.py` with only ROOT and WATCH (-> watch_forced.py) changed. So it is the PRE-fix test.
  - verifier/test_forced.py = HEAD's test file with only ROOT and WATCH changed.
- Pre-fix test vs paused watcher, 3 runs: `pytest test_prefix_forced.py -k only_the_changed` -> 3 x `assert (3 == 0)`, FAILED (verifier/evidence/h2-prefix-test-forced-3.log). Exit 3 as predicted.
- Head's test vs the same paused watcher, 5 runs -> 5 x `1 passed` (verifier/evidence/h2-fixed-test-forced-5.log). Exit 0.
PASS.

## 2. Writer's case (judged at 7c9bf039)
- watch_writer.py = f6d3fa31 watch.py + a marker file then `time.sleep(1)` between the read of the files and the first Watched; watch_writer_fixed.py = HEAD watch.py + same pause (diffs checked). writer.py saves the one file once during the pause, no test helper.
- Unfixed: `exit 3`, `no change in 5 s`. Head's watcher: `exit 0`, `changed: <tmp>/doc.md` with diff `-First.` `+Second, saved during start.` (verifier/evidence/h2-writer-case.log). PASS. (Paths made generic in the log.)

## 3. S7 test and settle() (judged at 7c9bf039)
- `test_watch_reports_a_save_made_while_it_starts` (HEAD file, run with the watcher of f6d3fa31 as WATCH, test_unfixed.py = head test with only ROOT/WATCH changed): FAILED, `assert 3 == 0`. At the head: `1 passed` (verifier/evidence/h2-s7.log). The test uses no pause or load, wraps `read_text`, carries `@tests_req SwRS-MDOKFSTUDIO-REVIEW-232#S7`.
- `settle(process, state, files)`: loops until `state_of(state, path).exists()` for every file; its give-up message lists the files without entry. `grep settle(` : all 15 calls pass files (one passes `[doc, other]`, the others `[doc]`; the only two-file watcher test, the flaky one, passes both).
- Flaky test assertion: `assert code == 0, f"exit code {code}, stdout {out!r}, stderr {err!r}"`, then `changed: {other}` in out and `str(doc) not in out`: intent kept, exit code and watcher output shown.
PASS.

## 4. Text and scope (read in `git diff f6d3fa31 HEAD`)
- SwRS-MDOKFSTUDIO-REVIEW-232: description and normative text say a save after the first read is reported like any later one (a save before the first read stays starting content); scenario S7 in `scenarios:` and the body; review-annotations/index.md line updated to match.
- requirements/tiers/log.md: dated entry 2026-12-15 "CR-616 ...", reason, changed item, sources, tests; the 2026-12-14 entry above kept.
- CHANGELOG.md: one `fix:` line under `## Unreleased`; main's CR-613 line preserved above it (diff shows only an added line).
- No `time.sleep`, retry, skip, xfail or timeout/FAST/SLOW change added (the diff touches no such line; remaining sleeps are the pre-existing ones). `git diff f6d3fa31 HEAD --stat -- .github justfile` is empty. Files changed: CHANGELOG, log.md, REVIEW-232 + index, watch.py, test only. watch.py change is the one of spec section 3 (signature_of before read, passed to Watched).
PASS.

## 5. Requirements
- `just requirements-lint` -> exit 0 (only pre-existing W2 broken-link warnings of other SwRS). PASS.

## 6. Sequential runs and whole file (judged at 7c9bf039)
- Single test, 30 sequential runs: `TOTAL runs=30 failures=0 burners=0` (verifier/evidence/h2-head-seq-30.log).
- Whole file: `pytest test/build/test_review_skill.py -q` -> `64 passed in 54.56s` (no skipped, no xfail in the summary).
- carried from a66db6d: 200 sequential runs alone, 0 failures (evidence/alone-200.log); reason: skills/, test/, SwRS are patch-identical to a66db6d (Driver's range-diff; the moved files are only CHANGELOG.md and log.md).
PASS.

## 7. Forge and gates
- `gh pr checks 708` at head 7c9bf039: embed, security, viewer-graph, visual-scope pass; static and static-windows PENDING at the time of this check; others skipped by scope. CI judges static-windows; not a fault of the CR here.
- Long gate: handoff shows no gate passed at 7c9bf03 and none in chantier.yaml: the Driver's choice (`handback ... --no-gate`), not run by me.
- Pre-push note `before first push at a66db6d: just check` carried from a66db6d: same reason as above.

## 8. PR description (as posted, head 7c9bf039)
Renders (sections, bullets). Claims match the diff. Review and CI boxes unchecked, with no approved-pass claim. Two SHA faults:
Wording: Test plan: "the new test fails with exit code 3 on the previous watcher, at a66db6d" -> "the new test fails with exit code 3 on the previous watcher (re-run at 7c9bf03)"
Wording: Test plan: "Local gates at a66db6d: `just check` passes except one unrelated browser test ..." -> "Local gates at a66db6d (carried to 7c9bf03: the code, test and requirement files are patch-identical): ..."
(a66db6d is no longer in the branch history after the rebase.)
Wording: Known gaps: "the cause rests on the forced order (...)" -> keep; also true: writer's case gives exit 3 on the unfixed watcher, exit 0 on the fixed one (re-proved above).

## Not stopped / left running
No background task, probe or server started by me.

VERIFIED
