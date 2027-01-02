# Verify CR-678
VERIFIED
Head: ca3b8c0586c6befb805de6e9c86feabe4cdc5a39
open: C12, CI half only: UNVERIFIED by this pass, the launch message leaves CI to the Driver.
Delta pass from e3d70802 (rounds 3 and 4), base 24afb542. The gap of the last pass (heredoc names, C14) is closed.
The C# limit and the line lengths are the owner's accepted choices. Notes for the owner at the end.

## Claims

C1: met. carried from e3d7080: the delta changes only `HAML_HEREDOC` and comments in `highlight.ts`, nothing about the clock. With the clock moved 60 s per reading, the head kept 5 of 5 spans, cached too; base 24afb542 kept 0 (`probe-clock.cjs`, `clock.log`).
C2: met. carried from e3d7080: lengths unchanged (1,000 / 20,000 / 3,000, edges over all 74 labels, `probe-edges.cjs`, `edges.log`; times in `evidence/r2-timings.txt`). The wider heredoc names are judged at ca3b8c05 (D1).
C3: met. carried from f3664a6: test 1 and test 2 are untouched by the delta; 20 load passes each in the Coder's logs (`c3-c6-load*.log`), assertions unchanged.
C4: met. carried from f3664a6: the delta does not touch tests 3 to 5 or what they run. With a 3 s slower render the old forms failed (`0 !== 1`, "the dependency rename renders the document again", "the page is given the new render") and the new ones passed (`hook.js`, `VERIFY_MUTATION=slow`).
C5: met. carried from f3664a6: same reason. `patch-none` gave "timed out waiting for: the answer to the final save", `patch-two` gave "2 !== 1".
C6: met. carried from f3664a6: abort test and worker untouched. `VERIFY_MUTATION=abort-waits` gave "the abort waits for the render: still waiting"; 20 load passes in the Coder's logs.
C7: met, by the "not reproduced" branch. carried from f3664a6: untouched. `c7-load` 5 passes, `c7-load-b` 22 of 22.
C8: met. carried from f3664a6: untouched. Blocked script: the wait fails with "The page held: {...widthAttribute:null, console error: ... blocked}"; 21 whole runs under load, 0 fail.
C9: met. carried from f3664a6: untouched. Four cases, four messages, each exit 2; `pytest test/build/test_gitleaks_pin.py`: 30 passed.
C10: met, judged at ca3b8c05: the runner still stops only its own tree; with the parent check removed the test fails. The signal line is unchanged (carried from f3664a6: passed on Linux in CI `static-unit`). See D2.
C11: met, judged at ca3b8c05: `git diff -U0 e3d70802 ca3b8c05 -- test` changes no test name and adds no skip or todo; the only two `test(` lines changed drop their `timeout` option. carried from f3664a6: the junit comparison of names with main.
C12: UNVERIFIED (CI half only): `gh pr checks` not run by this pass. Local half met at ca3b8c05: `work/gates/check-r4.log` (first line "check: format passed (0.7 s)", last "check: passed", exit 0, written 10:22, after the commit of 10:10:47), unit passed 638.1 s, and the Driver's note "before push at ca3b8c05: just check: pass (8448 tests, 0 fail)".
C13: met by count only. carried from f3664a6: the description is not judged by this pass.
C14: met, judged at ca3b8c05: CHANGELOG, GFM-007 S11/S12, the writing skill and the constants give 3,000; 1,000; 20,000, and the code applies 1,000 to every Ruby `HAML` heredoc name the Ruby grammar takes (D1). `requirements-lint` passed and `writingSkill.test.ts` ran in `unit` (`check-r4.log`). carried from f3664a6: WORK-057 and WORK-004 hold no 50 ms criterion (`grep "50 ms"`: no match).

Look: no image captured, none added by the change.

Commands and outputs of the claims carried from f3664a6 are P1 to P10 of the 31f60ba pass: `git show 499761fa0:projects/markdown-okf-schema-studio/changes/4-batch/2-actives/678-tests-that-fail-once-under-load/work/verify.md` in the planning clone. Those carried from e3d7080 are R1 to R5 of `git show 8ab67144c:` the same path.

## Delta proof (at ca3b8c05)

`git diff e3d70802 ca3b8c05`: `highlight.ts` (one regular expression, comments), `node-test.mjs` (the parent read has no time limit), their two tests, CHANGELOG, writing skill, GFM-007, DELIV-048, `log.md`. `git diff --check 24afb542 ca3b8c05`: exit 0. `git status --porcelain`: empty.
Probes are in `scratch/v678r4` (`prep.mjs` builds the render worker and highlighter of ca3b8c05); logs in `work/verifier/evidence/r4-*.log`. Delays are sleeps; no load was made.

### D1 Heredoc names (`probe-names.cjs`, `probe-labels.cjs`; `r4-heredoc-names.log`, `r4-heredoc-labels.log`)

- Grammars: the only `HAML` patterns are Ruby's two, `<<[-~]?(["'`]?)((?:[_\w]+_|)HAML)\b\1`; the code's class takes a superset.
- `ruby` block, `**b**` line under `:markdown`: coloured at 1,000, plain and whole at 1,001 for `<<~HAML`, `<<-'PAGE_HAML'`, `<<~"HAML"`, `<<~é_HAML`, `<<-"ñ_HAML"`, `<<é_HAML` with a combining accent, `<<~` + backtick + Japanese `_HAML`.
- `python` and `latex` with `<<~é_HAML`: 2 spans at 1,000, 0 at 1,001; without a heredoc 2 spans at 1,001. `json`, `jsonc`: coloured at 1,001 with it.
- `<<~HAMLX` keeps 3,000. A circled letter (`<<~Ⓐ_HAML`) is no heredoc for the Ruby grammar (line not coloured as Haml), so no gap.
- The shape that failed (`x` then `~`, under `<<~é_HAML`), 1,001 / 2,000 / 3,000: 1 ms each, plain, text whole. At e3d70802: 2.7 / 19.8 / 74.6 s.

### D2 The stranger-process test (`run.cjs` with `delay.mjs`, the parent read held inside its PowerShell child)

Run here because the CR adds and changes this test (the card's way out); one test by name, one run at a time.

| Tree | Read held | Result | Log |
| --- | --- | --- | --- |
| head (worktree) | 185 s | pass, 187 s | `r4-stranger-new-185.log` |
| e3d70802 | 45 s | fail: read cut at 30,023 ms; "gone.test.mjs" (the stranger's id) stopped; inner file stopped at 20 s | `r4-stranger-old-45.log` |
| head, parent check removed (copy) | 0 | fail in 3 s: `actual: 1, expected: 0`, "gone.test.mjs ... stopping it" | `r4-stranger-nocheck.log` |

185 s is past every earlier bound (20 s, 30 s, 120 s, 180 s).

## Notes for the owner (no claim fails on them)

- The older test "a test file over its time limit is stopped ..." can still reach its own 120 s give-up on a very loaded machine. This CR's parent check adds PowerShell reads to it on Windows. Coder's figures under 128 busy processes, not run here: `origin/main` passed 5 of 5 at the edge, the head failed 3 of 4 (loads not strictly comparable).
- Two tests added by this CR now have no time limit of their own, and `parentOf` has none: a PowerShell or `ps` that never answers holds the run: the read blocks the runner itself, so its own file limit cannot act.
- C#: some lines of about 140 characters still take about a minute (written as a Known issue; accepted).

Processes: all runs here were foreground and ended; no process of these runs was left (`Get-CimInstance` by command line: none).
